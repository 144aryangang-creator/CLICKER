# Handoff — Completely Offline Requirement

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** CONFIRMED

## User instruction
The user explicitly requires the Library Management System to be **completely offline**.

This supersedes the earlier Cloudflare Pages / Workers / D1 free-tier proposal. That cloud proposal must not be used for the operational system.

## Confirmed runtime requirements
- App works with internet/WAN disconnected.
- Database is local to the library's host computer.
- No cloud database, cloud hosting or online sign-in.
- No runtime external APIs, CDNs, externally loaded fonts, telemetry or analytics.
- All code, styles, decoder libraries and data are locally available.
- QR scan, catalogue search, members, issue/return, reports and backups work offline.
- Free/open-source tools only; no recurring service or hosting charge.
- Local/removable backups; tested restoration.

Development/setup may require downloading software before the offline bundle is prepared. Clarify whether the user's build machine also needs to remain disconnected during installation/setup.

## Proposed local design
- Local host PC runs a backend and local SQLite database.
- React interface assets are served by the local backend.
- Local Wi-Fi/LAN optionally connects staff computers and phones to the host; the router does not need internet service.
- USB QR scanner reads in HID keyboard mode.
- Mobile browser camera scanning requires HTTPS or localhost and user permission. A local HTTPS certificate trusted by the phones, or a native offline scanning app, may be needed:
  https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia
- Proposed token `LMS1-<UUIDv4>` is still not approved; keep the token design independent of URLs and store it in the local database.

## Next decision required
Does the user need:
1. one dedicated computer only; or
2. multiple computers and phones sharing the same application over local Wi-Fi/LAN without internet?

This determines the server location, LAN access and mobile camera setup. No cloud infrastructure should be activated.
