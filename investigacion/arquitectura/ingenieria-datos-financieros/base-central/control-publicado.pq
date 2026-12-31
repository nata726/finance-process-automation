// Parámetros de texto pArchivoP1 y pPublicacionP1. CSV UTF-8 de una publicación aprobada.
let
    Cabecera = Table.PromoteHeaders(Csv.Document(File.Contents(pArchivoP1),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]), [PromoteAllScalars=true]),
    T = Table.Buffer(Table.TransformColumnTypes(Cabecera,{
        {"pub",type text},{"company",type text},{"currency",type text},{"scale",Int64.Type},
        {"tx",type text},{"holder",type text},{"day_tx",type date},{"erp_minor",Int64.Type},
        {"daniel_minor",Int64.Type},{"expected_rows",Int64.Type},{"expected_sum",Int64.Type}
    },"en-US")),
    Meta = Table.Distinct(Table.SelectColumns(T,{"pub","company","currency","scale","cutoff","period_start","period_end","revision","expected_rows","expected_sum"})),
    C = if Table.RowCount(Meta)<>1 then error "Corte vacío o mezclado." else Meta{0},
    N = Table.RowCount(T),
    Control = if C[pub]<>pPublicacionP1 or C[expected_rows]<>N then error "Revisión o cobertura incorrecta."
        else if Table.RowCount(Table.Distinct(T,{"tx"}))<>N then error "Cargo duplicado."
        else if Table.RowCount(Table.SelectRows(T, each [tx]=null or [tx]="" or [erp_minor]=null or [erp_minor]<=0 or [erp_minor]<>[daniel_minor]))>0
            then error "Revisar identidades e importes."
        else if List.Sum(T[erp_minor],Precision.Decimal)<>C[expected_sum] then error "Suma diferente."
        else Table.RemoveColumns(T,{"expected_rows","expected_sum"})
in
    Control
