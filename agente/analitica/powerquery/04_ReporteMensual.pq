let
    T = #"01_Origen_Adobe",
    Agrupado = Table.Group(T,{"mes","moneda"},{
        {"Facturas",each Table.RowCount(_),Int64.Type},
        {"Facturacion",each List.Sum([importe]),Currency.Type},
        {"Con enlace registrado",each List.Sum([con_enlace]),Int64.Type},
        {"Sin enlace registrado",each Table.RowCount(_)-List.Sum([con_enlace]),Int64.Type}})
in
    Table.Sort(Agrupado,{{"mes",Order.Ascending},{"moneda",Order.Ascending}})
