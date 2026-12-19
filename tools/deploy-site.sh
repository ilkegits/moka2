#!/usr/bin/env bash
# Puts the ShiHanzi website live at https://shihanzi.vercel.app (Vercel team shi-hanzi, project shihanzi):
# the landing page (site/) as the front page. The waiting-list page is gone (the app is on the App Store); /waitlist/ forwards to the front page.
# Run from anywhere:  bash tools/deploy-site.sh          (add "preview" for a test address instead of the live one)
# Needs a Vercel login on this computer (npx vercel whoami).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$(mktemp -d)"
node "$ROOT/tools/build-blog.mjs"                          # blog/*.md -> site/blog/, sitemap.xml, robots.txt, llms.txt, front-page guide cards
cp -r "$ROOT/site/." "$OUT/"
node "$ROOT/tools/selfhost-fonts.mjs" "$OUT"                # fonts from the site itself, not Google/Fontshare (privacy, German courts)
git -C "$ROOT" rev-parse HEAD > "$OUT/commit.txt"          # which commit is live: https://shihanzi.vercel.app/commit.txt
cd "$OUT"
npx --yes vercel link --yes --scope shi-hanzi --project shihanzi >/dev/null
if [ "${1:-}" = "preview" ]; then npx vercel deploy --yes; else npx vercel deploy --prod --yes; fi
