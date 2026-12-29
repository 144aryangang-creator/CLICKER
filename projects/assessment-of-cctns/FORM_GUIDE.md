# CCTNS Annexures — Short Explanation and Field Visit Guide

**Prepared:** 29 December 2026  
**Sources:** User-provided Annexure I (4 pages) and Annexure II (5 pages).

## 1. The two annexures in plain language

### Annexure I — Personal Particulars under CCTNS

This is the wider form. It checks whether CCTNS captures accused/suspect identity and personal particulars across five Integrated Investigation Forms:

| Form | Meaning | Focus in this assessment |
|---|---|---|
| IIF-I | First Information Report (FIR) | Accused/suspect particulars and physical-feature attachment |
| IIF-II | Crime Details | Accused/Suspect Details tab |
| IIF-III | Arrest/Court Surrender | Personal particulars, identification, socio-economic profile and recorded history |
| IIF-IV | Property Search and Seizure | Person from whom property is seized/recovered; do not assume accused status |
| IIF-V | Final Form/Report | Charge-sheeted and non-charge-sheeted persons and case linkage |

Sections C and D list 40 grouped field topics. They include names/aliases, accused status, parent/spouse details, sex/gender, age/DOB, nationality, religion/caste/tribe/category, addresses, contact and identity documents, occupation, education, living status, income group, physical identifiers, photograph/fingerprint/biometric metadata, case identifiers, previous case/conviction links, arrest/custody dates, charges, final-report status, injury/medical-exam flag and property-seizure person details.

Section E asks for State-level clarification and supporting system documentation: full current field list for IIF-II Accused/Suspect Details, current socio-economic masters, IIF-IV seized-from person linkage, State-specific/retired fields, unknown/not-disclosed handling, case-person status distinctions, field-wise availability/completeness, access and safeguards for authorised MOB work, and blank/synthetic screens, data dictionary and master lists.

### Annexure II — Motive and Modus Operandi

This is the detailed IIF-II Crime Details form. It covers:
- Six tabs/groups: Place of Occurrence; Modus Operandi Details; Accused/Suspect Details; Victim Details; Inquest Details; Property of Interest Details.
- Ten MO fields: motive; conveyance type, colour and registration number; major/minor crime head; method of crime; character assumed; language/dialect; special feature.
- Additional printed-form checks: person showing place of occurrence; place/property category; property, visit details, scene/evidence description and sketch/map.
- Motive master list: compare the partial visible 2020 NCRB examples with the actual live State master and obtain the full current list.
- Suggested additional motive categories: check whether equivalents exist, but do not create new categories for this exercise.
- Eleven State-level questions on the live master, multiple motives per case/person, mandatory/optional/conditional behaviour and entry stage, revisions/audit trail, dropdown lists, information source, IIF linkage, readily available completeness statistics, actual practice/version differences, search/export rights and technical evidence.

## 2. The status codes — do not confuse them with skipped questions

Every relevant field/form column is to be classified using:

| Code | What it means | What to enter |
|---|---|---|
| M | Mandatory | Field is required in that context |
| O | Optional | Field exists but is not required |
| C | Conditionally mandatory | Required only when stated conditions apply |
| N | Not available / absent | Confirmed absent from the configuration |
| NA | Not applicable | Does not apply to that form/context |

Also append the field type:

| Code | Type |
|---|---|
| S | Structured |
| F | Free text |
| D | Dropdown |
| A | Auto-populated |
| L | Linked from another form |

Example: C/D = conditionally mandatory dropdown.

Record operational status separately:
- OP = operational/live.
- NO = configured but not operational; explain in remarks.

**Critical rule:** blank = pending verification, not “No”. Do not mark N just because an officer cannot find or demonstrate a field during a short visit. Ask for a technical check or record it as pending/unverified.

If fields grouped in one row have different status or types, split the row or attach a detailed export.

## 3. What is essential to complete

### Essential form-level work
- State, current CCTNS version/build and date of verification.
- Nodal officer and technical-verifier designations are part of the form header; defer these until the tasking authority says how they should be completed. Do not approach SCRB now.
- All relevant fields mapped to the correct IIF form/tab.
- Actual current field label; field ID where available; mandatory/optional/conditional status; field type; operational status.
- Exact conditional rule and the stage/form at which a field becomes compulsory.
- Current dropdown/master options and exact codes/labels where applicable.
- Any extra State-specific fields and fields no longer in use.
- Evidence for system claims: current data dictionary, blank/synthetic screen images, and current master exports where authorised.
- Differences between prescribed form, current production screen and actual practice.

