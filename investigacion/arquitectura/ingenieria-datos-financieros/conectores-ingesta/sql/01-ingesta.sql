-- Solo para el esquema de referencia en una base desechable.
-- El canal de escritura de prueba recibe proyecciones, nunca respuestas HTTP completas.
begin;
create schema ingest;
create table ingest.environment (
 singleton boolean primary key default true check(singleton),
 name text not null check(name in ('demo','desarrollo','produccion'))
);
create table ingest.intakes (
 stream text check(stream in ('P1','QB')), batch text check(btrim(batch)<>''),
 company text not null references core.companies, digest text not null,
 received_at timestamptz not null default clock_timestamp(),
 db_actor text not null default session_user, primary key(stream,batch),
 unique(stream,company,digest)
);
create table ingest.qb_snapshot (
 stream text default 'QB' check(stream='QB') not null, batch text primary key,
 realm text not null, since_day date not null, until_day date not null,
 observed_at timestamptz not null, catalog_size int not null check(catalog_size>0),
 total bigint not null check(total>=0), evidence_ref text not null,
 foreign key(stream,batch) references ingest.intakes, check(since_day<=until_day)
);
create table ingest.qb_account (
 batch text references ingest.qb_snapshot, account_id text,
 account_type text not null, posted_count bigint not null check(posted_count>=0),
 primary key(batch,account_id)
);
create unique index one_link_per_cut on finance.reconciliations(pub,relation_ref);
create view reporting.vw_qb_posted_snapshot as
 select i.company,s.batch,s.since_day,s.until_day,s.observed_at,s.catalog_size,s.total,
 a.account_id,a.account_type,a.posted_count,null::bigint as bank_pending
 from ingest.qb_snapshot s join ingest.intakes i using(stream,batch)
 join ingest.qb_account a using(batch);
do $$
declare t text;
begin
 foreach t in array array['environment','intakes','qb_snapshot','qb_account'] loop
  execute format('create trigger immutable before update or delete on ingest.%I for each row execute function automation.deny_change()',t);
 end loop;
end $$;

-- Esquema cerrado. Campos no previstos requieren otra versión.
create function ingest.shape(obj jsonb, names text) returns void language plpgsql as $$
declare keys text[]:=string_to_array(names,' ');
begin
 if jsonb_typeof(obj) is distinct from 'object' or not (obj ?& keys) or obj-keys <> '{}'::jsonb
 then raise exception 'Contrato incompleto o campos no permitidos'; end if;
end $$;
create function ingest.ref(obj jsonb,k text) returns text language plpgsql as $$
begin
 if jsonb_typeof(obj->k) is distinct from 'string' or (obj->>k) !~ '^[A-Za-z0-9][A-Za-z0-9._:-]{0,119}$'
 then raise exception 'Referencia ausente o no normalizada: %',k; end if;
 return obj->>k;
end $$;
create function ingest.n(obj jsonb,k text) returns bigint language plpgsql as $$
begin
 if jsonb_typeof(obj->k) is distinct from 'number' or (obj->>k) !~ '^[0-9]+$'
 then raise exception 'Se esperaba entero no negativo: %',k; end if;
 return (obj->>k)::bigint;
end $$;
create function ingest.instant(v text) returns timestamptz language plpgsql as $$
begin
 if v is null or v !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(Z|[+-][0-9]{2}:[0-9]{2})$'
 then raise exception 'Instante sin zona o formato incorrecto'; end if;
 return v::timestamptz;
end $$;
create function ingest.day(v text) returns date language plpgsql as $$
begin
 if v is null or v !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then raise exception 'Fecha no ISO'; end if;
 return v::date;
end $$;

-- Llamar únicamente desde las dos funciones de entrada en la misma transacción.
create function ingest.claim(route text, j jsonb) returns boolean language plpgsql as $$
declare b text:=ingest.ref(j,'batch'); c text:=ingest.ref(j,'company'); h text;
begin
 if (j->>'version') is distinct from 'v1' or not exists(select from ingest.environment where name=j->>'environment')
 then raise exception 'Versión o ambiente incorrecto'; end if;
 h:=encode(sha256(convert_to((j-'batch')::text,'UTF8')),'hex');
 insert into ingest.intakes(stream,batch,company,digest) values(route,b,c,h)
 on conflict(stream,batch) do nothing;
 if found then return true; end if;
 if not exists(select from ingest.intakes i where i.stream=route and i.batch=b and i.digest=h)
 then raise exception 'Lote reutilizado con cambios'; end if;
 return false;
end $$;

create function ingest.load_p1(j jsonb) returns text language plpgsql as $$
declare p text:=ingest.ref(j,'batch'); c text:=ingest.ref(j,'company');
 m text:=ingest.ref(j,'currency'); b jsonb; r jsonb; s text; k text; t text; h text;
