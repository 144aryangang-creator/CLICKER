# Handoff — Approved CAPT Dual-Sticker PDF Process

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** FORMAT APPROVED BY USER; FULL-BATCH OUTPUT PENDING

## User-approved reference and sample
The user supplied a reference image showing two separate book stickers per record and then explicitly approved the generated first-20-record sample PDF by saying, "ok this works create the same thing for all the QRs."

This is a new, separate approach from the earlier abandoned Excel sticker-sheet layout. The earlier abandonment remains historically correct for that first approach only; it does not cancel this later approved PDF layout.

## Approved output
Create two separate stickers for each source record, each measuring **1 × 1.5 inches**, laid out as a pair:

### Sticker A — spine barcode
- CAPT identity/logo and "LIBRARY, BHOPAL" heading, based on the supplied reference.
- "CLASS NO." with the exact source Class No. value.
- "BOOK NO." with the exact source Book No. value.
- "ACC. NO." with the exact source Accession Number.
- Code 128 barcode encoding the exact Accession Number string, with human-readable accession text beneath it.

### Sticker B — full-detail QR
- Navy "CAPT LIBRARY" heading.
- The original embedded QR image from the source workbook, not a regenerated QR.
- "ACC. [Accession Number]" text below the QR.
- "FULL DETAILS" footer.

The approved sample PDF places five record-pairs per A4 page, with the two 1 × 1.5 inch stickers side by side. The full output can be divided into several PDF parts for practical printing; packaging is an implementation detail and must preserve sequential record coverage.

## Authoritative source and mapping
Source workbook in the user's ChatGPT Library: E_Granthalaya_with_Row_QR.xlsx  
Worksheet: Sheet1  
Data rows: 2 through 19046 (19,045 records)  
Source fields used in the sample:
- Accession Number: column B
- Class No.: column S
- Book No.: column U
- Original QR picture: embedded image anchored in column Z

Use the workbook's actual values and image objects. Do not reconstruct values from QR payloads or the separate manifest when the workbook itself supplies the source row and embedded QR.

## Data integrity rules — non-negotiable
- Do not edit the original workbook.
- Do not change, normalize, reformat, trim, translate, or infer any catalogue field values.
- Keep accession strings exactly as stored, including leading zeroes (for example, 001).
- If Class No. or Book No. is blank in the source, leave the corresponding printed field blank. Do not insert "MISSING", substitute a nearby value, or infer a class number.
- Do not regenerate or alter QR payloads. Reuse the source embedded QR images.
- The Code 128 barcode is newly generated from the exact source Accession Number string; it is an additional machine-readable representation and does not replace/change any source field or QR payload.
- Never use the separate QR ZIP/manifest as a substitute for the embedded workbook QR images without a separate reconciliation.

## Sample QA already completed
The approved first-20 sample PDF was generated and checked:
- 20 records, 40 stickers, 4 A4 pages.
- Every source QR image used in the sample decoded successfully.
- Every rendered Code 128 accession barcode decoded successfully.
- All 20 rendered QR payloads matched the corresponding source QR payload set.
- All 20 rendered barcode values matched the 20 source Accession Number strings.
- Sample output: CAPT_Sticker_Sample_First_20_Records.pdf; first-page preview: CAPT_Sticker_Sample_First_Page_Preview.png.

The user approved the sample layout. No statement here means the physical labels have already been printed or attached.

## Full-batch target and current status
- Source records: 19,045.
- Expected spine/barcode stickers: 19,045.
- Expected full-detail QR stickers: 19,045.
- Expected total: 38,090 individual stickers.
- Full-batch PDFs have **not** been generated or delivered. Two attempts to create the complete output were blocked because the user-visible Python file-generation tool returned a rate-limit/system error. Do not claim completion or provide an unverified download link.
- Next task: generate the full set from the original workbook in manageable PDF parts, then verify sequential coverage, counts, source-to-label mapping, QR decodability and barcode decodability.

## Batch-generation and verification procedure
1. Reopen/materialize the exact original workbook from ChatGPT Library and inspect it before processing.
2. Confirm worksheet name, record count, image count, source columns, and image-to-row anchors.
3. Preserve the original workbook read-only. Work from an in-memory/read-only source and write only new output files.
4. Process records in source row order. For each row, pair its own accession/class/book values with the QR picture anchored to that same row.
5. Generate the spine barcode using the exact Accession Number text. Do not cast accession numbers to integers or strip leading zeroes.
6. Reuse the original QR bitmap and payload. Resizing for placement on a sticker is allowed; QR regeneration or payload mutation is not.
7. Paginate in manageable parts with explicit first/last source record ranges and no overlaps or gaps.
8. For each output part, verify expected record and sticker counts. Decode all Code 128 barcodes and all QR symbols where feasible; compare decoded values/payloads with the source records. Keep an exception report for any failures and stop release on a mismatch.
9. Re-open/render PDF pages and inspect label dimensions, clipping, spacing, quiet zones and actual-size output.
10. Confirm print settings are 100% / Actual Size; disable "Fit to page".
11. Deliver each part and a manifest/index showing source record range, record count, sticker count and verification status.

## Distinguish from the new LMS app QR design
This print job reuses the existing E-Granthalaya QR images and adds a barcode on the spine sticker. It does **not** approve the proposed future app-native LMS1-<UUIDv4> QR token and does not change the LMS database/QR design decision.

## Next AI session
Read this handoff and the current project README and MASTER_CONTEXT before creating labels. Never overwrite source assets. The full-batch status remains pending until every output part is generated and verified.