### Essential Annexure I checks
- Review all 40 grouped personal-particulars topics across IIF-I to IIF-V, recording the correct status for each applicable form.
- Clarify how suspect/accused/arrested/charge-sheeted/non-charge-sheeted/convicted statuses are distinguished and linked.
- Clarify unknown/not disclosed/not applicable handling and correction/update process.
- Obtain current socio-economic master values for IIF-III.
- Clarify the IIF-IV person-from-whom-property-was-seized details and relationship/role linkage without assuming the person is accused.

### Essential Annexure II checks
- Verify all six IIF-II tabs and their current sub-field lists, field IDs and configuration.
- Verify all ten MO fields and the additional printed-form groups.
- Obtain the full live motive master and other MO dropdown/master lists.
- Establish whether more than one motive can be recorded per case and/or per accused.
- Establish where motive/MO data originates (FIR narrative, IO entry, investigation finding or linked form) and whether the value can be revised/audited.
- Establish linkages between IIF-II and IIF-III/IIF-IV/IIF-V.

## 4. What may be unavailable, deferred or marked NA

These are not reasons to leave the entire form uncompleted:

- Aggregate completeness statistics in Annexure II Section E, Question 8: request if readily available. If not, record that they were not readily available; do not invent figures.
- Any field genuinely irrelevant to a particular form: mark NA and state why, rather than leaving blank.
- Any feature not present: mark N only after confirming it is absent.
- Any matter not established on the visit: keep pending/unverified and identify who can confirm it.
- The suggested motive categories in Annexure II Section D are only verification prompts. Do not add categories to the State master for this exercise.
- No individual case or accused records are required. Annexure I Section E expressly asks for blank forms/screens and current lists with no individual records.
- Do not recollect or copy personal data, biometrics, photographs, medical information or criminal histories from actual cases. The forms ask about the field/configuration and metadata, not the underlying individual records.

## 5. What to verify at each police-station visit

Use the visit to establish the station-level reality, not to guess the entire State configuration.

1. Which CCTNS version/build is in use at that station? Is the district/build identical elsewhere?
2. Which IIF forms and tabs can the designated officer demonstrate?
3. What are the exact current field names and visible dropdown options?
4. Which fields are mandatory, optional or conditional? What triggers a conditional requirement?
5. Are fields structured, free text, dropdown, auto-filled or linked?
6. Are the fields actually used in the live workflow? If configured but not used, why?
7. At what stage is the information entered, and which role/designation enters or updates it?
8. Can a field be corrected later? Is the old value/audit trail retained?
9. Can multiple motives, accused persons, vehicles or other entries be captured? What is the actual limit?
10. Which details copy or link between IIF-I, IIF-II, IIF-III, IIF-IV and IIF-V?
11. Are there local workarounds, fields that are skipped in practice, technical issues or district-specific differences?
12. Can the officer show an approved blank/synthetic screen, printout or data dictionary instead of a live case record?

For every response, mark whether it was directly demonstrated, verbally explained, supported by a document/export, or not verified.

## 6. State-level details to flag for later — no SCRB contact now

Do not expect an individual police station to supply the complete State master or system-wide technical configuration. At this stage, ask only what station staff can show or explain. If an item is not available locally, mark “Later State confirmation needed” in the observation workbook and move on. Do not contact SCRB now.

Items likely to need later confirmation include:
- Full State motive/MO and other dropdown master exports with codes, hierarchy and active/inactive status.
- Complete field lists and field IDs across the relevant IIF forms.
- State-wide CCTNS build/version and State/district differences.
- System-wide conditional validation rules, IIF linkage identifiers and revision/audit behaviour.
- Aggregate completeness data, if maintained and readily available.
- Authorised search/export access, MOB availability, access controls and safeguards.
- Current data dictionary and the appropriate technical-verification route.

## 7. Important submission-format issue

Annexure I explicitly says it is a State verification format with one completed copy per State. Its first page lists Madhya Pradesh, Chhattisgarh, Bihar, Odisha and Jharkhand as the States covered. This does not tell us which State(s) you have been assigned to assess. Both forms include State and State verification officer fields. Your plan is to visit 2–3 police stations.

The sensible working method is to take separate station-wise observation notes and then consolidate them into the required State-level response. The final verification route can be clarified later with the tasking authority; no SCRB contact is planned at this stage. Confirm whether the tasking authority wants:
- one consolidated State copy supported by 2–3 station visits; or
- separate station-wise forms as well.

Do not assume one final form per station from the supplied annexures.

## 8. Privacy and handling

Use blank forms, test/synthetic screens, field dictionaries and master lists. Do not photograph or export live personal/case records. Do not collect CCTNS credentials, passwords, personal identifiers or individual accused/victim details. Obtain permission before capturing screenshots or exports.

## 9. Previous related CLICKER project

The repository has a completed project, MP Nagar Police Station — MOB Field Validation. It covered 67 Level-II MOB questions and records station-level reports about operational practices. It is not the same as this current State CCTNS form/configuration assessment. Use it only as historical context; independently re-verify all facts for this project.
