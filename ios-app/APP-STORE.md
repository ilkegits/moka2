# App Store answers for ShiHanzi

What to type into App Store Connect, worked out from what the app actually sends (December 2026, version 3.45.156).
If the app starts sending something new (a paywall, analytics, a crash reporter), these answers and
`ios/App/App/PrivacyInfo.xcprivacy` must change with it.

## Addresses

| Field | Address |
|---|---|
| Privacy Policy URL | https://ilkegits.github.io/moka2/privacy.html |
| Support URL | https://ilkegits.github.io/moka2/support.html |
| Marketing URL (optional) | https://ilkegits.github.io/moka2/ |

## App Privacy (the "privacy label")

App Store Connect → the app → App Privacy → Get Started.

**Do you or your third-party partners collect data from this app?** Yes.

Tick these data types. For **every one** answer: *linked to the user*: **Yes**, *used for tracking*: **No**,
purpose: **App Functionality** only (no Analytics, no Advertising, no Product Personalization).

| Category → data type | What it is in ShiHanzi |
|---|---|
| Contact Info → **Email Address** | the account's email (or Apple's private Hide My Email address) |
| Contact Info → **Name** | the name Google or Apple gives at sign-in, and "Your name" in settings |
| Identifiers → **User ID** | the account's ID in Supabase |
| User Content → **Other User Content** | decks, cards, word bank, notes; also the lines you draw and the pinyin you type, sent to Google's handwriting and input services to read them |
| Usage Data → **Product Interaction** | progress: which cards you knew and when, streak, XP, lessons done |
| Other Data → **Other Data Types** | the kind of device that last saved (for example "iPhone OS 18.1"), stored with each online save |

Leave everything else unticked: no location, contacts, health, financial info, purchases, browsing or search history,
photos, audio, device ID, advertising data, crash data, performance data or other diagnostics.

- **Tracking: No.** No ads, no tracking SDKs, nothing shared with data brokers, so no "Allow tracking?" pop-up.
- **Crash data: not collected.** The crash reports Apple gathers itself (from people who chose to share them with
  developers) don't count as the app collecting data. ShiHanzi has no crash-report SDK of its own.
- When the paywall comes: add Purchases → **Purchase History** (App Functionality), linked, not tracking.

The same answers are in the app's privacy manifest, `ios/App/App/PrivacyInfo.xcprivacy`, which Apple reads when a
build is uploaded. It also declares the one "required reason" API the app uses: file dates (reason `C617.1`), used by
the Filesystem plugin when Export backup writes its file.

## Crash reports with readable lines (symbols)

A crash report only names functions if Apple has the build's symbol file (dSYM). ShiHanzi is set up for that:

- Release builds make a dSYM (`DEBUG_INFORMATION_FORMAT = dwarf-with-dsym`). The iPhone check on GitHub
  (`.github/workflows/ios.yml`) fails if the dSYM is missing or doesn't match the app.
- `ios/App/ExportOptions.plist` has `uploadSymbols` on, so the upload to App Store Connect carries the dSYM. When
  uploading from Xcode's Organizer instead, leave **Upload your app's symbols** ticked.
- Crash reports then appear in Xcode → Window → Organizer → Crashes, and in App Store Connect → TestFlight.
- Expected warning at upload: Apple may say the archive has no dSYM for `Capacitor.framework` / `Cordova.framework`.
  Those come ready-built from Capacitor without symbols. It is only a warning: the upload goes through, and crashes in
  ShiHanzi's own code are still readable.
- Most of ShiHanzi runs as a web page inside the app. Errors there are not app crashes and never reach Apple's reports.

## Google Play (app built, not on Google Play yet)

The Android app is `ios-app/android/` (see `README.md`). For Google Play:

- Use **Play App Signing** (the default for new apps): Google keeps the key that signs the app people download. You
  keep only an **upload key**, which signs what you send to Google. A lost upload key can be replaced through Play
  Console support; with Play App Signing you can never be locked out of updates.
- Make the upload key once, on your own computer, and keep the file and its password in your password manager, never in
  this repo or a chat:
  `keytool -genkeypair -v -keystore shihanzi-upload.jks -alias upload -keyalg RSA -keysize 2048 -validity 10000`
- For builds on GitHub: store the key file (as base64) and its passwords as repository secrets, not as files. `android/app/build.gradle` reads them from `SHI_KEYSTORE` (the path of the key file the workflow writes from the secret), `SHI_KEYSTORE_PASSWORD`, `SHI_KEY_ALIAS` and `SHI_KEY_PASSWORD`.
- Play's **Data safety** form asks the same things as Apple's label above: the same answers apply (data is encrypted in
  transit; people can ask for deletion: in the app, Menu → Delete account).
- The Android app has no native (C or C++) code, so there are no debug symbols to upload. Code shrinking is on: the
  deobfuscation file (`app/build/outputs/mapping/release/mapping.txt`) is inside the `.aab`, and Google Play reads it
  from there.
- Permissions the app asks for: internet, notifications (the daily nudge and the other notes; asked in the welcome pages, or once after the first finished round; turned off in the phone's settings), vibration,
  and starting again after the phone restarts (so the reminder survives a restart). No to-the-minute alarms
  (`SCHEDULE_EXACT_ALARM` is taken out in `AndroidManifest.xml`): Google Play asks for a reason for that one.
