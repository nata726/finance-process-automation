// Lee el corte publicado. Antes: crear el parámetro de texto pRutaRecibos con la ruta completa de actual.csv.
let
    Fuente = Csv.Document(File.Contents(pRutaRecibos), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Cabecera = Table.PromoteHeaders(Fuente, [PromoteAllScalars=true]),
    Tipos = Table.TransformColumnTypes(Cabecera, {
        {"id", type text}, {"fecha", type date}, {"mes", type text}, {"titular", type text}, {"tarjeta", type text},
        {"comercio", type text}, {"po", type text}, {"importe", Currency.Type}, {"moneda", type text},
        {"situacion", type text}, {"dias", Int64.Type}, {"antiguedad", type text}, {"fecha_corte", type date},
        {"corte_id", type text}, {"esperadas", Int64.Type}, {"pendientes", Int64.Type}}, "en-US"),
    T = Table.Buffer(Tipos),
    Faltan = Table.SelectRows(T, each [situacion] = "Falta el recibo"),
    Resultado = if Table.IsEmpty(T) then error "El corte está vacío."
        else if Table.RowCount(T) <> T{0}[esperadas] then error "El corte está incompleto."
        else if Table.RowCount(Table.Distinct(T, {"id"})) <> Table.RowCount(T) then error "Hay cargos repetidos."
        else if Table.RowCount(Faltan) <> T{0}[pendientes] then error "Los pendientes no cuadran con el corte."
        else T
in
    Resultado
