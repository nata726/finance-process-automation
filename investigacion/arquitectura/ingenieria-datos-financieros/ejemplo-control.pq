// Solo demostración. Tres proyecciones ficticias de una misma publicación.
// caso_id representa el cruce previo revisado. No existe en los tres originales.
// Los importes son magnitudes de cargos en USD expresadas en centavos.
let
    ERP = #table({"publicacion","empresa","moneda","caso_id","erp_id","persona_erp","erp_centavos"},{
        {"DEMO-01","A","USD","C01","E01","T1",2000},
        {"DEMO-01","A","USD","C02","E02","T1",3500},
        {"DEMO-01","A","USD","C03","E03","T2",1500},
        {"DEMO-01","A","USD","C04","E04","T2",3000}
    }),
    Daniel = #table({"publicacion","empresa","moneda","caso_id","fila_daniel","persona_daniel","daniel_centavos"},{
        {"DEMO-01","A","USD","C01","D01","T1",2000},
        {"DEMO-01","A","USD","C02","D02","T1",3500},
        {"DEMO-01","A","USD","C03","D03","T2",1500},
        {"DEMO-01","A","USD","C05","D05","T2",3000}
    }),
    Adobe = #table({"publicacion","empresa","moneda","caso_id","factura_id","documento_id","tipo"},{
        {"DEMO-01","A","USD","C01","F01","PDF-A","Factura"},
        {"DEMO-01","A","USD","C01","F01","PDF-B","Recibo"}
    }),
    K = {"publicacion","empresa","moneda","caso_id"},
    validar = (t as table, id as text, n as number) as table =>
        if Table.RowCount(t) <> n or Table.RowCount(Table.Distinct(t,{id})) <> n
            or List.AnyTrue(List.Transform(Table.ToRows(t), each List.Contains(_,null) or List.Contains(_,"")))
            or Table.RowCount(Table.SelectRows(t, each [publicacion]="DEMO-01" and [empresa]="A" and [moneda]="USD")) <> n
        then error "Revisar lote, identificador, cobertura o alcance del ejemplo."
        else t,
    fuente = (t as table, id as text) as table =>
        let u = validar(t,id,4)
        in if Table.RowCount(Table.Distinct(u,K)) <> 4 then error "Caso repetido en la fuente." else u,
    E = fuente(ERP,"erp_id"),
    D = fuente(Daniel,"fila_daniel"),
    A = validar(Adobe,"documento_id",2),
    Evidencia = Table.Group(A,K,{{"pdf", each Table.RowCount(_), Int64.Type},
        {"facturas", each List.Count(List.Distinct([factura_id])), Int64.Type}}),
    SinCargo = Table.NestedJoin(Evidencia,K,E,K,"cargo",JoinKind.LeftAnti),
    Universo = Table.Distinct(Table.Combine({Table.SelectColumns(E,K),Table.SelectColumns(D,K)})),
    unir = (t as table, s as table, campos as list) as table =>
        Table.ExpandTableColumn(Table.NestedJoin(t,K,s,K,"detalle",JoinKind.LeftOuter),"detalle",campos,campos),
    Uno = unir(Universo,E,{"erp_id","persona_erp","erp_centavos"}),
    Dos = unir(Uno,D,{"fila_daniel","persona_daniel","daniel_centavos"}),
    Tres = unir(Dos,Evidencia,{"pdf","facturas"}),
    Control = Table.AddColumn(Tres,"contraste", each
        if [erp_id]=null then "Solo Daniel"
        else if [fila_daniel]=null then "Solo ERP"
        else if [persona_erp]<>[persona_daniel] or [erp_centavos]<>[daniel_centavos] then "Revisar pareja"
        else "Común",type text),
    Resultado = if not Table.IsEmpty(SinCargo) then error "Evidencia fuera del universo ERP del ejemplo."
        else if Table.RowCount(Control)<>Table.RowCount(Universo)
           or List.NonNullCount(Control[erp_id])<>4 or List.NonNullCount(Control[fila_daniel])<>4
           or List.Sum(Control[erp_centavos])<>10000 or List.Sum(Control[daniel_centavos])<>10000
           or List.Sum(Control[pdf])<>2
        then error "El ejemplo no conserva los controles de origen."
        else Table.Sort(Control,{{"caso_id",Order.Ascending}})
in
    Resultado
