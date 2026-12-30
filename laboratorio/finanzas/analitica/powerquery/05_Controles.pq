let
    T = #"01_Origen_Adobe",
    Primera = T{0},
    R = #table({"Indicador","Valor"},{
        {"Facturas",Text.From(Table.RowCount(T))},
        {"Cuentas",Text.From(List.Count(List.Distinct(T[cuenta_id])))},
        {"PDF verificados",Text.From(List.Sum(T[pdf_verificado]))},
        {"Con enlace registrado",Text.From(List.Sum(T[con_enlace]))},
        {"Sin enlace registrado",Text.From(Table.RowCount(T)-List.Sum(T[con_enlace]))},
        {"Cargos vinculados localmente",Text.From(List.Sum(T[cargo_vinculado]))},
        {"Última descarga UTC",Text.From(List.Max(T[ultima_descarga_utc]),"en-US")},
        {"Publicación CSV UTC",Text.From(Primera[extraccion_utc],"en-US")},
        {"Lectura Power Query UTC",Text.From(DateTimeZone.FixedUtcNow(),"en-US")},
        {"Nuevas en esta publicación",Text.From(Primera[nuevas])},
        {"Modificadas en esta publicación",Text.From(Primera[modificadas])},
        {"Sin cambios en esta publicación",Text.From(Primera[sin_cambios])},
        {"Corte",Primera[corte_id]},
        {"Cobertura", "Registro local; cobertura del portal pendiente"},
        {"Drive", "Enlace anotado; disponibilidad remota sin comprobar"}})
in
    R
