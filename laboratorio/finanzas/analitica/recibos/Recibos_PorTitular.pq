// Pendientes por titular. Solo agrupa: el estado ya viene decidido en el corte.
let
    Faltan = Table.SelectRows(Recibos_Origen, each [situacion] = "Falta el recibo"),
    Agrupado = Table.Group(Faltan, {"titular"}, {
        {"Pendientes", each Table.RowCount(_), Int64.Type},
        {"0 a 30 días", each Table.RowCount(Table.SelectRows(_, each [antiguedad] = "0 a 30 días")), Int64.Type},
        {"31 a 60 días", each Table.RowCount(Table.SelectRows(_, each [antiguedad] = "31 a 60 días")), Int64.Type},
        {"Más de 60 días", each Table.RowCount(Table.SelectRows(_, each [antiguedad] = "Más de 60 días")), Int64.Type},
        {"Corte", each List.Max([fecha_corte]), type date}})
in
    Table.Sort(Agrupado, {{"Pendientes", Order.Descending}, {"titular", Order.Ascending}})
