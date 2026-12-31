// Crear parámetro de texto pRutaAdobe con la ruta local de actual.csv.
// CSV completo y metadatos se publican juntos. No importar la carpeta cortes.
let
    Fuente = Csv.Document(File.Contents(pRutaAdobe), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Cabecera = Table.PromoteHeaders(Fuente, [PromoteAllScalars=true]),
    Campos = {"id","cuenta_id","fecha","mes","moneda","importe","validacion","pdf_verificado","con_enlace","cargo_vinculado","documento_sha256","version","ultima_descarga_utc","extraccion_utc","corte_id","esperadas","nuevas","modificadas","sin_cambios","anterior_corte_id"},
    Estructura = if List.Count(Table.ColumnNames(Cabecera)) <> List.Count(Campos)
        or not List.IsEmpty(List.Difference(Campos,Table.ColumnNames(Cabecera)))
        then error "Cambió la estructura. Conservar resultado anterior." else Table.SelectColumns(Cabecera,Campos),
    Tipos = Table.TransformColumnTypes(Estructura,{
        {"id",type text},{"cuenta_id",type text},{"fecha",type date},{"mes",type text},
        {"moneda",type text},{"importe",Currency.Type},{"validacion",type text},
        {"pdf_verificado",Int64.Type},{"con_enlace",Int64.Type},{"cargo_vinculado",Int64.Type},
        {"documento_sha256",type text},{"version",type text},{"ultima_descarga_utc",type datetimezone},
        {"extraccion_utc",type datetimezone},{"corte_id",type text},{"esperadas",Int64.Type},
        {"nuevas",Int64.Type},{"modificadas",Int64.Type},{"sin_cambios",Int64.Type},
        {"anterior_corte_id",type text}},"en-US"),
    T = Table.Buffer(Tipos),
    N = Table.RowCount(T),
    FilasInvalidas = Table.SelectRows(T,each [id]=null or Text.Length([id])<>64
        or [cuenta_id]=null or Text.Length([cuenta_id])<>64 or [fecha]=null
        or [mes]<>Date.ToText([fecha],"yyyy-MM","en-US") or [importe]=null
        or not List.Contains({"USD","EUR","GBP","CAD","COP","JPY","KWD"},[moneda])
        or [validacion]<>"consistente" or [pdf_verificado]<>1
        or not List.Contains({0,1},[con_enlace]) or not List.Contains({0,1},[cargo_vinculado])
        or [esperadas]<>N or [nuevas]<0 or [modificadas]<0 or [sin_cambios]<0
        or [nuevas]+[modificadas]+[sin_cambios]<>N),
    Metadatos = Table.RowCount(Table.Distinct(Table.SelectColumns(T,
        {"corte_id","extraccion_utc","esperadas","nuevas","modificadas","sin_cambios","anterior_corte_id"}))),
    Resultado = if N=0 then error "Origen vacío. Conservar último corte válido."
        else if not Table.IsEmpty(Table.SelectRowsWithErrors(T)) then error "Error de tipos."
        else if not Table.IsEmpty(FilasInvalidas) or Metadatos<>1
            or Table.RowCount(Table.Distinct(T,{"id"}))<>N then error "Corte incompleto o inconsistente."
        else T
in
    Resultado
