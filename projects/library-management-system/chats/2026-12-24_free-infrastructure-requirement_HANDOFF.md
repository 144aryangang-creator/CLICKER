# Handoff — Free Infrastructure Requirement (Superseded by Offline Requirement)

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Record status:** The zero-cost requirement remains active. The cloud/free-tier proposal below is superseded.

## User requirement
The user requires the infrastructure and the new LMS to be free to create and use. The user subsequently clarified that the system must be completely offline.

## Current controlling architecture
Use a local host computer, local database and (if required) a local Wi-Fi/LAN. The deployed application must work with the internet disconnected. Do not deploy the operational system to Cloudflare, Supabase or another cloud platform.

## Superseded proposal
The earlier candidate stack listed React, Cloudflare Pages, Cloudflare Workers and Cloudflare D1. It is retained here only as historical planning. Do not use it for the operational LMS because cloud hosting/database access conflicts with the confirmed completely offline requirement.

## Current cost rules
- Use free/open-source tools and local services.
- No paid hosting, software subscriptions, paid domain, API, SMS/email service or cloud database.
- No paid infrastructure or billing activation.
- Keep app assets and database locally available.
- Use local/removable backups and test restore.

## Current next action
Confirm whether the library will use one dedicated computer or multiple computers/phones on a local Wi-Fi/LAN with no internet. See OFFLINE_ARCHITECTURE.md and BUILD_PLAN.md.
