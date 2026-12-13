# Cloudflare staging acceptance

Published and verified on 13 December 2026.

- Staging URL: https://spring-moon-e9e0-staging.aymanfadel471.workers.dev
- Staging Worker: spring-moon-e9e0-staging
- Final version: 6a60df46-552d-4046-892d-8262c7c8ddd8
- Deployment: 28404ea9-6262-40b8-bf7f-2ba58713df5f (100% traffic)
- Data prefix: wheels-ed0ec1d56cfb3f97

## Verified

All 2,932 R2 objects were uploaded with expected hashes/sizes and independently read back through the authenticated remote binding, with zero failures. The source bucket has neither public r2.dev access nor a public custom domain.

All 2,088 cloud worksheet articles matched the frozen local HTML exactly. All 350 referenced source pages rendered successfully, including full page images and signed location markers. Field-K search, dependent selectors, deep links, legal pages, statistics, noindex behavior, rejection of tampered source signatures, and 404 responses for PDFs, databases and private paths passed.

Those full-corpus checks ran against version 2389eb88-e1a8-4853-8725-5fa7a1c7d4d7. The final version changes only one CSS asset: statistics and the site footer are hidden in print preview. The final browser check confirmed both are hidden and the return button remains available. No dataset or worksheet renderer changed between those versions. The actual browser print dialog and clipboard transfer were not invoked.

## Production preserved

Read-only comparison after deployment confirmed the existing spring-moon-e9e0 production deployment is still 4052f6f6-9da0-48fe-b49e-743283e91a8f with version 41091392-81c1-41d4-a278-1c2384906ce1, unchanged from the baseline. Its www.eintragbar.de mapping was not modified. No domain propagation is relied upon as proof of upload success.

The temporary loopback-only upload bridge was stopped. Existing local previews were left running. No original project files or databases were modified. Existing uncertain workshop values and source scope notices remain visible; this acceptance is not a claim of 100% semantic or legal completeness.

Detailed evidence is in STAGING_ACCEPTANCE.json and cloud-staging-validation.json. Production cutover and subsequent domain checks remain a separate later task.
