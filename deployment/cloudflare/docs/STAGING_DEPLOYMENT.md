# Account-specific staging deployment

The owner identified the existing Cloudflare project spring-moon-e9e0. Read-only inspection confirmed that project currently serves www.eintragbar.de. Updating that production Worker would immediately change the live site.

The approved staging target is therefore a separate Worker, spring-moon-e9e0-staging, in account 6915c0405c7084835bce9c28c74e5acb. Its configuration is wrangler.staging.json. It has no custom domains or routes. Use that config for staging deployment and SOURCE_SIGNING_KEY installation. Do not deploy wrangler.production.json during this phase.

Authentication was renewed with the operator's authorized Wrangler OAuth flow. No Cloudflare billing or DNS-write scope was requested. The isolated private R2 bucket is eintragbar-wheel-evidence.

## Upload without new S3 credentials

The supplementary uploader uses Wrangler's authenticated remote R2 binding, while the upload handler runs only on 127.0.0.1:8797. The manifest restricts writes to the exact 2,932 expected object keys, sizes and SHA-256 values. A random short-lived local key authorizes local requests. It never becomes a public ingress service.

- wrangler.upload.json: remote: true for the dedicated R2 bucket.
- tools/upload-worker.mjs: manifest-limited local upload/readback handler.
- tools/upload-via-binding.mjs: uploads files and checks hash/size; --readback reads every remote object back and independently hashes its content inside the authenticated binding session.
- .operator/upload-session.env: generated local credentials for that session; not public assets or Git content.
- .operator/upload-receipt.json and remote-readback.json: operation receipts.

The upload dev command must omit --local: that flag would disable remote bindings. Confirm the R2 binding's displayed mode is remote before uploading. The bridge is stopped after upload/readback.

Run staging deployment with the account-specific config, then tools/test-cloud.mjs with the exact returned workers.dev URL. The cloud test compares every worksheet article byte-for-byte to the immutable export and exercises source pages, search, legal pages, indexing and private-route denials.

The original deployment identity was recorded before staging. Final acceptance must compare that production identity again and record the staging version ID. Domain propagation is not used as proof of upload success.
