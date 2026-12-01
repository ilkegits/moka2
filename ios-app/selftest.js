/* Runs only in the simulator check (SHI_SELFTEST=1). Prints "SELFTEST {...}" lines, and "SHOT name" when a page is
   ready for its screenshot. tools: .github/workflows/ios.yml reads both from the app's console. */
(async () => {
  const wait = ms => new Promise(ok => setTimeout(ok, ms)), res = {};
  const check = async (k, f) => { try { res[k] = await f(); } catch (e) { res[k] = 'FAILED ' + (e?.message || e); } console.log('SELFTEST ' + JSON.stringify({ [k]: res[k] })); };
  const shot = async (name, go) => { try { await go?.(); } catch (e) { console.log('SELFTEST ' + JSON.stringify({ ['page ' + name]: 'FAILED ' + (e?.message || e) })); } await wait(3500); console.log('SHOT ' + name); await wait(25000); };   // a screenshot can take 15 seconds on GitHub's Macs
  const must = (ok, why) => { if (!ok) throw new Error(why); return true; };
  addEventListener('error', e => console.log('SELFTEST ' + JSON.stringify({ error: 'FAILED ' + e.message + ' line ' + e.lineno })));
  addEventListener('unhandledrejection', e => console.log('SELFTEST ' + JSON.stringify({ promise: 'FAILED ' + (e.reason?.message || e.reason) })));
  await wait(2500);

  await check('native', () => must(NAT && isInstalled(), 'no native part'));
  await check('signInPlugin', () => must(Capacitor.isPluginAvailable('SignIn'), 'not registered'));
  await check('safeContext', () => must(isSecureContext && crypto.subtle, 'no crypto: Google sign-in would be weaker'));
  await check('fonts', async () => { for (const f of ['500 20px Satoshi', '600 20px Chillax', '800 20px "Baloo 2"', '600 20px "Noto Serif SC"', '600 20px "Noto Serif TC"'])
    { if (f.includes('TC')) { sysFont('tw'); await wait(1500); } must((await document.fonts.load(f, f.includes('Noto') ? '你' : 'a')).length, f + ' missing'); } return true; });
  await check('strokes', async () => { const n = (await HanziWriter.loadCharacterData('好')).strokes.length; return must(n === 6, 'got ' + n); });
  await check('strokesRare', async () => must((await HanziWriter.loadCharacterData('爨')).strokes.length === 30, 'wrong count'));
  await check('pinyin', () => must(autoPinyin('你好') === 'nǐ hǎo', autoPinyin('你好')));
  await check('dictionary', async () => must((await (await fetch('dict/zh-en.tsv')).text()).length > 1e6, 'too short'));
  await check('accountsLibrary', async () => must(typeof (await import('./vendor/supabase.js')).createClient === 'function', 'no createClient'));
  await check('accountsReachable', async () => must((await fetch(SB_URL + '/auth/v1/settings', { headers: { apikey: SB_KEY } })).ok, 'no answer'));
  await check('handwritingReader', async () => { const s = 200, c = await recognize([[20, 60, 100, 140, 180].map((x, i) => ({ x, y: 100, t: i * 40 }))], s); return must(c?.includes('一'), JSON.stringify(c)); });
  await check('vibrate', () => must(navigator.vibrate([10, 20, 10]) === true, 'no'));
  await check('info', () => ({ voices: speechSynthesis.getVoices().filter(v => /^(zh|yue)/i.test(v.lang)).map(v => v.lang + ' ' + v.name), share: !!navigator.share, top: getComputedStyle(document.documentElement).getPropertyValue('--sat') || '' }));
  await check('loadedFromInternet', () => [...new Set(performance.getEntriesByType('resource').map(e => new URL(e.name)).filter(u => u.protocol.startsWith('http')).map(u => u.host))]);

  await shot('1-first-run');
  await shot('2-save-progress', async () => { obGo('pay'); await check('noPaywall', () => must(OB_STEPS[S.ob.i] === 'save' && !document.querySelector('.ob2-plans'), 'the paywall preview shows')); });
  await check('accountNeeded', () => must(S.ob?.gate && !document.querySelector('[data-ob="nosave"]') && [...$('#frame').children].some(e => e.inert), 'the sign-in page can be skipped'));
  // nobody can sign in here, so from this point the test takes the sign-in page away itself
  await shot('3-home', async () => { window.acctGate = () => {}; S.ob = null; closeLayer(() => { S.instant = true; render(); }); await wait(600); for (const e of $('#frame').children) e.inert = false; });
  await shot('4-menu', async () => { settingsSheet(); await wait(600); await check('menu', () => must(!document.querySelector('#sDev,#sLog,#sUpd,#sInst') && document.querySelector('#sPriv'), 'wrong rows')); });
  await shot('5-sign-in', async () => { closeSheet(); await wait(700); acctSheet(); await wait(600); await check('appleButton', () => must(document.querySelector('#acA'), 'missing')); });
  await shot('6-reminder', async () => { closeSheet(); await wait(700); remindSheet(); });
  await shot('7-notification-question', () => { closeSheet(); remindSet(true, 19); });   // the phone's own question comes up
  console.log('SELFTEST ' + JSON.stringify({ done: true }));
})();
