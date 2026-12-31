// Crear parámetro de texto pRutaCuentas con la ruta local de cuentas.csv.
// Nombre enmascarado de cada cuenta. Sirve para leer el reporte, no para calcular.
let
    Fuente = Csv.Document(File.Contents(pRutaCuentas), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Cabecera = Table.PromoteHeaders(Fuente, [PromoteAllScalars=true]),
    Tipos = Table.TransformColumnTypes(Cabecera,{{"cuenta_id",type text},{"cuenta",type text}},"en-US")
in
    Table.Distinct(Tipos,{"cuenta_id"})
