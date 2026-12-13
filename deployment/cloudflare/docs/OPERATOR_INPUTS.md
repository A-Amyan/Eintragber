# Operator inputs

No additional information is needed to run the included local preview.

Before remote deployment, obtain these values from your own Cloudflare account:

| Value | Where / use |
|---|---|
| Cloudflare account | Choose the account containing the active eintragbar.de zone when running wrangler login. If there are multiple accounts, set CLOUDFLARE_ACCOUNT_ID to the intended account. |
| CLOUDFLARE_ACCOUNT_ID | Dashboard account ID, 32 hexadecimal characters; used by the R2 upload endpoint. |
| R2_ACCESS_KEY_ID | Dedicated R2 S3 access key, scoped to object read/write on eintragbar-wheel-evidence. Set only in the terminal/environment used by the uploader. |
| R2_SECRET_ACCESS_KEY | Matching R2 secret. Never put it in public/, source files, screenshots, chat or Git. |
| Existing Pages deployment / DNS mapping | Record for cutover and rollback. The current website's privacy page says Pages, but the live account settings still need checking. |
| Account-level request logs / analytics / security options | Confirm they match the privacy statement. The supplied Worker disables Workers observability; this does not disable unrelated zone-level services. |
| R2 plan / enablement | The bucket and uploads require R2 enabled in the account. No paid resources were activated during preparation. |

SOURCE_SIGNING_KEY is already generated in .operator/worker-secrets.json. It authorizes exactly quoted source locations; it is not a Cloudflare API key. The same key must be installed as a Worker secret before staging use. Keep it with the associated snapshot for reproducible rollback. It is intentionally excluded from static assets and Git.

Default names:
- Worker: eintragbar-wheels
- Private bucket: eintragbar-wheel-evidence
- Canonical host: www.eintragbar.de

Change a name in both configuration files if it conflicts with another project. Never reuse or alter resources from the user's Shopi deployments.
