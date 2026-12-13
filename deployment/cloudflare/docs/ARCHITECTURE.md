# Architecture and data boundaries

The supplied deployment is a frozen read-only publication of the current wheel/tyre worksheet. It uses Cloudflare Workers and private R2, without a server-side Python process, OCR model, inference endpoint or GPU.

1. The offline exporter opens the isolated reference's two SQLite databases with the existing read-only connection.
2. It calls the same worksheet renderer for every one of the 2,088 physical application rows. German literal text, variant and torque scope, conditions, general notes, V/W/Y tables where source-backed and unresolved workshop notices remain the renderer's output.
3. It exports all 422 reviewed page images and exact page coordinate geometry. Only a source-location HMAC authorizes the viewer; the original PDF is never exposed.
4. The Worker executes field-K filtering and dependent selections over the exported read-only index. A selection does not automatically approve a combination. Make alone never opens an arbitrary worksheet.
5. An accepted complete case loads its pre-rendered HTML from private R2. The Quelle viewer loads a signed page location, draws the original orange box on the complete page image and links to the manufacturer's document portal. No raw image, R2 listing, PDF or SQL route is exposed.
6. The offline website-catalog.sqlite contains application identity, selector JSON, exact worksheet HTML, document metadata, statistics and every schema_* review table from the reviewed audit DB. It is a derived publication projection, not a replacement for the extraction masters, and is never placed under public/.

All objects are versioned by source/renderer identity. The upload manifest carries SHA-256 values, sizes and exact R2 keys. The uploader checks local hashes, uploads with per-object sha256 metadata and checks remote HEAD length/metadata. This remote check is not an independent full download/hash of every object; retain that distinction.

The generated website statistics are aggregate metrics with documented definitions. A full literal for a code is not proof of resolved application scope, physical clearance or legal acceptance.

The six historical cross-category quarantined combinations are not imported. This folder does not include suspension, lighting, brake or spacer datasets. Existing axle/torque/source uncertainties remain visible.

This project is suitable for the requested 54-document release. Continuous ingestion and interactive SQL-backed publication can later use an explicit D1 projection. This package does not claim that migration is already implemented.
