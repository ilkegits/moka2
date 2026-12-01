/* ShiHanzi on iPhone: what the website can't do by itself. Bundled into www/native.js by build.mjs and loaded after
   hanzi-writer and before the app, which sees it as window.SHI_NATIVE (and as nothing at all on the web). Vibration, saving a file and the
   stroke data replace browser features under the same names, so the app's own code stays the same everywhere. */
import { registerPlugin } from '@capacitor/core';
import { LocalNotifications } from '@capacitor/local-notifications';
import { Haptics, ImpactStyle } from '@capacitor/haptics';
import { Share } from '@capacitor/share';
import { Filesystem, Directory } from '@capacitor/filesystem';

const SignIn = registerPlugin('SignIn');
const SCHEME = 'com.shihanzi.app';
const cancelled = e => { if (e?.code === 'CANCELLED') return null; throw e; };   // closed by the person: not an error

/* ---------- vibration: iPhone web pages have none, so navigator.vibrate plays the phone's own taps ---------- */
let buzz = [];
navigator.vibrate = pat => {
  buzz.forEach(clearTimeout); buzz = [];
  let at = 0;
  [].concat(pat).forEach((ms, i) => {
    if (i % 2 === 0 && ms > 0) {
      const style = ms <= 20 ? ImpactStyle.Light : ms <= 45 ? ImpactStyle.Medium : ImpactStyle.Heavy;
      buzz.push(setTimeout(() => Haptics.impact({ style }).catch(() => {}), at));
    }
    at += ms;
  });
  return true;
};

/* ---------- saving a file: downloads do nothing inside an app, so a download link opens the share pop-up (Save to Files…) ---------- */
const click = HTMLAnchorElement.prototype.click;
HTMLAnchorElement.prototype.click = function () {
  if (!this.download) return click.call(this);
  const name = this.download.replace(/[\\/:]/g, '-');
  (async () => {
    const blob = await (await fetch(this.href)).blob();
    const data = await new Promise((ok, no) => {
      const r = new FileReader(); r.onload = () => ok(String(r.result).split(',')[1]); r.onerror = no; r.readAsDataURL(blob); });
    const { uri } = await Filesystem.writeFile({ path: name, data, directory: Directory.Cache });
    await Share.share({ files: [uri] });
  })().catch(e => { if (!/cancel/i.test(e?.message || '')) console.error('save file', e); });
};

/* ---------- stroke data: every character is inside the app, named by its code (4e2d.json) ---------- */
const strokes = (ch, ok, no) => {
  fetch(`strokes/${ch.codePointAt(0).toString(16)}.json`).then(r => { if (!r.ok) throw new Error('no strokes for ' + ch); return r.json(); }).then(ok, no);
};
const HW = window.HanziWriter, { create, loadCharacterData } = HW;
HW.create = (el, ch, o) => create.call(HW, el, ch, { charDataLoader: strokes, ...o });
HW.loadCharacterData = (ch, o) => loadCharacterData.call(HW, ch, { charDataLoader: strokes, ...o });

/* ---------- daily reminder: kept by this phone, no server. The next 14 days are planned ahead, so after two weeks away it goes quiet ---------- */
const DAYS = 14, KEY = 'shicards2.natRemind';
let rem = {};
try { rem = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (_) {}
const allowed = async () => (await LocalNotifications.checkPermissions()).display === 'granted';

async function plan(doneToday) {
  await LocalNotifications.cancel({ notifications: Array.from({ length: DAYS }, (_, i) => ({ id: i + 1 })) });
  if (!rem.on || !await allowed()) return 0;
  const notifications = [];
  for (let i = 0; i < DAYS; i++) {
    const at = new Date(); at.setDate(at.getDate() + i); at.setHours(rem.hour, 0, 0, 0);
    if (at <= new Date() || (i === 0 && doneToday)) continue;
    notifications.push({ id: i + 1, title: 'Shi Shi is waiting for you 🦁', body: 'A quick round keeps your streak going.', schedule: { at } });
  }
  if (notifications.length) await LocalNotifications.schedule({ notifications });
  return notifications.length;
}
let queue = Promise.resolve();   // one at a time: two plans at once could bring back a reminder the other one cancelled

window.SHI_NATIVE = {
  get rem() { return rem; },
  setRem(on, hour) { rem = { on, hour }; localStorage.setItem(KEY, JSON.stringify(rem)); },
  askNotify: async () => await allowed() || (await LocalNotifications.requestPermissions()).display === 'granted',
  planReminders: doneToday => queue = queue.catch(() => {}).then(() => plan(doneToday)),
  pending: async () => (await LocalNotifications.getPending()).notifications.length,
  // both give null when the person closes the pop-up
  apple: () => SignIn.apple().catch(cancelled),
  back: `${SCHEME}://auth`,
  web: url => SignIn.web({ url, scheme: SCHEME }).then(r => r.url, cancelled),
};
