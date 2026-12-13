# Setup and datasets

## Supported local preview

Create a Python 3.12+ virtual environment and install requirements.txt. Start run.py from any working directory; its paths are relative to the repository. The default preview port is 8795, deliberately separate from the historical project's 8794 port.

The supported UI is run.py / sample_workshop.py. The older catalog.py server is retained for source-catalogue inspection; the multi-category demo server is not included.

## Private release data

The release tag is v0.1.0-wheel-audit. The dataset manifest lists asset names, SHA256 hashes, extracted member paths, sizes and groups.

Use tools/fetch_data.py --group core for the original database and two current databases. Use --group all for archive, historical checkpoints, review assets and the optional historical OCR runtime too. tools/fetch_data.py --verify checks already restored files without downloading.

A private-repository credential is required. Set GITHUB_TOKEN in the process environment or configure Git's credential helper through your normal GitHub login. The tool does not store or print the token. Never add a real token to this repository.

The restore tool verifies hashes and rejects archive paths outside the repository. If an existing destination differs from the release hash, it stops rather than replacing your work.

## Database roles

- eintragbar-db/db/eintragbar.db: immutable original wheel database.
- eintragbar-db/wheel-catalog-site/wheel-catalog.sqlite: read-only current source catalogue.
- eintragbar-db/wheel-catalog-site/wheel-information-final-review.sqlite: reviewed values, relationships, open issues and Schema audit.
- Other SQLite files: historical wheel-only review checkpoints, optional for the preview.

Do not run a build or reconstruction merely to view the existing snapshot. Make a separate working copy before a destructive reconstruction. Rebuilding the original SQL pipeline is not the same operation as validating or serving the audited sample.

## Optional OCR

Historical OCR comparison used local Windows OCR and Tesseract observations, with German/English trained data and retained image hashes. The optional private OCR-runtime asset preserves the original Windows runtime. It is platform-specific and is not required for viewing or validating the existing dataset.

requirements-ocr.txt describes optional Python bindings. Windows OCR also requires the Windows OCR language support used by Read-EintragbarOcr.ps1. A fresh OCR rerun is a separate operation and must not overwrite reviewed transcriptions without a source audit.

## Legacy wheel site

legacy/site contains the earlier wheel-only static interface/data for historical reference. It is not the current 54-document worksheet and is not exposed as an additional multi-category service.