begin
 perform ingest.shape(j,'version environment batch company org currency scale start end cutoff revision lots');
 if not exists(select from core.companies where company=c and erp_org=ingest.ref(j,'org'))
 or not exists(select from core.currencies where currency=m and scale=ingest.n(j,'scale'))
 then raise exception 'Organización, moneda o escala desconocida'; end if;
 if not ingest.claim('P1',j) then return 'repetido'; end if;
 select digest into strict h from ingest.intakes where stream='P1' and batch=p;
 insert into automation.publications values(p,c,m,ingest.day(j->>'start'),ingest.day(j->>'end'),
  ingest.instant(j->>'cutoff'),ingest.n(j,'revision'),'p1-v1',h);
 perform ingest.shape(j->'lots','ERP DANIEL ADOBE');
 foreach s in array array['ERP','DANIEL','ADOBE'] loop
  b:=j->'lots'->s;
  perform ingest.shape(b,'company currency ref observed expected expected_minor complete rows');
  if ingest.ref(b,'company')<>c or ingest.ref(b,'currency')<>m
    or jsonb_typeof(b->'complete')<>'boolean' or jsonb_typeof(b->'rows')<>'array'
    or (s='ADOBE' and b->'expected_minor'<>'null'::jsonb)
  then raise exception 'Ámbito o manifiesto inválido'; end if;
  insert into automation.extraction_batches values(p,s,ingest.ref(b,'ref'),ingest.n(b,'expected'),
   case when s<>'ADOBE' then ingest.n(b,'expected_minor') end,(b->>'complete')::boolean,ingest.instant(b->>'observed'));
  for r in select value from jsonb_array_elements(b->'rows') loop
   k:=ingest.ref(r,'origin');
   insert into raw.records values(p,s,k,ingest.ref(r,'evidence'));
   if s='ADOBE' then
    perform ingest.shape(r,'origin evidence tx erp_origin relation minor');
    if ingest.n(r,'minor')=0 then raise exception 'Factura sin importe'; end if;
    if r->'tx'='null'::jsonb and r->'relation'='null'::jsonb and r->'erp_origin'='null'::jsonb then
     continue; -- Q05 hará visible la falta de vínculo.
    end if;
    t:=ingest.ref(r,'tx');
    if not exists(select from finance.transaction_sources f where f.pub=p and f.src='ERP'
      and f.tx=t and f.origin_id=ingest.ref(r,'erp_origin') and f.minor=ingest.n(r,'minor') and f.direction='cargo')
    then raise exception 'Adobe sin cargo compatible'; end if;
    insert into finance.reconciliations(pub,tx,invoice_ref,relation_ref)
     values(p,t,k,ingest.ref(r,'relation'));
   else
    perform ingest.shape(r,'origin evidence tx holder card day minor direction');
    t:=ingest.ref(r,'tx');
    insert into finance.transactions values(c,t) on conflict do nothing;
    insert into finance.transaction_sources values(p,s,k,c,t,
      case when r->'holder'<>'null'::jsonb then ingest.ref(r,'holder') end,
      case when r->'card'<>'null'::jsonb then ingest.ref(r,'card') end,
      ingest.day(r->>'day'),ingest.n(r,'minor'),ingest.ref(r,'direction'));
   end if;
  end loop;
 end loop;
 -- Nunca inventar aprobación. El primer control queda normalmente en Q06.
 perform quality.evaluate(p,'ingesta-v1');
 return 'candidato';
end $$;

create function ingest.load_qb(j jsonb) returns text language plpgsql as $$
declare p text:=ingest.ref(j,'batch'); c text:=ingest.ref(j,'company'); a jsonb;
begin
 perform ingest.shape(j,'version environment batch company realm start end observed catalog_size total bank_pending evidence accounts');
 if not exists(select from core.companies where company=c and qb_realm=ingest.ref(j,'realm'))
 or j->'bank_pending'<>'null'::jsonb or jsonb_typeof(j->'accounts')<>'array'
 or jsonb_array_length(j->'accounts') not between 1 and ingest.n(j,'catalog_size')
 then raise exception 'Sin alcance contable verificable'; end if;
 if not ingest.claim('QB',j) then return 'repetido'; end if;
 insert into ingest.qb_snapshot(batch,realm,since_day,until_day,observed_at,catalog_size,total,evidence_ref)
 values(p,j->>'realm',ingest.day(j->>'start'),ingest.day(j->>'end'),ingest.instant(j->>'observed'),
  ingest.n(j,'catalog_size'),ingest.n(j,'total'),ingest.ref(j,'evidence'));
 for a in select value from jsonb_array_elements(j->'accounts') loop
  perform ingest.shape(a,'id type count');
  insert into ingest.qb_account values(p,ingest.ref(a,'id'),ingest.ref(a,'type'),ingest.n(a,'count'));
 end loop;
 if (select sum(posted_count) from ingest.qb_account where batch=p)<>ingest.n(j,'total')
 then raise exception 'El desglose contable no suma el total'; end if;
 return 'contable';
end $$;
revoke all on all functions in schema ingest from public;
commit;
