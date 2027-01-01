// Solo el ejemplo sintético de ejemplo.py. Base efímera, sin servidor.
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';
const { PGlite } = createRequire(process.cwd() + '/prueba.cjs')('@electric-sql/pglite');
const { p1, qb } = JSON.parse(readFileSync(0, 'utf8'));
const db = new PGlite();
const value = async (q, args=[]) => Object.values((await db.query(q,args)).rows[0])[0];
const recibos = async j => Object.values((await db.sql`select ingest.load_p1(${JSON.stringify(j)}::jsonb)`).rows[0])[0];
const mayor = async j => Object.values((await db.sql`select ingest.load_qb(${JSON.stringify(j)}::jsonb)`).rows[0])[0];
const fallos = async p => Object.values((await db.sql`select string_agg(code,',' order by code) from quality.results where pub=${p} and run_id='ingesta-v1' and defects>0`).rows[0])[0];
try {
  for (const f of ['../../base-central/sql/01-modelo.sql','../../base-central/sql/02-control.sql',
                   '../sql/01-ingesta.sql']) {
    await db.exec(readFileSync(new URL(f,import.meta.url),'utf8'));
  }
  await db.exec("insert into core.companies values ('A','ORG-A','REALM-A'); insert into core.currencies values ('USD',2); insert into ingest.environment(name) values ('demo')");
  await assert.rejects(recibos({...p1,extra:true}), /Contrato/);
  await assert.rejects(recibos({...p1,environment:'desarrollo'}), /ambiente/);
  await assert.rejects(recibos({...p1,org:'ORG-B'}), /Organización/);
  const malo = structuredClone(p1);
  malo.lots.ADOBE.rows[0].erp_origin='E2';
  await assert.rejects(recibos(malo), /Adobe/);
  malo.lots.ADOBE.rows[0].erp_origin='E1';
  malo.lots.ADOBE.rows[0].minor++;
  await assert.rejects(recibos(malo), /Adobe/);
  assert.equal(await value('select count(*) from ingest.intakes'),0);
  assert.equal(await value('select count(*) from raw.records'),0);
  assert.equal(await recibos(p1),'candidato');
  assert.equal(await recibos(p1),'repetido');
  await assert.rejects(recibos({...p1,revision:2}), /reutilizado/);
  await assert.rejects(recibos({...p1,batch:'OTRO'}), /unique/i);
  assert.equal(await value('select count(*) from raw.records'),3);
  assert.equal(await fallos('P1-1'),'Q06');
  assert.equal(await value('select count(*) from reporting.vw_by_holder'),0);
  await assert.rejects(db.exec("insert into automation.seals(pub,run_id) values ('P1-1','ingesta-v1')"),/Calidad/);
  // Este paso simula al revisor, fuera de la ingesta.
  await db.exec("insert into finance.decisions values ('P1-1','ERP','T1','validado','D','REV',now()); select quality.evaluate('P1-1','REV'); insert into automation.seals(pub,run_id) values ('P1-1','REV')");
  const revision = structuredClone(p1);
  revision.revision=2;
  revision.batch='P1-2';
  revision.lots.ERP.rows[0].direction='desconocido';
  Object.assign(revision.lots.ADOBE.rows[0],{tx:null,relation:null,erp_origin:null});
  await recibos(revision);
  assert.equal(await fallos('P1-2'),'Q03,Q04,Q05,Q06');
  const parcial=structuredClone(p1);
  parcial.batch='P1-3';
  parcial.revision=3;
  parcial.lots.DANIEL.complete=false;
  parcial.lots.DANIEL.expected_minor++;
  await recibos(parcial);
  assert.equal(await fallos('P1-3'),'Q01,Q02,Q06');
  await assert.rejects(mayor({...qb,realm:'B'}), /alcance/);
  await assert.rejects(mayor({...qb,bank_pending:0}), /alcance/);
  await assert.rejects(mayor({...qb,total:2}), /desglose/);
  assert.equal(await mayor(qb),'contable');
  assert.equal(await mayor(qb),'repetido');
  assert.equal(await value('select posted_count from reporting.vw_qb_posted_snapshot'),1);
  assert.equal(await value('select bank_pending from reporting.vw_qb_posted_snapshot'),null);
  const resumen=(await db.query('select pub,pending,total_minor,linked from reporting.vw_by_holder')).rows;
  assert.deepEqual(resumen.map(r=>[r.pub,Number(r.pending),Number(r.total_minor),Number(r.linked)]),[['P1-1',1,1070,1]]);
  assert.equal(await value('select count(*) from ingest.intakes'),4);
  console.log('OK · P1-1 conserva un cargo con respaldo. P1-2 y P1-3 en revisión. QB separado.');
} catch (e) {
  console.error(e.message);
  process.exitCode=1;
} finally {
  await db.close();
}
