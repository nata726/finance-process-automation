-- Se aplica junto con modelo, control e ingesta bajo el rol propietario.
create schema piloto;
create table piloto.version (
  unica boolean primary key default true check(unica),
  huella text not null, instalada timestamptz not null default clock_timestamp()
);
create table piloto.intento (
  id bigint generated always as identity primary key,
  evento timestamptz not null default clock_timestamp(),
  actor text not null default session_user,
  lote text not null check(lote ~ '^[A-Za-z0-9_.-]{1,80}$'),
  resultado text not null check(resultado in ('inicio','nuevo','repetido','rechazado')),
  operacion uuid not null,
  unique(operacion,resultado)
);
create table piloto.captura (
  lote text primary key check(lote ~ '^[A-Za-z0-9_.-]{1,80}$'),
  huella text not null, recibida timestamptz not null default clock_timestamp(),
  actor text not null default session_user
);
create table piloto.adobe (
  lote text references piloto.captura, mes date check(extract(day from mes)=1),
  facturas int not null check(facturas>0),
  recibos int not null check(recibos between 0 and facturas),
  facturas_entregadas int not null check(facturas_entregadas between 0 and facturas),
  recibos_entregados int not null check(recibos_entregados between 0 and recibos),
  pares int not null check(pares between greatest(0,facturas_entregadas+recibos_entregados-facturas)
                           and least(facturas_entregadas,recibos_entregados)),
  cuentas_con_par_completo int not null check(cuentas_con_par_completo between 0 and pares),
  cuentas_segun_entregas int not null check(cuentas_segun_entregas>=0),
  primary key(lote,mes)
);
do $$ declare t text;
begin
 foreach t in array array['intento','captura','adobe','version'] loop
   execute format('create trigger immutable before update or delete on piloto.%I for each row execute function automation.deny_change()',t);
 end loop;
end $$;

create view reporting.vw_control_adobe as
 select c.lote,c.recibida,a.mes,a.facturas,a.recibos,a.facturas_entregadas,
 a.recibos_entregados,a.pares,a.facturas-a.pares as sin_par_entregado,
 a.cuentas_con_par_completo,a.cuentas_segun_entregas,
 a.cuentas_con_par_completo=a.cuentas_segun_entregas as coincide_recuento
 from piloto.adobe a join piloto.captura c using(lote);

create function piloto.marcar(id_operacion uuid, etiqueta text, estado text)
returns void language plpgsql security definer set search_path=pg_catalog,pg_temp as $$
begin
 if estado not in ('inicio','rechazado') then raise exception 'Estado incorrecto'; end if;
 if estado='rechazado' and not exists(
     select 1 from piloto.intento where operacion=id_operacion and lote=etiqueta
       and resultado='inicio' and actor=session_user) then raise exception 'Intento inexistente'; end if;
 insert into piloto.intento(lote,resultado,operacion) values(etiqueta,estado,id_operacion);
end $$;
create unique index final_unico on piloto.intento(operacion) where resultado<>'inicio';

create function piloto.cargar(id_operacion uuid, etiqueta text, datos jsonb)
returns text language plpgsql security definer set search_path=pg_catalog,pg_temp as $$
declare f jsonb; h text; estado text;
begin
 if not exists(select from piloto.intento where operacion=id_operacion and lote=etiqueta
        and resultado='inicio' and actor=session_user)
    or jsonb_typeof(datos) is distinct from 'array' or jsonb_array_length(datos)<>2
    or (datos->0->>'mes') is distinct from '2026-11-01'
    or (datos->1->>'mes') is distinct from '2026-12-01'
 then raise exception 'Ámbito de prueba inválido'; end if;
 h:=encode(sha256(convert_to(datos::text,'UTF8')),'hex');
 insert into piloto.captura(lote,huella) values(etiqueta,h) on conflict(lote) do nothing;
 if found then
  estado:='nuevo';
  for f in select value from jsonb_array_elements(datos) loop
   perform ingest.shape(f,'mes facturas recibos facturas_entregadas recibos_entregados pares cuentas_con_par_completo cuentas_segun_entregas');
   insert into piloto.adobe values(etiqueta,ingest.day(f->>'mes'),
      ingest.n(f,'facturas'),ingest.n(f,'recibos'),ingest.n(f,'facturas_entregadas'),
      ingest.n(f,'recibos_entregados'),ingest.n(f,'pares'),ingest.n(f,'cuentas_con_par_completo'),
      ingest.n(f,'cuentas_segun_entregas'));
  end loop;
 elsif exists(select from piloto.captura where lote=etiqueta and huella=h) then
  estado:='repetido';
 else raise exception 'Contenido distinto para el mismo lote'; end if;
 insert into piloto.intento(lote,resultado,operacion) values(etiqueta,estado,id_operacion);
 return estado;
end $$;

-- Las funciones de ingestión existentes siguen siendo las únicas entradas financieras.
alter function ingest.load_p1(jsonb) security definer;
alter function ingest.load_p1(jsonb) set search_path=pg_catalog,pg_temp;
alter function ingest.load_qb(jsonb) security definer;
alter function ingest.load_qb(jsonb) set search_path=pg_catalog,pg_temp;
revoke all on all functions in schema piloto,ingest,automation,quality from public;
grant usage on schema piloto to ifc_documentos;
grant execute on function piloto.marcar(uuid,text,text),piloto.cargar(uuid,text,jsonb) to ifc_documentos;
grant usage on schema reporting to ifc_lector;
grant select on reporting.vw_control_adobe,reporting.vw_by_holder,
 reporting.vw_missing_receipts,reporting.vw_execution_status,reporting.vw_qb_posted_snapshot to ifc_lector;
grant usage on schema quality,reporting,piloto to ifc_revision;
grant select on quality.contrast,quality.results,reporting.vw_exceptions,piloto.intento to ifc_revision;
-- Sin asignación a servicios ni personas. El ensayo financiero se habilita solo en la base sintética.
