# Architecture

## Published Cloudflare runtime

The additional deployment/cloudflare Worker filters a frozen selector index and retrieves pre-rendered worksheets plus signed source-page evidence from private R2. It serves the www.eintragbar.de custom domain with local fonts, HTTPS enforcement and explicit source markers. SQLite masters remain offline; D1 is a future option, not an implemented dependency. Public PDFs, full databases and private-object paths are blocked.

The deployed runtime/public assets are preserved exactly. Repository integration adjusts only exporter source discovery and configuration-prefix refresh, and is verified through an isolated rebuild with a fresh local key.

## Local Python runtime

run.py -> sample_workshop.py -> catalog.py -> wheel_http.py

The isolated HTTP base serves only the wheel worksheet, its static assets and signed page-evidence routes. There are no pilot, project, extracted-category, cloud or full-PDF endpoints.

The catalogue connection opens wheel-catalog.sqlite read-only, attaches the reviewed database read-only and creates temporary views for recovered application rows. The original source catalogue is not rewritten just to expose the 270 recovered rows.

## Extraction and review

- extraktor/pipeline.py, storage.py, rules.py and pdfium_source.py: generic lossless observation primitives used by wheel sources.
- wheel_tables.py: physical grid primitives extracted from the former shared module; no other component-category readers.
- wheel_conditions.py: page/panel-bounded clauses and explicit references.
- wheel_ocr*.py and wheel_literal_audit.py: retained local observations and disagreements.
- quellen/Radgutachten_Breitprobe_2026-11-03: wheel sample selection, capture and review.

- wheel-catalog-site/schema_*.py: typed alignment and rule audit.
- wheel-catalog-site/review_*.py and verify_*.py: source-specific review and verification.

Some historical SQL table names retain the category_ prefix. In this repository the source catalogue has 54 wheel_sample sources and no populated independent component-category application/document catalogue. The prefix is not evidence that other modification categories are included.

## Presentation

The established German workshop interface, fonts, search structure, conditions, abbreviations and evidence links remain. Documentation is English; evidence wording is not translated into new technical claims.

Source images come from stored page images. A signed location reference selects the highlighted line or region. The whole source page is displayed for context, while original manufacturer documents are not offered as downloads.
