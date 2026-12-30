import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
nodes = []


def node(name, kind, version, x, y, parameters):
    nodes.append({"id": f"node-{len(nodes)+1}", "name": name, "type": f"n8n-nodes-base.{kind}",
                  "typeVersion": version, "position": [x, y], "parameters": parameters})


node("Inicio manual", "manualTrigger", 1, 0, 0, {})
node("Elegir caso", "set", 3.4, 220, 0, {
    "assignments": {"assignments": [
        {"id": "case", "name": "case_id", "value": "ALL", "type": "string"}]},
    "options": {}})
node("Casos ficticios", "code", 2, 440, 0, {"jsCode":
    "const {case_id:selected} = $input.first().json;\n"
    "const cases = selected==='ALL' ? ['T01','T03','T04','T04','T05'] : [selected];\n"
    "return cases.map((case_id,index) => ({json:{\n"
    "  case_id, executor:'playwright', idempotency_key: 'n8n-' + $execution.id + '-' + index\n"
    "}}));"})
node("Uno por vez", "splitInBatches", 3, 660, 0, {"batchSize": 1, "options": {}})

auth = {"sendHeaders": True, "headerParameters": {"parameters": [
    {"name": "Authorization", "value": "Bearer lab-only-not-a-real-secret"}]}}
node("Crear ejecución", "httpRequest", 4.2, 880, 100, {
    "method": "POST", "url": "http://127.0.0.1:8766/lab/runs", **auth,
    "sendBody": True, "specifyBody": "json", "jsonBody": "={{ JSON.stringify($json) }}",
    "options": {"timeout": 15000}})
node("Esperar 2 segundos", "wait", 1.1, 1100, 100, {"amount": 2, "unit": "seconds"})
node("Consultar ejecución", "httpRequest", 4.2, 1320, 100, {
    "url": "={{ 'http://127.0.0.1:8766/lab/runs/' + $json.run_id }}", **auth, "options": {"timeout": 15000}})
node("Sigue en proceso", "if", 2.2, 1540, 100, {
    "conditions": {"options": {"caseSensitive": True, "leftValue": "", "typeValidation": "strict", "version": 2},
                   "conditions": [{"id": "pending", "leftValue": "={{ ['queued','running'].includes($json.status) }}",
                                   "rightValue": "", "operator": {"type": "boolean", "operation": "true", "singleValue": True}}],
                   "combinator": "and"}, "options": {}})
node("Leer informe", "httpRequest", 4.2, 1760, 200, {
    "url": "={{ 'http://127.0.0.1:8766/lab/runs/' + $json.run_id + '/report' }}", **auth,
    "options": {"timeout": 15000}})
node("Resultados del piloto", "code", 2, 880, -220, {"jsCode":
    "const results=$input.all().map(item=>item.json);\n"
    "return [{json:{data_classification:'fictitious',total:results.length,\n"
    "  passed:results.filter(r=>r.case_verdict==='pass').length,\n"
    "  executor:'playwright', note:'Piloto con datos ficticios y verificación independiente.',results}}];"})


def link(target):
    return {"node": target, "type": "main", "index": 0}


workflow = {
    "id": "InflightInvoiceLab01", "name": "Inflight piloto de facturas ficticias con Playwright",
    "active": False, "nodes": nodes, "connections": {
        "Inicio manual": {"main": [[link("Elegir caso")]]},
        "Elegir caso": {"main": [[link("Casos ficticios")]]},
        "Casos ficticios": {"main": [[link("Uno por vez")]]},
        "Uno por vez": {"main": [[link("Resultados del piloto")], [link("Crear ejecución")]]},
        "Crear ejecución": {"main": [[link("Esperar 2 segundos")]]},
        "Esperar 2 segundos": {"main": [[link("Consultar ejecución")]]},
        "Consultar ejecución": {"main": [[link("Sigue en proceso")]]},
        "Sigue en proceso": {"main": [[link("Esperar 2 segundos")], [link("Leer informe")]]},
        "Leer informe": {"main": [[link("Uno por vez")]]},
    }, "settings": {"executionOrder": "v1", "executionTimeout": 3600,
                    "saveDataSuccessExecution": "all", "saveDataErrorExecution": "all"},
    "pinData": {}, "tags": [],
}
out = ROOT / "n8n/invoice-pilot.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps(workflow, indent=2, ensure_ascii=False) + "\n")
print(out)
