# Cloudflare deployment and www.eintragbar.de

Status: deployment architecture documented; production adapter and migration not yet implemented. No Cloudflare resource or DNS record was created or changed by this publication.

## Existing application boundary

The current worksheet is a Python HTTP service reading local SQLite databases. Cloudflare supports Python Workers, but a Worker uses a request fetch entry point and platform bindings; it is not an unchanged deployment of Python's local ThreadingHTTPServer.

Do not configure Cloudflare Pages to publish the repository root or private release datasets. The current repository is a working local reference and a source/data handover, not yet a production Pages application.

## Target architecture

| Component | Planned role |
|---|---|
| Pages or Workers static assets | Frontend, fonts and other non-sensitive assets |
| Workers API | Vehicle search, selection, worksheet retrieval and source-location authorization |
| D1 | Read-only application-facing SQL projection with exact source identifiers and scope states |
| Private R2 | Page images and protected document/evidence assets |
| Local/offline extraction | Source capture, OCR, literal/semantic review and validated dataset export |

D1 provides SQLite SQL semantics but needs an explicit export/schema/query adaptation. Do not upload a combined PDF-bearing SQLite database as a public browser asset. Separate relational values from binary evidence.

R2 should remain private. The application may authorize a page-location image/highlight response. It must not expose original PDFs, a full original-document download route, entire internal databases or a public evidence bucket.

## Domain plan

The user-provided production hostname is www.eintragbar.de. Preserve the existing site and DNS until a reviewed staging deployment passes the reference comparisons.

1. Prepare the Worker/API and D1/R2 export, retaining document/page/line or image coordinates.
2. Deploy to a dedicated staging hostname without changing the existing domain.
3. Validate field-K search, all four selectors, deep links, print/copy output, unresolved notices and Quelle highlighting.
4. Confirm the Cloudflare zone/account, hosting plan, access controls and source-document policy.
5. Configure the custom hostname only after staging acceptance and an explicit production cutover.
6. Retain the previous deployment and frozen data hashes for rollback.

Cloudflare credentials belong in account/project secrets, never committed files. A private GitHub data asset requires authenticated server/build access; a browser must not receive the GitHub token.

## Official platform references

- [Python Workers](https://developers.cloudflare.com/workers/languages/python/): fetch entry point, Python packages and platform bindings.
- [D1](https://developers.cloudflare.com/d1/): managed SQL with SQLite semantics.
- [R2](https://developers.cloudflare.com/r2/): object storage and private/public bucket distinction.
- [Pages limits](https://developers.cloudflare.com/pages/platform/limits/): a single static asset is limited to 25 MiB; database/evidence bundles belong outside the static build.

Limits and platform capabilities should be checked again when the deployment adapter is implemented.
