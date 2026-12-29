# Observation Sheet Specification — Assessment of CCTNS

**Created:** 29 December 2026  
**Deliverable:** \`CCTNS_Police_Station_Observation_Sheet.xlsx\`  
**Fieldwork status:** Not started. No police-station visits have yet been conducted.  
**SCRB:** Not to be contacted at this stage, as instructed by the user.

## Design objective

A simple Excel workbook for recording the same CCTNS observations separately at up to three police stations. When completed, the captured information is organised to answer the fields and questions in Annexure I and Annexure II. The workbook does not presume answers or pre-fill a CCTNS status code.

## Workbook tabs and what they capture

| Workbook tab | Purpose | Annexure coverage |
|---|---|---|
| START HERE | Step-by-step use, code definitions, privacy and no-SCRB instruction, progress tracker | Workbook navigation |
| VISIT REGISTER | Station name, district/state, date, version/build, officer designations, screens shown, permission and local differences | Form header details and visit traceability |
| AI FIELDS - S1 | 40 Annexure I field groups across IIF-I to IIF-V, plus extra-field slots | Annexure I Sections A, C and D |
| AI FIELDS - S2 | Same matrix for Station 2 | Annexure I Sections A, C and D |
| AI FIELDS - S3 | Same matrix for Station 3 | Annexure I Sections A, C and D |
| AI QUESTIONS | Nine Section E questions, repeated for each station | Annexure I Section E |
| AII TABS-MO | Six IIF-II tabs, additional tab slot, ten Modus Operandi fields, and three other printed-form field groups | Annexure II Sections A and B |
| AII SUBFIELDS | Individual IIF-II sub-field capture: exact label, field ID, status, type, operational status, condition, cardinality, entry stage/role and linkage | Annexure II Section A; detailed field verification |
| AII MOTIVE CHECK | 19 partial legacy motive examples and 20 suggested categories, repeated per station | Annexure II Sections C and D |
| AII FULL MASTER | Space to record the complete current motive master exactly as visible; add rows if more than 30 entries per station | Annexure II Section C and Section E Q1 |
| AII QUESTIONS | Eleven Section E questions, repeated for each station | Annexure II Section E |
| EVIDENCE LOG | Evidence IDs, source/type, screen/tab, date, permission/handling note and use reference | Both annexures and audit trail |

## Coverage design

- Annexure I: 40 grouped topics are each repeated for IIF-I, IIF-II, IIF-III, IIF-IV and IIF-V. Ten extra-field slots per station are included for additional/State-specific items. Each station has 210 capture rows.
- Annexure I Section E: all nine questions are present once per station (27 records).
- Annexure II: all six documented IIF-II tabs and one additional-tab row are present per station.
- Annexure II Section B: all ten MO fields are present, retaining the 2020 documented input type as a reference only; current configuration must be checked.
- Annexure II other printed-form checks: Item 3, Item 4 and Items 7–11 are included.
- Annexure II sub-fields: 40 individual sub-field rows per station are provided; insert more if the live tab has more.
- Annexure II Sections C and D: all 19 visible legacy examples and all 20 suggested verification categories are present for each station.
- Annexure II full motive master: 30 entry slots per station, with additional rows to be added where needed.
- Annexure II Section E: all eleven questions are present once per station (33 records).

## How to record status without guessing

Form status code and verification progress are separate:
- Form status code: M, O, C, N, NA only.
- Field type: S, F, D, A, L.
- Operational state: OP or NO; “Not demonstrated” is a visit note, not a replacement for OP/NO.
- Verification status: Pending, Verified, Partial, Not demonstrated, Not available at station, Later State confirmation needed, Not applicable.

Do not mark N merely because a station officer cannot locate a field. Do not mark NA until the field is confirmed not applicable to that form/context. If grouped sub-fields differ, split the row or add separate rows.

## No-SCRB phase

The workbook is designed for the current station-visit stage. It does not ask the user to contact SCRB. If the station cannot answer a State-wide, technical or aggregate question, mark it **Later State confirmation needed** and continue. The workbook preserves the question and records what is known locally.

Examples likely to need later confirmation if unavailable at station:
- Complete State motive/master exports and State-specific codes.
- Full data dictionary or field IDs.
- State-wide or district-wide build/configuration differences.
- Aggregate completeness figures and their denominator/period.
- System-wide access rights, audit controls and retention/rectification policy.

These are not assumed to be absent; they are unresolved until supported by evidence.

## Privacy safeguards

The workbook captures configuration and process metadata only. It does not require individual accused, victim, complainant, witness or case records. Use blank forms, synthetic/test screens only if formally authorised, dictionaries, master lists and aggregate statistics. Never record credentials or photograph screens containing identifiable case/personal data.

## Evidence convention

Use IDs such as \`EV-001\` in each capture sheet and describe each source in EVIDENCE LOG. Distinguish:
- directly demonstrated live screen;
- blank form/printout;
- authorised synthetic/test screen;
- data dictionary;
- master/dropdown export;
- verbal explanation;
- other source.

A verbal explanation should not be labelled as screen-verified.

## Important scope note

Annexure I states one State verification copy per State and lists Madhya Pradesh, Chhattisgarh, Bihar, Odisha and Jharkhand. The user's 2–3 police-station visits are treated as station-wise supporting observations. The assigned State(s) and final submission format remain to be confirmed by the tasking authority. Do not assume one final State annexure per police station.
