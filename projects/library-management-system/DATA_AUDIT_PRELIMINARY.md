# Preliminary Source Data Audit — Library Management System

**Date:** 24 December 2026  
**Status:** PRELIMINARY — structural profile completed; QR archive reconciliation remains open.  
**Sources:** Original catalogue workbook, completed workbook with embedded QR pictures, QR ZIP and QR manifest located in ChatGPT Library.

## 1. Source workbook structure

- Worksheet: Sheet1.
- Worksheet rows: 19,046 total, including one header row.
- Catalogue data rows: **19,045** (worksheet rows 2–19,046).
- Columns: A–Z (26 columns).
- A–Y contain catalogue fields. Z is headed QR.
- In the original workbook, the QR cells in column Z are blank. In the completed workbook, QR images are spreadsheet drawing objects anchored in column Z.

## 2. Key fields and initial completeness profile

| Field | Initial finding |
|---|---|
| Serial No. (A) | 19,045 populated values; all unique |
| Accession Number (B) | 19,045 populated values; all unique |
| Accession Date (C) | 10,406 populated; 8,639 blank |
| Language (D) | 18,958 populated; 87 blank |
| ISBN (E) | 15,794 populated |
| Title (F) | 19,040 populated; 5 blank |
| First Author (H) | 18,889 populated; 156 blank |
| Publisher (M) | 18,982 populated; 63 blank |
| Place (N) | 18,366 populated; 679 blank |
| Year (O) | 18,755 populated; 290 blank |
| Class No. (S) | 18,254 populated; 791 blank |
| Cost (T) | 16,713 populated; 2,332 blank |
| Book No. (U) | 18,248 populated; 797 blank |
| Pagination (V) | 18,796 populated; 249 blank |

The following columns were entirely blank in the inspected original workbook: Subtitle (G), Editors (K), Multi-Vol. (Q), Keywords (W), Subject (X), and Country of Publication (Y). Corporate Author (L) and Third Author (J) were sparsely populated.

The catalogue contains both English and Hindi text. Preserve Unicode exactly; do not transliterate Hindi values during import.

## 3. Data-model implications

- Serial No. and Accession Number are both populated and unique in the original workbook. Accession Number is a strong candidate for the external physical-copy identifier, but its long-term stability and business meaning should still be confirmed before it becomes the database's permanent key.
- There are **548 repeated ISBN + Title combinations** across multiple rows. Some repeated rows may represent additional physical copies or separate volumes. Do not collapse repeated rows into a single catalogue entry.
- The new database should distinguish a bibliographic title/work from each physical copy/item. Each physical copy should retain its own accession number and QR lookup.
- Missing ISBN, dates, title, publisher and classification data must be handled through agreed validation rules; a missing optional field should not cause an entire import to fail.

## 4. QR findings — important reconciliation issue

### Completed full workbook with embedded QR pictures
- The completed workbook contains **19,045 embedded PNG images**.
- Its drawing layer has 19,045 picture anchors in column Z, positioned on worksheet rows 2 through 19,046.
- Four sampled embedded images (first, second, a middle record and the final record) were decoded.
- Each sampled QR payload matched the corresponding worksheet row's A–Y values exactly, including commas/quoting and blank fields.
- This is **sample verification only**; all 19,045 embedded pictures have not yet been decoded and compared.

### Separate QR ZIP archive and CSV manifest
A discrepancy was found:
- The ZIP contains 19,045 PNG files named row_00002.png through row_19046.png.
- row_00002.png decodes to the column-header row, not a catalogue item.
- row_00003.png decodes to catalogue serial 1.
- row_19046.png decodes to catalogue serial 19,044.
- The manifest likewise has 19,045 entries: its first entry contains header values, followed by catalogue serials 1 through 19,044.
- The original workbook has catalogue serials 1 through 19,045. Therefore the ZIP and manifest appear to include a header QR and omit the final catalogue record's QR.

### Handling rule
**Do not use the separate QR ZIP or its manifest as the authoritative item-to-QR mapping yet.** Keep them unchanged as source evidence. Do not print or regenerate labels until the intended source and alignment are confirmed.

The completed workbook's embedded QR pictures appear correctly aligned in the four sampled positions, but a complete verification is still required. Confirm which labels, if any, have already been printed and attached to physical books.

## 5. Current conclusions

1. The original workbook can be used as the starting catalogue source after a validated import mapping is created.
2. Accession Number is a strong candidate for the external copy identifier; do not rely on spreadsheet row number.
3. Repeated titles/ISBNs mean title and physical-copy entities must be kept separate.
4. Preserve Hindi and English text.
5. Treat the embedded QR pictures and the external ZIP/manifest as separate assets until reconciliation is complete.
6. No production import, data correction or label regeneration has been performed.

## 6. Remaining Stage 1 actions

- Reconcile the four split workbooks with the original and full completed workbook.
- Complete QR validation or clearly scope feasible tests; compare decoded payloads with the actual source rows.
- Identify which QR asset set was printed or is expected to be used.
- Build the final data dictionary with data types, required/optional rules and normalization decisions.
- Produce the import exception report (blank required fields, repeated title groups, malformed ISBNs, invalid dates and other anomalies).


## 7. User confirmation about physical QR labels
On 24 December 2026, the user confirmed that **no QR codes have been printed or attached to physical books**.

This changes the implementation constraint:
- No existing printed labels need to be supported.
- The completed workbook's embedded QR pictures and the old QR ZIP/manifest are not deployed labels.
- The ZIP/manifest mismatch is retained as a historical data-preparation issue, not as a live library-operation risk.
- The new application can define its own permanent physical-copy identifier and generate a fresh QR set after the database schema is approved.
- Do not decide the final QR payload yet. Test whether staff will scan via USB keyboard-emulating readers, mobile camera, or both. Then choose a compact stable token or URL design that works with the selected devices.
- Final QR image generation and label printing are postponed until the app's copy identifiers and sample scans are validated.


## 8. Confirmed dual-scanner requirement
The user confirmed on 24 December 2026 that staff will scan using **both mobile camera and USB scanner**. No QR labels are printed or attached yet. The new app can issue its own QR tokens.

Proposed token format: `LMS1-<UUIDv4>` (not final/approved). Mobile browser camera scanning and USB HID keyboard-emulation input will be separate input paths that call the same token resolver. The exact scanner model, HID mode and suffix configuration remain open. See QR_SCANNER_DESIGN.md.
