-- Datos inventados. Ninguna fila del ensayo queda al finalizar.
begin;
insert into core.companies values ('A','ORG-A',null),('B','ORG-B',null);
insert into core.currencies values ('USD',2);
insert into finance.transactions values ('A','T1'),('A','T2'),('A','T3'),('B','T4');
insert into automation.publications
 select 'P'||i,'A','USD',date '2026-11-01',date '2026-11-30',timestamptz '2026-12-01 06:00+00',
 i,'p1-v1','demo-'||i from generate_series(1,3) i;
insert into automation.extraction_batches
 select pub,s,'lote-'||pub||s,case when s='ADOBE' then 1 else 2 end,
 case when s<>'ADOBE' then 10000 end,true,now()
 from automation.publications cross join unnest(array['ERP','DANIEL','ADOBE']) s;
insert into raw.records
 select pub,s,k,'ref-'||k from automation.publications
 cross join (values ('ERP','E1'),('ERP','E2'),('DANIEL','D1'),('DANIEL','D2'),('ADOBE','F1')) v(s,k);
insert into finance.transaction_sources
 select pub,src,origin_id,'A',
 case when pub='P2' and origin_id='D2' then 'T3' else 'T'||right(origin_id,1) end,
 'H1','CARD1',date '2026-11-20',case when right(origin_id,1)='1' then 3000 else 7000 end,'cargo'
 from raw.records where src<>'ADOBE';
insert into finance.reconciliations(pub,tx,invoice_ref,relation_ref)
 select pub,'T1','F1','V1' from automation.publications;
insert into finance.decisions
 select pub,src,tx,'validado','REF-'||tx,'revisor',now()
 from finance.transaction_sources where src='ERP';
do $$
begin
 if not quality.evaluate('P1','A') then raise exception 'Falló control válido'; end if;
 insert into automation.seals(pub,run_id) values ('P1','A');
 if quality.evaluate('P2','B') or
   (select defects from quality.results where pub='P2' and code='Q04')<>2 then raise exception 'Exclusivos ocultos'; end if;
 begin
  insert into automation.seals(pub,run_id) values ('P2','B');
  raise exception 'Se aceptó una revisión con diferencias';
 exception when raise_exception then if sqlerrm<>'Calidad insuficiente' then raise; end if; end;
 if (select count(*) from reporting.vw_missing_receipts where pub='P1')<>2 or
    (select total_minor from reporting.vw_by_holder where pub='P1') is distinct from 10000
 then raise exception 'Cambió el último corte válido'; end if;
 begin
  insert into raw.records values ('P1','ERP','E9','ref');
  raise exception 'Se alteró un cierre';
 exception when raise_exception then if sqlerrm<>'Corte cerrado' then raise; end if; end;
 begin
  insert into raw.records values ('P3','ERP','E1','otra');
  raise exception 'Admitió duplicado';
 exception when unique_violation then null; end;
 begin
  insert into raw.records values ('P3','ERP','E4','ref4');
  insert into finance.transaction_sources values ('P3','ERP','E4','B','T4','H1','C',current_date,1,'cargo');
  raise exception 'Se mezclaron compañías';
 exception when foreign_key_violation then null; end;
 if not quality.evaluate('P3','C') then raise exception 'Revisión limpia falló'; end if;
 insert into raw.records values ('P3','ERP','E3','NUEVA');
 begin
  insert into automation.seals(pub,run_id) values ('P3','C');
  raise exception 'Se aceptó control viejo';
 exception when raise_exception then if sqlerrm<>'Calidad insuficiente' then raise; end if; end;
 if quality.evaluate('P3','D') then raise exception 'Pasó lote incompleto'; end if;
 insert into finance.transaction_sources values ('P3','ERP','E3','A','T3',null,null,date '2026-11-12',3500,'desconocido');
 insert into raw.records values ('P3','ADOBE','F2','sin-pareja');
 perform quality.evaluate('P3','E');
 if (select count(*) from quality.results where pub='P3' and run_id='E' and defects>0)<>6
 then raise exception 'No detectó los seis controles'; end if;
 if not exists(select from automation.audit_log where pub='P1' and entity='automation.seals')
 then raise exception 'Sin rastro de publicación'; end if;
 begin
  delete from automation.audit_log where pub='P1';
  raise exception 'Borrado permitido';
 exception when raise_exception then if sqlerrm<>'Solo anexar. Usar otra revisión.' then raise; end if; end;
end $$;
select pub,pending,total_minor,linked from reporting.vw_by_holder;
select pub,code,defects from reporting.vw_exceptions where run_id<>'E' order by pub,code;
rollback;
