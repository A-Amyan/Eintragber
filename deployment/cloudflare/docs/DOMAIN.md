Production status: the owner-approved cutover was completed on 13 December 2026. https://www.eintragbar.de/ serves the verified release. See PRODUCTION_ACCEPTANCE.md for the active version and checks. The procedure below is retained as an operational reference.

# Domain connection and rollback

Observed production hostname: **www.eintragbar.de** on Worker spring-moon-e9e0. The independent staging Worker is spring-moon-e9e0-staging. The observed www mapping was reused on the same Worker. The production config lists only that hostname; apex routing is not configured.

## Already prepared

- The observed www custom-domain route in the applied wrangler.production.json.
- Canonical redirect support exists in code; no new apex custom domain is configured.
- Root, /index.html, /impressum, /impressum.html, /datenschutz and /datenschutz.html.
- robots.txt and sitemap.xml; staging noindex, production indexable except evidence locations.
- Local fonts and a strict same-origin resource policy.
- Separate private R2 evidence binding. The domain never points to a public evidence bucket.

## Information the website cannot reveal

The public site cannot supply a Cloudflare account ID with authorization, account credentials, full zone ownership state, current Pages project configuration or private DNS settings. Do not invent these values. Fill them from the Cloudflare dashboard at deployment time. No account secret is included in this package.

## Cutover procedure

1. Save the current Pages project/deployment URL, custom-domain associations and complete DNS export. Keep the existing deployment available.
2. Confirm eintragbar.de is an active zone in the same Cloudflare account used by the Worker. If a third-party registrar hosts DNS, follow Cloudflare's zone setup process; preserve mail (MX, SPF, DKIM, DMARC) and other services.
3. Deploy staging with wrangler.json and verify the private R2 upload receipt has zero failures. Confirm operator/hosting/privacy details against the actual account settings.
4. Record staging acceptance. Production cutover is a separate operator action.
5. A Worker Custom Domain cannot be created on a hostname that still has an existing CNAME. If www currently belongs to Pages, release only the conflicting hostname association/record as part of the cutover. Do not remove unrelated DNS or the old project.
6. Deploy with wrangler.production.json, or manage the observed www custom domain in Workers & Pages > the Worker > Settings > Domains & Routes > Add > Custom Domain. Cloudflare creates the records and certificates.
7. Verify HTTPS, apex redirect, legal pages, field-K search, one case from each represented source group and the Quelle image/marker. Confirm requests for .pdf, .sqlite, .db, raw objects and .operator files return 404.
8. Keep the former deployment, data prefix and checksums. Monitor the accepted launch; do not delete the rollback material.

## Rollback

Remove the new Worker custom-domain associations, restore the former Pages/custom-domain association and exact saved DNS records, and verify the previous site over HTTPS. For a later Worker-only data update, deploy the previous Worker version together with its original R2 prefix and signing key. Never point an old worksheet snapshot at an unrelated signing key.

Official references checked during preparation:
- https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- https://developers.cloudflare.com/workers/static-assets/binding/
- https://developers.cloudflare.com/r2/api/workers/workers-api-usage/
