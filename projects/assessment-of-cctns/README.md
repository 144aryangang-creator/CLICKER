# Assessment of CCTNS

**Status: ACTIVE — document review completed; police-station visits not yet conducted.**  
**Created:** 29 December 2026  
**Working branch:** \`project/assessment-of-cctns\`

## Purpose

Assess the current CCTNS configuration and actual use relevant to the BPR&D–MOB State verification formats supplied as Annexure I (Personal Particulars) and Annexure II (Motive and Modus Operandi).

The planned fieldwork is to visit 2–3 police stations, understand what is present and operational in the live CCTNS workflow, and collect reliable evidence for completing the verification formats. No police-station visit or field finding has yet been recorded.

## Current stage

1. Both supplied annexures have been reviewed.
2. The forms' coding system, scope and state-level information requests have been summarised in [Form Guide](FORM_GUIDE.md).
3. The earlier CLICKER project MP Nagar Police Station — MOB Field Validation was inspected for overlap and lessons.
4. Field visits have not yet taken place. No new CCTNS configuration or usage claims are confirmed.

## Scope

### Included
- Verify current field labels, sub-fields, field IDs where available, data types and mandatory/optional/conditional behaviour.
- Verify dropdown/master lists and exact current labels/codes.
- Distinguish configured fields from fields that are operational in practice.
- Understand where data is entered, who enters it by role, at which investigation stage, and whether/how it is corrected.
- Check links among IIF-I, IIF-II, IIF-III, IIF-IV and IIF-V.
- Identify differences between prescribed forms, live screens and actual police-station practice.
- Capture version/build and relevant district-level differences.
- Obtain blank/synthetic screenshots, current data dictionaries and master-list exports where authorised and available.

### Excluded unless separately authorised
- Collecting individual accused, victim or case records.
- Copying personal, biometric, medical, criminal-history or other sensitive data from live records.
- Changing CCTNS data or configurations.
- Creating new State master categories or recommending that categories be added as if already approved.
- Treating the earlier MP Nagar MOB questionnaire answers as evidence for this separate assessment.

## Fieldwork approach

The user has stated that 2–3 police stations are to be visited. Use the Excel observation workbook to record each station separately and to map evidence to every annexure section. The user has instructed that SCRB is not to be involved at this stage. Where a station cannot answer a State-wide or technical question, mark it for later State-level confirmation without contacting SCRB now.

**Submission-format point to confirm:** Annexure I expressly describes itself as a State verification format with one completed copy per State, and lists Madhya Pradesh, Chhattisgarh, Bihar, Odisha and Jharkhand as the States covered. The documents do not identify which State(s) the user is assigned to assess. The forms also request State nodal and technical/SCRB verification. Do not assume that 2–3 separate copies are required for 2–3 stations. Confirm whether the final deliverable is one consolidated Madhya Pradesh State response supported by station visits, or a separate station-wise response, from the tasking authority.

## Key source documents

- Annexure I — Personal particulars under CCTNS (user-provided DOCX; 4 pages).
- Annexure II — Motive and modus operandi under CCTNS (user-provided DOCX; 5 pages).
- [Form Guide](FORM_GUIDE.md) — working explanation and visit-preparation notes.
- [Observation Sheet Specification](OBSERVATION_SHEET_SPEC.md) — workbook tabs and coverage mapping for both annexures.
- [Master Context](MASTER_CONTEXT.md) — canonical project state and confirmed decisions.

**Field workbook:** `CCTNS_Police_Station_Observation_Sheet.xlsx` was generated and delivered in the project conversation. It contains a three-station visit register, separate Annexure I field matrices for each station, both annexures' Section E questions, IIF-II tab/MO checks, individual IIF-II sub-field capture, motive mapping, full current motive-master capture and an evidence log. The binary workbook is available as the conversation attachment; it has not been committed to this Git branch.

The original DOCX uploads were inspected in the project conversation. Their archival copy in the repository has not yet been established; do not describe the original files as committed to this branch unless a later upload is verified.

## Related earlier CLICKER work

[MP Nagar Police Station — MOB Field Validation](../mp-nagar-police-station/README.md) is a completed, separate 67-question operational MOB field-validation project. It contains earlier station-level responses and a source reconciliation. That project is useful as historical context and for evidence-handling lessons only. Its station observations must not be copied into this CCTNS assessment without fresh verification.

## Next actions

1. Confirm the State and exact submission requirement with the tasking authority.
2. Confirm the selected stations, officers/roles to be interviewed, and permission to view blank/synthetic CCTNS screens.
3. Use `CCTNS_Police_Station_Observation_Sheet.xlsx` to capture each visit; do not pre-fill status codes without evidence.
4. Visit the stations and record observed facts separately from officer explanations and items not demonstrated.
5. Do not contact SCRB at this stage. Mark State-wide or technical questions that cannot be answered locally for later follow-up.
6. Complete the two annexures using M/O/C/N/NA and field-type codes exactly as instructed.
7. Confirm the final submission format and required State-level sign-off with the tasking authority when appropriate.
