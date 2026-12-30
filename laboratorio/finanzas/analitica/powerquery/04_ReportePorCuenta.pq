let
    T = #"01_Origen_Adobe",
    Agrupado = Table.Group(T,{"cuenta_id","moneda"},{
        {"Facturas",each Table.RowCount(_),Int64.Type},
        {"Facturacion",each List.Sum([importe]),Currency.Type},
        {"Con enlace registrado",each List.Sum([con_enlace]),Int64.Type},
        {"Sin enlace registrado",each Table.RowCount(_)-List.Sum([con_enlace]),Int64.Type}}),
    Unido = Table.NestedJoin(Agrupado,{"cuenta_id"},#"02_Cuentas",{"cuenta_id"},"Nombre",JoinKind.LeftOuter),
    Nombre = Table.ExpandTableColumn(Unido,"Nombre",{"cuenta"},{"cuenta"}),
    SinVacios = Table.ReplaceValue(Nombre,null,"Sin nombre",Replacer.ReplaceValue,{"cuenta"}),
    Columnas = Table.SelectColumns(SinVacios,{"cuenta","moneda","Facturas","Facturacion","Con enlace registrado","Sin enlace registrado"})
in
    Table.Sort(Columnas,{{"cuenta",Order.Ascending},{"moneda",Order.Ascending}})
