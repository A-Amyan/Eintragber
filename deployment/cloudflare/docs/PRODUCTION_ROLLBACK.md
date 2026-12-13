# Production rollback reference

Before the approved cutover on 13 December 2026:
- Worker: spring-moon-e9e0
- Domain: www.eintragbar.de
- Deployment: 4052f6f6-9da0-48fe-b49e-743283e91a8f
- Version: 41091392-81c1-41d4-a278-1c2384906ce1
- Staging acceptance version: 489747d4-fba8-4156-8c3c-8def7687b8f2
- Data prefix: wheels-ed0ec1d56cfb3f97

The previous Cloudflare version and local original project files are preserved. No previous version is deleted by this procedure.

If rollback is needed, use Wrangler rollback with the recorded version and the explicit production Worker name, then verify the www domain and its existing mapping. The old workers.dev endpoint was enabled before cutover; production configuration disables it. A code rollback alone does not necessarily restore non-versioned trigger settings, so review that separate setting if restoration is required. Do not remove the private evidence bucket or change other projects.

The original domain already points at this same Worker. The release reuses that mapping rather than moving to the staging Worker. Only the approved production hostname is configured; no apex or mail DNS changes are part of this cutover.
