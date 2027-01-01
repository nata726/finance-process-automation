-- Solo en ifcore_pruebas. El ejecutor abre una transacción que termina en rollback.
do $$
declare h text := repeat('a',64); a bigint; b bigint;
begin
 if (select name from ingest.environment) is distinct from 'demo' then raise exception 'Destino'; end if;
 insert into excel.libros(huella) values(h);
 insert into excel.hojas values(h,'CC - Bank T',1,'A1:AB2',56,7),
                              (h,'ChK - Bank Transactions',2,'A1:W2',46,7);
 insert into excel.apuntes(huella,hoja,fila,company,currency,operacion,contabilizacion,importe)
 values(h,'CC - Bank T',2,'A','USD','2026-01-31','2026-02-02',-1234) returning id into a;
 insert into excel.apuntes(huella,hoja,fila,company,currency,contabilizacion,importe,saldo)
 values(h,'ChK - Bank Transactions',2,'A','USD','2026-02-02',1234,98765) returning id into b;
 insert into excel.clasificacion(id,hoja,receipt) values(a,'CC - Bank T','interno');
 insert into excel.auxiliares(id,mes,estado) values(a,'2026-01-01','observado'),(b,'2026-01-01','observado');
 if not exists(select from excel.v_periodos where id=a and control_mes='coincide'
       and mes_calculado='2026-01-01' and importe=-1234)
 or not exists(select from excel.v_periodos where id=b and control_mes='revisar'
       and mes_calculado='2026-02-01' and saldo=98765 and importe=1234)
 then raise exception 'Mes, signo o saldo'; end if;
 begin
   insert into excel.apuntes(huella,hoja,fila,company,currency,operacion,contabilizacion,importe)
   values(h,'CC - Bank T',2,'A','USD','2026-01-31','2026-02-02',-1234);
   raise exception 'Duplicado aceptado';
 exception when unique_violation then null; end;
 begin
   insert into excel.clasificacion(id,hoja,receipt) values(b,'ChK - Bank Transactions','interno');
   raise exception 'Campo ajeno a ChK';
 exception when check_violation then null; end;
 begin
   insert into excel.apuntes(huella,hoja,fila,company,currency,contabilizacion,importe)
   values(h,'CC - Bank T',3,'A','USD','2026-02-02',0);
   raise exception 'Falta operación';
 exception when check_violation then null; end;
 begin
   update excel.apuntes set importe=1 where id=a;
   raise exception 'Modificación permitida';
 exception when raise_exception then if sqlerrm <> 'Solo anexar. Usar otra revisión.' then raise; end if; end;
 insert into core.companies values('DEMO-B-EXCEL','ORG-DEMO-B-EXCEL','REALM-DEMO-B-EXCEL');
 insert into finance.transactions values('A','tx-excel'),('DEMO-B-EXCEL','tx-excel');
 begin
   insert into excel.enlaces(id,company,huella,tx,evidencia_ref,revisor_ref)
      values(a,'DEMO-B-EXCEL',h,'tx-excel','ev','rev');
   raise exception 'Cruce entre compañías';
 exception when foreign_key_violation then null; end;
 insert into excel.enlaces(id,company,huella,tx,evidencia_ref,revisor_ref)
      values(a,'A',h,'tx-excel','ev','rev');
 begin
   insert into excel.enlaces(id,company,huella,tx,evidencia_ref,revisor_ref)
      values(b,'A',h,'tx-excel','ev','rev');
   raise exception 'Enlace repetido';
 exception when unique_violation then null; end;
 if has_table_privilege('ifc_revision','excel.apuntes','select')
    or not has_table_privilege('ifc_revision','excel.v_control','select')
    or has_table_privilege('ifc_ingesta','excel.apuntes','insert')
 then raise exception 'Permisos inesperados'; end if;
end $$;
