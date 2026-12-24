# Handoff — Host-First Offline Device Rollout

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** CONFIRMED

## User's choice
The user selected option 3: **one main computer first, with other devices added later**.

## Confirmed rollout plan
- First install and validate the application on one main library computer.
- That host stores the local database and runs the local backend/API.
- Keep the app architecture client/server and LAN-ready from the start.
- Later, add authorised staff computers and phones over the library's local Wi-Fi/LAN.
- The local network must operate without internet/WAN access.
- The database stays on the host computer's local disk; clients connect through the backend/API and never open the database file directly.
- Do not use localhost-only assumptions that would require rebuilding the app when LAN clients are added.

## Still to establish
- Host computer operating system and hardware specifications.
- Number/type of additional devices to be added later.
- Phone OS/browser and actual USB QR scanner model.
- Existing local router/access point availability.

## Next interaction
Ask for the host computer's operating system first. Then guide the user to check RAM, processor and free disk space using simple OS-specific instructions. Do not assume the library host is Windows merely because the user's current browser session reports Windows.
