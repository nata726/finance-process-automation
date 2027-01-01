-- Migración aditiva. analizar.py aporta la transacción, el rol y la huella.
create schema excel;
revoke all on schema excel from public;
create table excel.version (
 id boolean primary key default true check(id),
 huella text not null check(huella ~ '^[0-9a-f]{64}$')
);
create table excel.libros (
 huella text primary key check(huella ~ '^[0-9a-f]{64}$'),
 registrado timestamptz not null default clock_timestamp(),
 actor text not null default session_user,
 clase text not null default 'maestro_trial' check(clase='maestro_trial')
);
create table excel.hojas (
 huella text references excel.libros, hoja text, orden smallint not null check(orden>0),
 rango text not null, celdas int not null check(celdas>=0),
 formulas int not null check(formulas between 0 and celdas),
 primary key(huella,hoja), unique(huella,orden)
);
create table excel.columnas (
 huella text, hoja text, letra text check(letra ~ '^[A-Z]{1,3}$'),
 orden smallint not null check(orden>0), titulo text not null,
 tabla text not null check(tabla in ('apuntes','clasificacion','auxiliares')),
 campo text not null, formulas int not null check(formulas>=0),
 primary key(huella,hoja,letra), unique(huella,hoja,orden), unique(huella,hoja,tabla,campo),
 foreign key(huella,hoja) references excel.hojas
);
create table excel.dependencias (
 huella text, origen text, destino text, formulas int not null check(formulas>0),
 primary key(huella,origen,destino), check(origen<>destino),
 foreign key(huella,origen) references excel.hojas,
 foreign key(huella,destino) references excel.hojas
);
create table excel.errores (
 huella text, hoja text, celda text check(celda ~ '^[A-Z]{1,3}[1-9][0-9]*$'),
 error text not null, formula boolean not null, primary key(huella,hoja,celda),
 foreign key(huella,hoja) references excel.hojas
);

-- Una fila de origen tiene una sola compañía. La moneda se declara, nunca se deduce.
create table excel.apuntes (
 id bigint generated always as identity primary key,
 huella text not null, hoja text not null, fila int not null check(fila>=2),
 company text not null references core.companies, currency text not null references core.currencies,
 pic_ref text, tarjeta_ref text, operacion date, contabilizacion date not null,
 descripcion_ref text, categoria_banco text, tipo text, detalle_ref text,
 importe bigint not null, saldo bigint,
 unique(huella,hoja,fila), unique(id,company), unique(id,hoja),
 foreign key(huella,hoja) references excel.hojas,
 check((hoja='CC - Bank T' and operacion is not null and saldo is null and detalle_ref is null)
    or (hoja='ChK - Bank Transactions' and operacion is null and categoria_banco is null))
);
create table excel.clasificacion (
 id bigint primary key, hoja text not null, tipo2 text, categoria text, subcategoria text,
 proveedor_ref text, pais text, lugar text, descripcion3_ref text, notas_ref text,
 receipt text, activo text, codigo_pu text, pedido text, accion text, puntos text,
 foreign key(id,hoja) references excel.apuntes(id,hoja),
 check(case when hoja='CC - Bank T' then lugar is null else
    num_nonnulls(pais,receipt,activo,codigo_pu,accion,puntos)=0 end)
);
-- Caché original, distinta del mes que recalcula la vista. Vacíos conservan NULL.
create table excel.auxiliares (
 id bigint primary key references excel.apuntes, mpo text, proyecto text, ciudad text,
 fila_mpo integer check(fila_mpo>0), otros text, mes date, cuenta text,
 estado text not null check(estado in ('observado','error','vacio','sin_evaluar'))
);
-- Un enlace explícito para una correspondencia revisada uno a uno por libro.
alter table excel.apuntes add unique(id,company,huella);
create table excel.enlaces (
 id bigint primary key, company text not null, huella text not null, tx text not null,
 evidencia_ref text not null check(btrim(evidencia_ref)<>''),
 revisor_ref text not null check(btrim(revisor_ref)<>''),
 registrado timestamptz not null default clock_timestamp(),
 foreign key(id,company,huella) references excel.apuntes(id,company,huella),
 foreign key(company,tx) references finance.transactions,
 unique(company,huella,tx)
);
create view excel.v_periodos as
 select a.id,a.company,a.currency,a.huella,a.hoja,a.fila,a.importe,a.saldo,
 date_trunc('month',coalesce(a.operacion,a.contabilizacion)::timestamp)::date as mes_calculado,
 u.mes as mes_guardado, case when u.mes is null then 'sin_cache'
 when date_trunc('month',coalesce(a.operacion,a.contabilizacion)::timestamp)::date = u.mes
 then 'coincide' else 'revisar' end as control_mes
 from excel.apuntes a left join excel.auxiliares u using(id);
create view excel.v_control as
 select l.registrado, h.orden,h.hoja,h.rango,h.celdas,h.formulas,
 (select count(*) from excel.errores e where (e.huella,e.hoja)=(h.huella,h.hoja)) errores,
 (select count(*) from excel.columnas c where (c.huella,c.hoja)=(h.huella,h.hoja)) columnas,
 (select count(*) from excel.dependencias d where (d.huella,d.origen)=(h.huella,h.hoja)) dependencias
 from excel.hojas h join excel.libros l using(huella);
do $$ declare t text; begin
 foreach t in array array['version','libros','hojas','columnas','dependencias','errores',
                          'apuntes','clasificacion','auxiliares','enlaces'] loop
   execute format('create trigger immutable before update or delete on excel.%I for each row execute function automation.deny_change()',t);
 end loop;
end $$;
grant usage on schema excel to ifc_revision;
grant select on excel.v_control to ifc_revision;
