# Eintragber

**Source-traceable vehicle modification planning — starting with wheels and tyres, expanding toward combined modifications.**

Eintragber is the private code repository for the Eintragbar project.

## Project vision

Eintragbar starts with wheels and tyres. Its long-term goal is to connect information across vehicle modification categories, including springs, suspension systems, spacers, brakes, lighting, bodywork and other components covered by approval documentation.

The central challenge is understanding how several modifications work together on the same vehicle. Approval documents typically describe individual components. They may include restrictions concerning other modifications, but often do not fully explain the compatibility of a complete configuration.

Eintragbar aims to address this gap by building a detailed, structured database for each component category, then linking those databases through vehicle identity, installation conditions and source evidence.

This would help workshops review configurations such as wheels and tyres combined with suspension changes, spacers and bodywork, while identifying relevant conditions, potential conflicts, missing documents and checks that require measurement or physical inspection.

Every extracted value and condition should remain traceable to its document, page and source location. Where the documents do not establish compatibility, the platform should make that uncertainty visible.

The current published release focuses on wheels and tyres. Additional component catalogues and combined-modification analysis are planned development stages.

## Current implementation

The reviewed 54-document publication is live at https://www.eintragbar.de/. The Cloudflare production adapter, deployment receipts and reproducible private data snapshot are included; the original local extraction/runtime remains available.

The local application lets a workshop search by vehicle approval number (registration field K), or select a make, model, wheel and tyre. It presents the extracted installation conditions, tyre information, wheel variants, fastening hardware, torque evidence, abbreviations, general instructions and explicitly unresolved items. A Quelle link points to a source page with the relevant text/value highlighted. Manufacturer links remain available; the application does not offer original-PDF downloads.

The current working view is based on 54 source documents, 422 pages and 2,088 application rows. The larger original database and document archive are separate inputs, not evidence that every archived document has passed the same audit.

## Scope

**Current release:** wheel/rim and tyre extraction, wheel-specific clearance/bodywork conditions, wheel fastening and torque research, source preservation, workshop worksheets and verification code.

**Planned expansion:** separate extractors and structured SQL catalogues for springs, suspension systems, spacers, brakes, lighting, bodywork and other documented modifications. Each category will retain its own technical values, application scope, conditions and source evidence.

**Combined-modification goal:** connect those catalogues so a workshop can review several modifications as one vehicle configuration, with visible dependencies, potential conflicts, missing evidence and required physical checks. This functionality is planned and is not part of the current wheel/tyre release.

Independent catalogues for the additional categories are not yet included in this repository. References to other modifications inside a wheel approval remain part of that document's conditions. Credentials, unrelated projects and backups remain outside source-code publication.

All project documentation is in English. German technical quotations, the workshop interface and the six original Schema files retain their original wording. See [the source-language policy](docs/PROVENANCE.md).

## Quick start

Use Python 3.12 or newer. The publication copy was tested using a clean Python 3.12 virtual environment.

```text
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python tools/fetch_data.py --group core
.venv/Scripts/python run.py
```

On Linux/macOS, replace .venv/Scripts/python with .venv/bin/python. Data downloads require access to this private GitHub repository. The downloader reads GITHUB_TOKEN from the environment, or uses Git's existing credential helper; it never asks you to put a token in a command argument.

Open http://127.0.0.1:8795/. On Windows, Start-Eintragber.ps1 is also available. An alternative port can be passed using --port. The server binds to loopback and does not start a cloud service.

## Evidence status

- 99 Schema checks pass; 1,101 audit entries cover the six files, including definitions, examples and comments.
- All 2,088 current worksheets pass the local rendering regression.
- The 363-case torque follow-up retains 176 resolved cases and 187 cases still open with source reasons.
- 452 entries are only partially proven at full-clause level; eight Schema/source conflicts and 20 reviewed workshop source notices remain explicit.

This is a research/workshop preparation preview, not a 100% semantic-completeness or legal-fitment declaration. Raw-text coverage, typed extraction, semantic scope, physical inspection and legal acceptance are different checks.

## Cloudflare deployment

The published JavaScript Worker and exact public assets are in [deployment/cloudflare](deployment/cloudflare/README.md). Production version 60c0f657-9bcd-4532-98e3-87a686b123a3 serves [www.eintragbar.de](https://www.eintragbar.de/), with private R2 worksheets and signed page evidence. The SQLite extraction/review masters and local Python preview are retained. D1 is not used by this release.

All 2,088 production worksheets matched the frozen export; all 350 referenced source pages and all 2,932 remote R2 objects passed their documented checks. See [deployment and domain details](docs/CLOUDFLARE.md) and [production acceptance](deployment/cloudflare/docs/PRODUCTION_ACCEPTANCE.md).

The private [v0.2.0-cloudflare release](https://github.com/A-Amyan/Eintragber/releases/tag/v0.2.0-cloudflare) archives the exact R2 object set plus the derived SQLite projection. Restore it using tools/restore_cloudflare_snapshot.py; a fresh local preview rebuilds from the original private core inputs and generates a new local signing key. Production secrets are never included. No deployment runs automatically on Git push.

## Documentation

- [Current status](docs/CURRENT_STATUS.md)
- [Setup and datasets](docs/SETUP.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Extraction and review method](docs/EXTRACTION_METHOD.md)
- [Database guide](docs/DATABASE.md)
- [Provenance and source language](docs/PROVENANCE.md)
- [Schema audit](docs/SCHEMA_AUDIT.md)
- [Known issues](docs/KNOWN_ISSUES.md)
- [Validation](docs/VALIDATION.md)
- [Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Data and document policy](docs/DATA_POLICY.md)
- [Publication manifest](data/source-origins.json)

Large databases, original approval PDFs and review images are distributed only as checksummed assets of the private repository release. They are intentionally absent from ordinary source-code history.
