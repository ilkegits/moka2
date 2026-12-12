# ShiHanzi for iPhone and Android

The website (`../index.html`) inside a real iPhone app and a real Android app, made with Capacitor 9. There is one app: the
website's code checks `NAT` (`window.SHI_NATIVE`, null on the web) in the few places where a phone app differs, and
`NAT.apple` / `NAT.restore` (iPhone only) for the two things Android leaves out. The folder is still called `ios-app`
because the iPhone came first: the Android project is `android/` inside it and shares everything else.

| File | What it does |
|---|---|
| `build.mjs` | Makes `www/` (never committed): the site's files plus libraries, fonts and stroke data, so nothing the app needs to open comes from the internet. Stops with a message when `index.html` has changed in a way it doesn't know. |
| `native.js` | The phone side of `NAT`, for both: sign-in, reminders, Restore purchases (iPhone). Also makes vibration (iPhone), file saving, stroke data, and on Android sharing and the voice work under their usual browser names, and sends every link to another website to the browser page over the app. |
| `ios/App/App/SignInPlugin.swift` | Sign in with Apple, and Google's page in Apple's secure pop-up (Google refuses to run inside an app's web view). Since 3.45.305 `google` asks Google itself with the iOS client "ShiHanzi iPhone" (Google Cloud project shicards, bundle `app.shihanzi.ios`, code + PKCE, no secret) and hands Supabase Google's token, so Google's page no longer shows Supabase's address (what it shows instead on a phone is still to be seen on a real iPhone). That client ID is also in Supabase's Google provider (Client IDs). |
| `ios/App/App/SystemPlugin.swift` | Opens other websites (Support, Privacy and any other outside link) in Apple's full-screen Safari page with a Done button, and Restore purchases (asks the App Store for this Apple Account's purchases). |
| `android/app/src/main/java/com/shihanzi/app/` | Android's own parts. `MainActivity`: the Back button (one page back; out of the app on the first page), upright only on phones. `SignInPlugin`: Google's page in the phone's browser over the app; the answer comes back to `com.shihanzi.app://auth`. `SystemPlugin`: other websites in that same browser page. `SpeechPlugin`: the phone's voice (Android's web view has no `speechSynthesis`; `native.js` builds one on it). |
| `android/app/src/main/res/` | Icon (the red seal from `../icons/`, on white), the seal on paper while the app starts, the small white seal for reminders. |
| `widget-art.js`, `android/…/WordWidget.java`, `WidgetPlugin.java` | Android's home-screen widget, Word of the day (a square, two by two): gold foil until today's word is uncovered in the app, then the word as a flashcard, until midnight. A widget can't use the app's fonts, so the app draws the word's picture (`widget-art.js`, through `native.js`) and hands it over; a tap on the widget opens the app on today's word (`widgetTap` in `../index.html`). The gold picture never changes and is kept in the app: `res/drawable-nodpi/widget_before.png`, made by `node widget-before.mjs` (needs Edge or Chrome here; run it again only when the gold look changes). No widget on iPhone yet. |
| `widget-art.js` (`streakArt`), `android/…/StreakWidget.java` | Android's two streak widgets: small (two by one: flame, day count, Shi Shi) and wide (four by two: also 连续N天 and this week). Paper with a faded flame until you practise today, then the streak card's red with today ticked in gold. They must be right on days the app is not opened, so the app hands over a week of pictures at once: today's and each of the next six days as it will look if nothing more is practised (`streakAhead` in `../index.html`, the same freeze rule as the app), and the phone shows the one for the day it is. With none for today it shows the empty picture kept in the app. A tap opens the Streak page. The two pictures kept in the app (`res/drawable-nodpi/widget_streak_*.webp`: the one in the phone's widget list, and the empty one) are made by `node widget-streak.mjs`, which opens the real `../index.html` so Shi Shi and the flame are the app's own; run it again when the look changes and raise `S_LOOK` in `native.js`. |
| `selftest.js`, `simulator.sh`, `android.sh` | The check in the simulator, on an iPhone and an iPad, and in an Android phone emulator. Only in builds made with `SHI_SELFTEST=1`. |
| `APP-STORE.md` | What to type into App Store Connect: the privacy label, support and privacy addresses, crash-report symbols; and notes for Google Play. |
| `../tools/fonts.mjs` | The fonts and their licences, put inside the app (shared with the website's build). |
| `../.github/workflows/ios.yml` | Builds on GitHub's Mac (no Mac here). Runs when files in this folder change, or by hand: `gh workflow run ios.yml -R ilkegits/moka2`. |
| `../.github/workflows/android.yml` | Builds on GitHub's Linux computer (no Android tools here), runs the check in an emulator and builds the app file (`.apk`) and the Google Play bundle (`.aab`). By hand: `gh workflow run android.yml -R ilkegits/moka2`. |

After a website change that should reach the apps, run the workflows by hand: changes to `index.html` alone don't start them.

## Rules

- Never commit `www/`, font files or the built app, and never upload them as a build download. Fontshare's licence (ITF Free Font License 2.0: Satoshi, Chillax) allows its fonts inside the app and self-hosted on our own website, not handing them out as files.
- Fonts, stroke data and libraries go into the app with their licences (`www/fonts/licences`, `www/licences`): the OFL, Arphic and MIT licences require that.
- No paywall preview, developer menu, activity log or update check in the iPhone or Android app.
- The app runs on iPhone (upright only) and iPad (every way round). Upright iPads keep the tab bar with a wider column; wider iPads get the desktop's left menu.
- Delete account (Menu), Support, Privacy and Report a problem must stay easy to find: Apple checks for them. Reports go by email to shihanzi.app@gmail.com.
- The app ID is `app.shihanzi.ios` on iPhone (Xcode project, `asc.mjs`, `simulator.sh`, `testflight.yml`; registered 2026-12-10 because `com.shihanzi.app` was already taken by another Apple developer) and `com.shihanzi.app` on Android (`capacitor.config.json`, `android/app/build.gradle`). Neither can change once the app is on Apple's or Google's servers. The sign-in return address stays `com.shihanzi.app://auth` on both (`SCHEME` in `native.js`): it is a link name, not the app ID.
- Android: no Sign in with Apple and no Restore purchases row (nothing is sold; Google Play brings purchases back by itself). Phones upright only, tablets every way round. The app never follows the phone's dark mode. It keeps no copy in the phone's Google backup (`allowBackup` off): progress is in the account.
- Android runs on Android 8 and later. Its look depends on the phone's web view (Android System WebView, updated through Google Play), not on the Android version.

## Still needed before TestFlight

1. Done 2026-12-10: Apple developer account, app ID `app.shihanzi.ios` with Sign in with Apple, and `.github/workflows/testflight.yml` (signs with a certificate made for each run through `asc.mjs`, then uploads). Run it by hand: `gh workflow run testflight.yml -R ilkegits/moka2`.
2. Supabase, Authentication: switch on Apple with the client ID `app.shihanzi.ios`. Until then Sign in with Apple fails in the iPhone app. Google and email work: `com.shihanzi.app://auth` is in the redirect addresses since 2026-12-05 (checked from outside: Supabase sends a sign-in for that address back to it, and one for any other app address to the website).
3. Deleting an account made with Apple must also cancel Apple's sign-in token (Apple's rule). That needs a key from the developer account and a small server function. `delete_me()` doesn't do it yet.
4. Handwriting checks, pinyin typing and the backup voice use Google addresses that aren't official services for apps. They can stop working or be questioned in review: replace them or get permission before the App Store.
5. The account stays required on iPhone too (ilkem, 2026-12-01, knowing the risk). Guideline 5.1.1(v) says apps without "significant account-based features" must work without a login, and Apple's pages don't say whether syncing progress counts. For the review: a working email login, which ilkem makes and types into Apple's form (never in this repo or a chat), and a note that accounts save and sync progress.
6. Apple's privacy questions: answers in `APP-STORE.md`. Still to do: the store texts and screenshots, for iPhone and for iPad (the app runs on iPad, so the store needs iPad screenshots too).
7. Once ShiHanzi Plus is sold: the real products, a Restore that unlocks what it finds (now it only says what it found), and a warning in Delete account that it doesn't cancel a subscription (that is done in the iPhone's Settings).

