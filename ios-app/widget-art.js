/* The picture on the square home-screen widget, Word of the day (ilkem picked look A, "Gold card", 2026-12-05).
   Before the scratch: the whole square is gold foil with the writing grid pressed into it. After: the app's flashcard face,
   the character light and large, the pinyin in dark grey, the English small under it (index.html .fc-ch / .fc-py / .fc-en).
   A widget can't use the app's fonts, so the app draws the picture here, with its own fonts, and hands it over as a PNG:
   native.js for today's word; widget-before.mjs for the gold one, which never changes and is kept inside the app
   (android/app/src/main/res/drawable-nodpi/widget_before.png). Everything is measured on a 200-unit square. */
const UI = '"Satoshi",system-ui,sans-serif', HZ = '"Noto Serif SC","Songti SC",serif';
const INK = '#1E1A15', INK2 = '#4A433A', MUTED = '#978C7C', CARD = '#FCF9F3', GOLD_INK = '#7A4A00';

function sheet(px) {   // a square of px pixels with the widget's round corners; the corners stay see-through
  const cv = document.createElement('canvas'); cv.width = cv.height = px;
  const c = cv.getContext('2d'); c.scale(px / 200, px / 200);
  c.beginPath(); c.roundRect(0, 0, 200, 200, 26); c.clip();
  c.textAlign = 'center';
  return [cv, c];
}
const spaced = (c, em, px) => { if ('letterSpacing' in c) c.letterSpacing = (em * px).toFixed(2) + 'px'; };
function line(c, text, y, font, px, colour, base = 'middle', em = 0) {   // one centred line, made smaller until it fits
  let s = px; c.textBaseline = base; c.fillStyle = colour;
  const set = () => { c.font = font.replace('#', s); spaced(c, em, s); };
  for (set(); c.measureText(text).width > 172 && s > px * .72; set()) s -= .5;
  if (c.measureText(text).width > 172) { while (text.length > 1 && c.measureText(text + '…').width > 172) text = text.slice(0, -1).trimEnd(); text += '…'; }
  c.fillText(text, 100 + (em * s) / 2, y);   // letter-spacing adds its gap after the last letter too
  spaced(c, 0, s);
}

export async function widgetBefore(px = 480) {
  await Promise.all([document.fonts.load('800 78px "Baloo 2"', '?'), document.fonts.load('700 12px Satoshi', 'Tap')]);
  const [cv, c] = sheet(px);
  // the foil: the app's gold (.hdx-foil), fine lines, one band of light
  let g = c.createLinearGradient(0, 0, 200, 200);
  [[0, '#E2AE3E'], [.45, '#FFE7A0'], [.6, '#E9B949'], [1, '#C98F24']].forEach(s => g.addColorStop(...s)); c.fillStyle = g; c.fillRect(0, 0, 200, 200);
  c.strokeStyle = 'rgba(138,90,8,.1)'; c.lineWidth = 1; c.beginPath();
  for (let k = 0; k < 400; k += 5 * Math.SQRT2) { c.moveTo(k, 0); c.lineTo(0, k); } c.stroke();
  const dx = Math.sin(105 * Math.PI / 180) * 122.5, dy = -Math.cos(105 * Math.PI / 180) * 122.5;
  g = c.createLinearGradient(100 - dx, 100 - dy, 100 + dx, 100 + dy);
  [[.36, 'rgba(255,255,255,0)'], [.47, 'rgba(255,255,255,.36)'], [.58, 'rgba(255,255,255,0)']].forEach(s => g.addColorStop(...s)); c.fillStyle = g; c.fillRect(0, 0, 200, 200);
  // the writing grid, pressed in: a light edge under a dark one
  const grid = (o, colour) => { c.strokeStyle = colour; c.setLineDash([]); c.beginPath(); c.roundRect(36 + o, 36 + o, 128, 128, 10); c.stroke();
    c.setLineDash([5, 5]); c.beginPath(); c.moveTo(100 + o, 36 + o); c.lineTo(100 + o, 164 + o); c.moveTo(36 + o, 100 + o); c.lineTo(164 + o, 100 + o); c.stroke(); c.setLineDash([]); };
  grid(1, 'rgba(255,255,255,.45)'); grid(0, 'rgba(122,74,0,.3)');
  // the app's question mark (.tk-q), centred on the grid by its own shape
  c.font = '800 78px "Baloo 2",' + UI; c.textBaseline = 'alphabetic';
  const m = c.measureText('?'), y = 101 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2;
  for (const [ox, oy, colour] of [[-1, -1, 'rgba(255,255,255,.6)'], [1.5, 1.5, '#A86A0C'], [0, 0, '#F4C14E']]) { c.fillStyle = colour; c.fillText('?', 100 + ox, y + oy); }
  line(c, 'Word of the day', 14, '700 #px ' + UI, 11.5, GOLD_INK, 'top', .01);
  line(c, 'Tap to scratch', 186, '700 #px ' + UI, 12.5, GOLD_INK, 'bottom', .01);
  return cv;
}

/* w: { h: the word, py: its pinyin with tone marks, en: its meanings, the main one first } */
export async function widgetAfter(w, px = 480) {
  const n = [...w.h].length, f = n === 1 ? 92 : n === 2 ? 70 : Math.floor(160 / n);
  await Promise.all([document.fonts.load(`400 ${f}px "Noto Serif SC"`, w.h), document.fonts.load('500 17px Satoshi', w.py), document.fonts.load('500 13px Chillax', 'tea')]);
  const [cv, c] = sheet(px);
  c.fillStyle = CARD; c.fillRect(0, 0, 200, 200);
  // laid out as the card's column is: the character's line, 5 down the pinyin's, 2 down the English, the lot centred above the foot
  const top = (182 - (1.05 * f + 45.8)) / 2, pyTop = top + 1.05 * f + 5, enTop = pyTop + 21.25 + 2;
  c.font = `400 ${f}px ${HZ}`; c.textBaseline = 'alphabetic'; c.fillStyle = INK; spaced(c, n > 1 ? .08 : 0, f);
  c.fillText(w.h, 100 + (n > 1 ? .04 * f : 0), top + .9575 * f); spaced(c, 0, f);
  line(c, w.py, pyTop + 11, '500 #px ' + UI, 17, INK2, 'middle', .03);
  let en = w.en[0] || ''; c.font = '500 13.5px "Chillax",' + UI;   // as many meanings as fit on the one line
  for (const more of w.en.slice(1)) { if (c.measureText(en + '; ' + more).width > 172) break; en += '; ' + more; }
  line(c, en, enTop + 9, '500 #px "Chillax",' + UI, 13.5, MUTED);
  line(c, 'Word of the day', 189, '500 #px ' + UI, 10.5, MUTED, 'bottom');
  return cv;
}
