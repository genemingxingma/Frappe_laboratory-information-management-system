# iMyTest LAN Smoke Test Report

Date: `2026-03-15`  
Target: `imytestlan` / `192.168.20.15`  
Database: `odoo-26-1-16`  
Module: `laboratory_management`

## Scope

This smoke run focused on:

- catalog and master data availability
- request to report lifecycle
- pathology baseline availability
- quality baseline availability
- change control, governance evidence, risk, CAPA linkage
- referral laboratory workflow
- instrument calibration guard
- medical waste workflow
- portal login and main laboratory portal pages

## Data Seeded Before Smoke

The following setup scripts were executed on `imytestlan`:

- `D:\Codex\laboratory_management\scripts\setup_full_demo_local.py`
- `D:\Codex\laboratory_management\scripts\setup_quality_baseline_local.py`
- `D:\Codex\laboratory_management\scripts\setup_governance_baseline_local.py`

Key demo outputs now present in the test database:

- services, panels, report templates, interpretation profiles, dynamic forms
- portal demo users and smoke users
- STD / HPV / pathology demo requests and samples
- 96-well plate and worksheet demo
- QC materials, QC runs, trend snapshots, EQA rounds, compliance reports
- method validation records
- referral lab and completed referral workflow
- maintenance-linked laboratory instruments
- completed and overdue calibration scenarios
- change control, risk register, medical waste, governance evidence

## Users Used

- Internal smoke user: `lab-smoke-admin@imytest.local / Smoke@12345`
- Portal smoke user: `portal-smoke@imytest.local / Portal@12345`
- Existing portal users remain available:
  - `portal-01@imytest.local / Portal@12345`
  - `portal-inst-01@imytest.local / Portal@12345`

## Backend Smoke Result

Result: `PASS`

Executed script:

- `D:\Codex\laboratory_management\scripts\smoke_test_full_suite_local.py`

Observed result lines:

```text
OK|core.catalog.seeded|services=32
OK|quality.seeded|qc=3,eqa=2
OK|pathology.seeded|pathology=1
OK|governance.seeded|cc=1,risk=2
OK|referral.seeded|referral_labs=1
OK|calibration.seeded|calibrations=3
OK|request.to.report|TRQ2603-00029|ACC2603-00072|state=reported
OK|change.control.workflow|LCC2603-00007|evidence=7|risk=1|capa=1
OK|referral.flow|RF2603-00005|state=completed|sample=ACC2603-00073
OK|calibration.guard|blocked:Instrument ELISA Reader Overdue Demo calibration is overdue...
OK|risk.and.waste|RSK2603-00009|monitoring;WST2603-00005|disposed
```

## Portal Smoke Result

Result: `PASS`

Validated using form login and cookie session flow against:

- `/web/login`
- `/web`
- `/my`
- `/my/lab/dashboard`
- `/my/lab/samples`
- `/my/lab/requests`

Observed result:

```text
POST http://192.168.20.15:8069/odoo 200
/web 200
/my 200
/my/lab/dashboard 200
/my/lab/samples 200
/my/lab/requests 200
```

## Real Defects Found and Fixed During This Round

1. `mail.activity` creation missed `date_deadline`
- symptom: governance workflow crashed on activity creation
- fix: default `date_deadline` added in activity helpers

2. mixed-model recordset union in change control notifications
- symptom: `inconsistent models in: lab.service() | lab.profile()`
- fix: each target model is now notified separately

3. workflow routing searched `res.users.groups_id`
- symptom: Odoo 19 invalid field error during referral route activity generation
- fix: updated to `res.users.group_ids`

4. smoke setup revealed request-type catalog constraints
- symptom: disallowed service chosen for request type
- action: smoke scenarios were adjusted to use allowed institution catalog scope

5. smoke setup revealed referral conformity gate
- symptom: referral order could not complete without conformity review
- action: setup and smoke now explicitly complete conformity review before completion

6. smoke setup revealed reviewer separation and document access constraints
- symptom: technical and medical reviewer separation was enforced, and second reviewer needed document permissions
- action: smoke user authorizations and enterprise document permissions were included in the test setup

## Remaining Risks

These were not fully exercised in this round:

- external API end-to-end order push and result push
- HL7 raw interface acknowledgment flow
- batch import UI error detail download
- e-commerce checkout and contract billing end-to-end
- pathology image-heavy reporting workflow

These areas should be included in the next regression pack.

## Recommended Next Regression Pack

1. external API smoke
- create request via REST
- query request and sample status
- push result via REST
- push result via HL7 ORU

2. institution portal smoke
- CSV import
- ZIP report download
- H5 report view

3. governance regression
- change control with linked approvals/documents/sign references
- risk to CAPA escalation
- calibration failure to exception/risk escalation

4. pathology regression
- create case
- add specimen and slide
- structured report release

