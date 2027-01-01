-- SQLite de la ficha 8, modo ro, sin crear tablas. Una fila por mes de factura.
-- El recibo se relaciona por proveedor y clave. Los identificadores no salen de SQLite.
with docs as (
  select substr(f.fecha,1,7) as periodo, f.cuenta as cuenta,
    case when nullif(r.archivo,'') is not null or nullif(r.entrega,'') is not null then 1 else 0 end as recibo,
    case when nullif(f.entrega,'') is not null then 1 else 0 end as fe,
    case when nullif(r.entrega,'') is not null then 1 else 0 end as re
  from facturas f left join recibos r on r.proveedor=f.proveedor and r.clave=f.clave
  where f.proveedor='adobe' and substr(f.fecha,1,7) in ('2026-11','2026-12')
), por_cuenta as (
  select periodo,cuenta,count(*) n,sum(recibo) r,sum(fe) f_ent,sum(re) r_ent,
    sum(fe*re) par,case when nullif(trim(cuenta),'') is not null then min(fe*re) else 0 end completa
  from docs group by periodo,cuenta
)
select periodo||'-01' mes,sum(n) facturas,sum(r) recibos,sum(f_ent) facturas_entregadas,
 sum(r_ent) recibos_entregados,sum(par) pares,sum(completa) cuentas_con_par_completo,
 (select count(distinct e.cuenta) from entregas e where e.mes=periodo and e.proveedor='adobe'
    and e.factura='en Drive' and e.recibo='en Drive') cuentas_segun_entregas
from por_cuenta group by periodo order by periodo;
