-- Referencia aislada. Solo en base de prueba vacía. Aplicar una vez.
begin;
create schema core;
create schema raw;
create schema finance;
create schema automation;
create schema quality;
create schema reporting;

create table core.companies (
 company text primary key check (btrim(company)<>''),
 erp_org text not null unique, qb_realm text unique
);
create table core.currencies (
 currency text primary key check (currency ~ '^[A-Z]{3}$'),
 scale smallint not null check (scale between 0 and 4)
);
create table automation.publications (
 pub text primary key check(btrim(pub)<>''), company text not null references core.companies,
 currency text not null references core.currencies,
 period_start date not null, period_end date not null, cutoff timestamptz not null,
 revision integer not null check (revision>0), ruleset text not null check (ruleset='p1-v1'),
 fingerprint text not null check (btrim(fingerprint)<>''),
 check (period_start<=period_end),
 unique(company,currency,period_start,period_end,cutoff,revision),
 unique(company,currency,period_start,period_end,cutoff,ruleset,fingerprint)
);
-- Lotes de pendientes comparables. El total de la página MCP se valida antes.
create table automation.extraction_batches (
 pub text references automation.publications, src text check(src in ('ERP','DANIEL','ADOBE')),
 batch_ref text not null, expected integer not null check(expected>=0),
 expected_minor bigint, coverage_ok boolean not null,
 observed_at timestamptz not null, primary key(pub,src),
 check ((src='ADOBE' and expected_minor is null) or
 (src<>'ADOBE' and expected_minor is not null and expected_minor>=0))
);
create table raw.records (
 pub text, src text, origin_id text check(btrim(origin_id)<>''), evidence_ref text not null check(btrim(evidence_ref)<>''),
 primary key(pub,src,origin_id), foreign key(pub,src) references automation.extraction_batches
);
-- Identidad económica estable dentro de la compañía.
create table finance.transactions (
 company text references core.companies, tx text check(btrim(tx)<>''), primary key(company,tx)
);
alter table automation.publications add unique(pub,company);
create table finance.transaction_sources (
 pub text, src text check(src in ('ERP','DANIEL')), origin_id text not null,
 company text not null, tx text, holder text, card_ref text, day_tx date not null,
 minor bigint not null check(minor>0), direction text not null check(direction in ('cargo','abono','desconocido')),
 primary key(pub,src,tx), unique(pub,src,origin_id),
 foreign key(pub,src,origin_id) references raw.records,
 foreign key(company,tx) references finance.transactions,
 foreign key(pub,company) references automation.publications(pub,company)
);
create index sources_tx on finance.transaction_sources(company,tx);
-- Referencia a una pareja ya validada en el servicio, sin replicar sus PDF.
create table finance.reconciliations (
 pub text, src text default 'ERP' check(src='ERP'), tx text,
 doc_src text not null default 'ADOBE' check(doc_src='ADOBE'), invoice_ref text not null,
 relation_ref text not null check(btrim(relation_ref)<>''), primary key(pub,src,tx), unique(pub,invoice_ref),
 foreign key(pub,src,tx) references finance.transaction_sources,
 foreign key(pub,doc_src,invoice_ref) references raw.records
);
create table finance.decisions (
 pub text, src text, tx text, reason text not null check(btrim(reason)<>''),
 decision_ref text not null, decided_by text not null, decided_at timestamptz not null,
 primary key(pub,src,tx), foreign key(pub,src,tx) references finance.transaction_sources
);
create table quality.rules (
 code text primary key, criterion text not null
);
insert into quality.rules values
 ('Q01','Tres lotes completos y filas esperadas'),
 ('Q02','Toda partida financiera tiene una sola identidad y cuadra con su control de importe'),
 ('Q03','Titular, tarjeta, sentido y periodo aptos'),
 ('Q04','Cero exclusivos o parejas discordantes'),
 ('Q05','Cero facturas pendientes de vínculo en la selección Adobe'),
 ('Q06','Cada cargo ERP tiene aprobación documentada y el universo no está vacío');
create table quality.results (
 pub text references automation.publications, run_id text, code text references quality.rules,
 defects bigint not null check(defects>=0), checked_at timestamptz not null default clock_timestamp(),
 primary key(pub,run_id,code)
);
create table automation.seals (
 pub text primary key references automation.publications, run_id text not null,
 sealed_at timestamptz not null default clock_timestamp(), approved_by text not null default session_user
);
create table automation.audit_log (
 event_id bigint generated always as identity primary key, pub text not null,
 event_at timestamptz not null default clock_timestamp(), db_actor text not null default session_user,
 entity text not null, reference jsonb not null
);
create index events_pub on automation.audit_log(pub,event_id);
commit;
