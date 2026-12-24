# Handoff — Free Infrastructure and Step-by-Step Build Requirement

**Date:** 24 December 2026  
**Project:** Standalone Library Management System  
**Status:** CONFIRMED CONSTRAINT; STACK PROVISIONAL

## User requirement
The user stated that the infrastructure must be free to build and use and asked for step-by-step help to build the system.

## Confirmed constraint
Target zero recurring software and hosting cost by default. Do not introduce paid services or enable billing/pay-as-you-go without explicit user approval. Explain free quotas and limitations and preserve a migration/backup path.

The user will be guided in small stages, with clear instructions and a check after each stage. Do not assume programming or server-administration experience.

## Provisional technical direction
Candidate stack:
- React + TypeScript + Vite frontend.
- Cloudflare Pages Free for static hosting.
- Cloudflare Workers Free for backend/API.
- Cloudflare D1 for relational data (SQLite).
- GitHub for source control.
- Node.js, Git and Visual Studio Code locally.
- No object/file storage until a real requirement exists.

Quota references checked 24 December 2026:
- Cloudflare Workers: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare D1: https://developers.cloudflare.com/d1/platform/pricing/
- Cloudflare Pages: https://developers.cloudflare.com/pages/platform/limits/

Current published limits identified:
- Workers Free: 100,000 requests/day and 10 ms CPU per request.
- D1 Workers Free: 5 GB storage, 5 million rows read/day, 100,000 rows written/day.
- Pages: free static hosting/build allowances.

These are not lifetime guarantees; recheck before deployment. Do not assume a Free label means no risk of billable features. Verify account billing controls and product-specific requirements before activation.

Supabase is not the preferred first choice because its Free projects can pause after seven days of low activity and have 500 MB database allowance:
https://supabase.com/kb/faqs/platform/free-project-pausing

## Build sequence
1. Audit the source workbooks and QR assets.
2. Define requirements and user workflows.
3. Design the database and application.
4. Set up free local development tools and run the app locally.
5. Build the minimum useful library workflows.
6. Import validated catalogue data and verify QR compatibility.
7. Deploy online only after checking free quotas and billing controls.
8. Test security, backups, recovery and acceptance.

## Current stage
Stage 1 — source data audit. Source files are located in ChatGPT Library. Do not modify originals or push raw member/library data to GitHub.

## Open environment question
Before deployment, confirm whether staff need access only inside one library building or from multiple locations, and whether the application must continue working when the internet is unavailable. These answers can affect hosting and offline requirements.
