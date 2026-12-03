# Smart Picks guide sync

Deploy this Worker in the owner's Cloudflare account. It accepts a short-lived Nuvio session token over HTTPS, verifies it against the official Nuvio auth service, and stores preferences under the authenticated account and profile. It stores channel ID hashes and guide settings. Requests must never be logged with headers.

1. From this directory, run `npx wrangler login` and `npx wrangler d1 create nuvio-guide-sync`. Put the returned database_id in the GUIDE_DB entry of wrangler.jsonc.
2. Run `npx wrangler d1 migrations apply nuvio-guide-sync --remote`.
3. Run `npx wrangler secret put NUVIO_PUBLISHABLE_KEY` and enter the official Nuvio publishable key from the same service configuration used by the apps. No signing key or personal access token belongs here.
4. Run `npx wrangler deploy`. Set the GitHub repository Actions variable GUIDE_SYNC_URL to the resulting HTTPS origin, then build both apps from that configuration.
5. Verify unauthenticated requests to /v1/guide/1 return 401. With two devices signed into the same account and profile, turn on Setup Sync, favorite a channel and check the other device. Repeat with removal, a guide filter, and an offline edit. Verify a second profile stays independent.

The client sends changed fields individually. Other fields survive concurrent changes. For the same field the last write received wins. This service does not copy downloaded movies between devices.
