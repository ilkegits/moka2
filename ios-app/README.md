# ShiHanzi for iPhone

The website (`../index.html`) inside a real iPhone app, made with Capacitor 9. There is one app: the website's code checks
`NAT` (`window.SHI_NATIVE`, null on the web) in the few places where the iPhone differs.

| File | What it does |
|---|---|
| `build.mjs` | Makes `www/` (never committed): the site's files plus libraries, fonts and stroke data, so nothing the app needs to open comes from the internet. Stops with a message when `index.html` has changed in a way it doesn't know. |
| `native.js` | The iPhone side of `NAT`: sign-in, reminders. Also makes vibration, file saving and stroke data work under their usual browser names. |
| `ios/App/App/SignInPlugin.swift` | Sign in with Apple, and Google's page in Apple's secure pop-up (Google refuses to run inside an app's web view). |
| `selftest.js`, `simulator.sh` | The check in the simulator. Only in builds made with `SHI_SELFTEST=1`. |
| `APP-STORE.md` | What to type into App Store Connect: the privacy label, support and privacy addresses, crash-report symbols; and notes for Google Play. |
| `../tools/fonts.mjs` | The fonts and their licences, put inside the app (shared with the website's build). |
| `../.github/workflows/ios.yml` | Builds on GitHub's Mac (no Mac here). Runs when files in this folder change, or by hand: `gh workflow run ios.yml -R ilkegits/moka2`. |

After a website change that should reach the iPhone app, run the workflow by hand: changes to `index.html` alone don't start it.

## Rules

- Never commit `www/`, font files or the built app, and never upload them as a build download. Fontshare's licence (ITF Free Font License 2.0: Satoshi, Chillax) allows its fonts inside the app and self-hosted on our own website, not handing them out as files.
- Fonts, stroke data and libraries go into the app with their licences (`www/fonts/licences`, `www/licences`): the OFL, Arphic and MIT licences require that.
- No paywall preview, developer menu, activity log or update check in the iPhone app.
- The app ID is `com.shihanzi.app`. It can't change once the app is on Apple's servers. The name is in `capacitor.config.json`, the Xcode project, and `SCHEME` in `native.js`.

## Still needed before TestFlight

1. An Apple developer account (ilkem signs up), then the app ID with Sign in with Apple switched on, and signing in the workflow.
2. Supabase, Authentication: add `com.shihanzi.app://auth` to the redirect addresses (Google), and switch on Apple with the client ID `com.shihanzi.app`. Until then both sign-ins fail in the iPhone app. Email works.
3. Deleting an account made with Apple must also cancel Apple's sign-in token (Apple's rule). That needs a key from the developer account and a small server function. `delete_me()` doesn't do it yet.
4. Handwriting checks, pinyin typing and the backup voice use Google addresses that aren't official services for apps. They can stop working or be questioned in review: replace them or get permission before the App Store.
5. The account stays required on iPhone too (ilkem, 2026-12-01, knowing the risk). Guideline 5.1.1(v) says apps without "significant account-based features" must work without a login, and Apple's pages don't say whether syncing progress counts. For the review: a working email login, which ilkem makes and types into Apple's form (never in this repo or a chat), and a note that accounts save and sync progress.
6. Apple's privacy questions: answers in `APP-STORE.md`. Still to do: the store texts and screenshots.
