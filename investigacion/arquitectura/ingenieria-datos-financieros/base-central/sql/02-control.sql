begin;
create view quality.contrast as
with e as (select * from finance.transaction_sources where src='ERP'),
     d as (select * from finance.transaction_sources where src='DANIEL')
select pub,tx,e.origin_id erp_id,d.origin_id daniel_id,e.holder,e.card_ref,e.day_tx,
 e.minor erp_minor,d.minor daniel_minor,d.holder daniel_holder,d.day_tx daniel_day,
 case when e.origin_id is null then 'solo_daniel'
      when d.origin_id is null then 'solo_erp'
      when (e.minor,e.direction,e.holder,e.card_ref) is distinct from
           (d.minor,d.direction,d.holder,d.card_ref) or abs(e.day_tx-d.day_tx)>3 then 'revisar'
      else 'comun' end status
from e full join d using(pub,tx);

create view quality.checks as
select p.pub,q.code,q.defects
from automation.publications p cross join lateral (
 values
 ('Q01',3-(select count(*) from automation.extraction_batches b where b.pub=p.pub and b.coverage_ok
  and b.expected=(select count(*) from raw.records r where r.pub=b.pub and r.src=b.src))),
 ('Q02',2-(select count(*) from automation.extraction_batches b where b.pub=p.pub and b.src<>'ADOBE'
  and (b.expected,b.expected_minor)=(select count(*),coalesce(sum(s.minor),0)
     from finance.transaction_sources s where s.pub=b.pub and s.src=b.src))),
 ('Q03',(select count(*) from finance.transaction_sources s where s.pub=p.pub and
   (nullif(btrim(holder),'') is null or nullif(btrim(card_ref),'') is null or direction<>'cargo'
    or day_tx not between p.period_start and p.period_end))),
 ('Q04',(select count(*) from quality.contrast c where c.pub=p.pub and status<>'comun')),
 ('Q05',(select count(*) from raw.records r where r.pub=p.pub and src='ADOBE' and not exists
   (select from finance.reconciliations v where v.pub=p.pub and v.invoice_ref=r.origin_id))),
 ('Q06',(select count(*) from finance.transaction_sources s where s.pub=p.pub and src='ERP' and not exists
   (select from finance.decisions d where d.pub=p.pub and d.src='ERP' and d.tx=s.tx
    and btrim(d.decided_by)<>'' and btrim(d.decision_ref)<>'')) +
    (not exists(select from finance.transaction_sources s where s.pub=p.pub and src='ERP'))::int)
) q(code,defects);

create function automation.deny_change() returns trigger language plpgsql as $$
begin raise exception 'Solo anexar. Usar otra revisión.'; end $$;
create function automation.guard() returns trigger language plpgsql as $$
begin
 perform 1 from automation.publications where pub=new.pub for update;
 if exists(select from automation.seals where pub=new.pub) then raise exception 'Corte cerrado'; end if;
 return new;
end $$;
create function automation.audit() returns trigger language plpgsql as $$
begin
 insert into automation.audit_log(pub,entity,reference)
 select new.pub,tg_table_schema||'.'||tg_table_name,
  (select jsonb_object_agg(key,value) from jsonb_each(to_jsonb(new))
    where key in ('pub','src','origin_id','tx','invoice_ref','run_id','code','decision_ref','batch_ref'));
 return new;
end $$;

do $$
declare t text;
begin
 foreach t in array array['automation.publications','automation.extraction_batches','raw.records',
  'finance.transaction_sources','finance.reconciliations','finance.decisions',
  'quality.results','automation.seals','automation.audit_log','quality.rules',
  'core.companies','core.currencies','finance.transactions']
 loop
  execute format('create trigger immutable before update or delete on %s for each row execute function automation.deny_change()',t);
  if t in ('automation.audit_log','quality.rules','core.companies','core.currencies','finance.transactions') then continue; end if;
  if t <> 'automation.publications' then
   execute format('create trigger a_guard before insert on %s for each row execute function automation.guard()',t);
  end if;
  execute format('create trigger audit_insert after insert on %s for each row execute function automation.audit()',t);
 end loop;
end $$;

create function quality.evaluate(p text,r text) returns boolean language plpgsql as $$
begin
 perform 1 from automation.publications where pub=p for update;
 if not found then raise exception 'Corte inexistente'; end if;
 insert into quality.results(pub,run_id,code,defects)
 select pub,r,code,defects from quality.checks where pub=p;
 return (select count(*)=6 and max(defects)=0 from quality.results where pub=p and run_id=r);
end $$;
create function automation.verify_seal() returns trigger language plpgsql as $$
begin
 if (select count(*) from quality.results where pub=new.pub and run_id=new.run_id and defects=0)<>6
    or exists(select from quality.checks where pub=new.pub and defects<>0)
 then raise exception 'Calidad insuficiente'; end if;
 new.sealed_at:=clock_timestamp();
 new.approved_by:=session_user;
 return new;
end $$;
create trigger b_verify before insert on automation.seals for each row execute function automation.verify_seal();

-- La revisión sellada se vuelve inmutable. La última se elige por fecha de negocio.
create view reporting.vw_execution_status as
select distinct on (company,currency,period_start,period_end)
 p.*,s.sealed_at from automation.publications p join automation.seals s using(pub)
 order by company,currency,period_start,period_end,cutoff desc,revision desc;
create view reporting.vw_missing_receipts as
select p.pub,p.company,p.currency,m.scale,p.period_start,p.period_end,p.cutoff,p.revision,
 c.tx,c.erp_id,c.daniel_id,c.holder,c.card_ref,c.day_tx,c.erp_minor,c.daniel_minor,
 a.invoice_ref is not null as adobe_linked
from reporting.vw_execution_status p join quality.contrast c using(pub)
 join core.currencies m using(currency)
 left join finance.reconciliations a using(pub,tx);
create view reporting.vw_by_holder as
select pub,company,currency,scale,cutoff,holder,date_trunc('month',day_tx::timestamp)::date as month_start,
 count(*) pending,sum(erp_minor) total_minor,count(*) filter(where adobe_linked) linked
from reporting.vw_missing_receipts group by pub,company,currency,scale,cutoff,holder,month_start;
create view reporting.vw_exceptions as
select pub,run_id,code,criterion,defects,checked_at from quality.results join quality.rules using(code)
where defects>0;
revoke all on all functions in schema quality,automation from public;
commit;
