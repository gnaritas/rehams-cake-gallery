# DEPLOY — rehams-cake-gallery

Built 2026-12-10/11 (card t_5d1f9595). Pre-open bakery, Alderwood Mall first storefront.

## Live
- Origin: https://rehams-cake-gallery-demo.up.railway.app
- Railway: dedicated project `rehams-cake-gallery` 8a732e42-0b9a-4d02-a8c8-2569ab4e47c5 · service b2e6e835-4c3b-4926-9f8a-bbb3cd6c1333 · domain d6e52525-6fc8-40d5-af85-8c81331f67fb
- Latest deployment: e3c27cfa (SUCCESS 2026-12-11) — footer auto-margin fix; prior: c57ce217 (CSS sticky/contrast), f38e7f2b (flat sweets pages), 6fc88a4b (nested), 0ace75f0 (BREVO var), 925ee01f (initial)
- GitHub: https://github.com/gnaritas/rehams-cake-gallery (public, mirror of projects/websites/sites/rehams-cake-gallery)

## Pages (9)
index · story · sweets · sweets-baklava · sweets-holiday-orders · contact · privacy · thanks · 404 (+ sitemap.xml, robots.txt)

## Proofs
- _verify.py: PASS — pages 9, fail [], warn [] (final run post e3c27cfa)
- Render sweep: 18/18 shots (9 paths × desktop/mobile), overflow 0, console clean (except expected 404 probe), vision sign-off ALL CLEAN. Map embeds blank in headless capture = harness artifact (songbird ruling): contact page commits 2 frames incl. google.com/maps/embed URL; iframe geometry gate passes.
- Funnel: OPEN (t=rehams-cake-gallery-build0) / CLICK (t1) / CONTACT / MAILSENT ×3 — Brevo mids 202612110313.70550529771, 202612110315.34446750940 (+ smoke). X-Robots-Tag noindex on every response.
- Local smoke (PORT 3999): all routes green.

## Facts on site (sources)
- Phone (425) 375-8889 — facebook.com/rehamcakes contact block, re-verified 2026-12-11 (25 display hits + 22 tel: hrefs, no mangling)
- Email rema.reem@gmail.com — same FB block (owner contact for pitch)
- Address: Alderwood Mall, 3000 184th St SW, Lynnwood, WA 98037 — whatnow.com Dec-9 + alderwoodmall.com directories
- Pre-open framing: 'opening soon' everywhere; no opening-date/hours claims; holiday-orders angle (FB Dec-9 post)
- Founded 2018 (Reham/Rahem Elsayed + Ahmed Namatalla); cottage food permit Sept 2024; 2023 kiosk; Nov 2025 mall location history (mylynnwoodnews.com)

## Status: PITCH HELD — photos-first (2026-12-03 ruling)
GBP listing exists, 0 photos (pre-open). Receipt: photos/photos_receipt.json (count 0).
Gallery watch card owns re-check: 'Site gallery watch: Reham's Cake Gallery' (idempotency site-gallery-rehams-cake-gallery). t1 send seat comes after gallery lands.
- shop_tz seeded: America/Los_Angeles (source: verified shop address)
- lane.db deploy row: upserted 2026-12-11; exports verified IDENTICAL (deploy_state 181 / preview_urls 124 / service_ids 180)

## CSS notes (post-sweep fixes, all deployed in e3c27cfa lineage)
- body flex column min-height 100vh + .foot margin-top:auto (line 97 rule was overriding — fixed) = sticky footer on short pages
- .card flex + .more margin-top:auto = CTA alignment
- --pist #5f6c46 (contrast nit fixed)