## Android: still needed before Google Play

1. Continue with Google still goes through Supabase's page on Android, so Google shows `grzuyqtbfmaonzzmopny.supabase.co` there (since 3.45.305 the website shows its own address, e.g. "Continue to shihanzi.vercel.app", and the iPhone app no longer goes through Supabase). The fix is Android's own Google sign-in (Credential Manager) with an Android client in Google Cloud, which needs the SHA-1 of the final signing key: do it once the upload key exists (4), and add the Play app-signing key's SHA-1 too.
2. Continue with Google on a real phone, once: `com.shihanzi.app://auth` is in Supabase's redirect addresses since 2026-12-05 and the way back into the app is checked in the emulator, but nobody has signed in with a real Google account inside the app yet.
3. A Google Play developer account (ilkem signs up; 25 US dollars, once). New personal accounts had to run a closed test with 12 testers for 14 days before going public (the rule when this was written: check Play Console's current one).
4. The upload key (see `APP-STORE.md`): ilkem makes it once; the build takes it from four environment variables (`SHI_KEYSTORE`, `SHI_KEYSTORE_PASSWORD`, `SHI_KEY_ALIAS`, `SHI_KEY_PASSWORD`, read in `android/app/build.gradle`), set from GitHub secrets. Without it the build is signed with a test key: fine on your own phone, refused by Google Play. `SHI_VERSION_CODE` must go up with every upload.
5. The same open points as the iPhone app: the Google addresses for handwriting, pinyin and the backup voice (4), and the required account (5): Google Play asks for a working login for its review too.
6. Play's Data safety form (answers in `APP-STORE.md`), store texts, screenshots and the 512px icon (`../icons/icon-512.png`).
7. People who made their account with Apple on an iPhone can't get into it on Android (no Apple button). To fix: Apple's sign-in through the browser page, which needs the Apple developer account first.
