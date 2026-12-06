/* SmartAlarm panel – look & feel of SmartHeat */
const ICON = {
  shield: '<path d="M12 2.5l8 3v6c0 5-3.4 8.7-8 10-4.6-1.3-8-5-8-10v-6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  shieldok: '<path d="M12 2.5l8 3v6c0 5-3.4 8.7-8 10-4.6-1.3-8-5-8-10v-6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8.5 12l2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/>',
  shieldoff: '<path d="M12 2.5l8 3v6c0 5-3.4 8.7-8 10-4.6-1.3-8-5-8-10v-6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M4 4l16 16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  door: '<path d="M6 21V4a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v17M3 21h18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="14.5" cy="12.5" r="1.2"/>',
  window: '<path d="M4 3h16v18H4zM12 3v18M4 12h16" fill="none" stroke="currentColor" stroke-width="1.8"/>',
  vibration: '<rect x="8" y="4" width="8" height="16" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 8v8M20 8v8M1.5 10v4M22.5 10v4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>',
  motion: '<circle cx="13" cy="4.5" r="2"/><path d="M9 21l3-6 2.5 2.5V22M7 12l3-4h4l3 4M11 8l-2 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
  presence: '<circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 21a8 8 0 0 1 16 0" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M19 4.5a6 6 0 0 1 0 7M21.5 2.5a9 9 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/>',
  tamper: '<path d="M12 3l10 18H2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 10v5M12 17.5v.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
  smoke: '<path d="M4 18h16M6 14c0-2 2-2 2-4s-2-2-2-4M11 14c0-2 2-2 2-4s-2-2-2-4M16 14c0-2 2-2 2-4s-2-2-2-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  heat: '<path d="M12 2c1 3.5-1.5 5.5-1.5 8a2.5 2.5 0 0 0 5 0c0-1-.3-2-.8-2.8C17.6 9 19 11.6 19 14.5A7 7 0 0 1 5 14.5C5 9.5 10 7 12 2z"/>',
  co: '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><text x="12" y="15.5" font-size="9" font-weight="700" text-anchor="middle" fill="currentColor" font-family="sans-serif">CO</text>',
  water: '<path d="M12 3s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/>',
  other: '<circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="2.5"/>',
  moon: '<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
  suitcase: '<rect x="3" y="7" width="18" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 7V5a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2" fill="none" stroke="currentColor" stroke-width="1.8"/>',
  walk: '<circle cx="13" cy="4.5" r="2"/><path d="M8 21l3-7 3 3v5M8 11l3-3h3l2 4h3M11 8l-1 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
  person: '<circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 21a8 8 0 0 1 16 0" fill="none" stroke="currentColor" stroke-width="1.8"/>',
  lock: '<rect x="5" y="10.5" width="14" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="1.8"/>',
  unlock: '<rect x="5" y="10.5" width="14" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5V7.5a4 4 0 0 1 7.6-1.7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  bell: '<path d="M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 21h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  belloff: '<path d="M6 17V11a6 6 0 0 1 9.5-4.9M18 11v6l2 2H4M10 21h4M3 3l18 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
  siren: '<path d="M6 19v-6a6 6 0 0 1 12 0v6M4 19h16v2H4zM12 3V1.5M5 6 4 5M19 6l1-1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  bulb: '<path d="M9 18h6M10 21h4M8 14a6 6 0 1 1 8 0c-.8.7-1 1.6-1 2.5H9c0-.9-.2-1.8-1-2.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  clock: '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  check: '<path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
  alert: '<path d="M12 3l10 18H2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M12 10v5M12 17.5v.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
  home: '<path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  battery: '<rect x="2.5" y="7" width="17" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M21.5 10.5v3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><rect x="5" y="9.5" width="4" height="5" rx=".6"/>',
  wifioff: '<path d="M2 8.5a15 15 0 0 1 5-2.8M22 8.5A15 15 0 0 0 11 5M5.5 12a10 10 0 0 1 3-1.7M18.5 12a10 10 0 0 0-3.5-1.9M9 15.5a5 5 0 0 1 6 0M3 3l18 18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="12" cy="19" r="1.3"/>',
  key: '<circle cx="8" cy="14" r="4.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M11.2 10.8 20 2M17 5l2.5 2.5M14.5 7.5 17 10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
  bolt: '<path d="M13 2 4 14h7l-1 8 9-12h-7z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  menu: '<path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
  search: '<path d="M10.5 4a6.5 6.5 0 0 1 5.2 10.4l4.4 4.4-1.4 1.4-4.4-4.4A6.5 6.5 0 1 1 10.5 4zm0 2a4.5 4.5 0 1 0 0 9 4.5 4.5 0 0 0 0-9z"/>',
  trash: '<path d="M5 7h14M10 7V5h4v2M7 7l1 13h8l1-13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
  plus: '<path d="M6 12h12M12 6v12" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
  back: '<path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>',
  gear: '<circle cx="12" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
};
const icon = (name, size = 18) => `<svg class="ic" viewBox="0 0 24 24" width="${size}" height="${size}" fill="currentColor" aria-hidden="true">${ICON[name] || ""}</svg>`;
const clone = (o) => JSON.parse(JSON.stringify(o));
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const hhmm = (iso) => (iso ? new Date(iso).toLocaleTimeString("de-DE", { hour: "2-digit", minute: "2-digit" }) : "");
const when = (iso) => {
  if (!iso) return "";
  const d = new Date(iso), t = new Date(), y = new Date(); y.setDate(t.getDate() - 1);
  if (d.toDateString() === t.toDateString()) return `heute ${hhmm(iso)}`;
  if (d.toDateString() === y.toDateString()) return `gestern ${hhmm(iso)}`;
  return d.toLocaleDateString("de-DE", { weekday: "short", day: "numeric", month: "numeric" }) + " " + hhmm(iso);
};
const ago = (iso) => {
  if (!iso) return "";
  const m = Math.round((Date.now() - new Date(iso).getTime()) / 60000);
  if (m < 1) return "gerade eben"; if (m < 60) return `vor ${m} min`;
  const h = Math.round(m / 60); if (h < 24) return `vor ${h} h`;
  return `vor ${Math.round(h / 24)} Tagen`;
};
const secsLeft = (iso) => (iso ? Math.max(0, Math.ceil((new Date(iso).getTime() - Date.now()) / 1000)) : 0);
const MODE_ICON = { away: "walk", night: "moon", vacation: "suitcase" };
const MODE_SUB = { away: "Alle sind weg", night: "Außenhaut scharf, innen frei", vacation: "Länger weg" };
const STATE_WORD = {
  door: ["Zu", "Offen"], window: ["Zu", "Offen"], vibration: ["Ruhig", "Erschütterung"], motion: ["Ruhig", "Bewegung"],
  presence: ["Leer", "Jemand da"], tamper: ["OK", "Sabotage"], smoke: ["OK", "RAUCH"], heat: ["OK", "HITZE"],
  co: ["OK", "CO-ALARM"], water: ["Trocken", "WASSER"], other: ["Aus", "An"],
};
const LOG_ICON = { triggered: ["siren", "bad"], pending: ["clock", "warn"], armed: ["shieldok", "blue"], arming: ["clock", "blue"],
  disarmed: ["shieldoff", "sage"], arm_failed: ["alert", "warn"], danger: ["smoke", "bad"], danger_end: ["check", "sage"],
  problem: ["alert", "warn"], code_wrong: ["key", "bad"], grace: ["home", "blue"], silence: ["belloff", "blue"],
  trigger_end: ["belloff", "blue"], tamper: ["tamper", "bad"], sensor: ["motion", "blue"] };
const SETTINGS_TABS = [
  ["sensors", "Sensoren", "door"], ["modes", "Modi & Zeiten", "clock"], ["users", "Benutzer & Codes", "key"],
  ["auto", "Automatik", "home"], ["alarm", "Bei Alarm", "siren"], ["danger", "Rauch, CO & Wasser", "smoke"],
  ["notify", "Benachrichtigungen", "bell"],
];

const STYLE = `
:host { display:block; min-height:100vh;
  --bg: #ffffff; --card: var(--card-background-color, #fff); --card2: var(--secondary-background-color, #f5f5f5);
  --ink: var(--primary-text-color, #212121); --ink2: var(--secondary-text-color, #727272); --line: var(--divider-color, rgba(0,0,0,.12));
  --accent: var(--primary-color, #03a9f4); --accent-ink: var(--text-primary-color, #fff);
  --heatc: var(--state-climate-heat-color, #ff8100); --coolc: var(--state-climate-cool-color, #2b9af9);
  --soft: rgba(127,127,127,.12); --sage: var(--success-color, #43a047); --sage-soft: rgba(67,160,71,.12);
  --blue: var(--info-color, #039be5); --blue-soft: rgba(3,155,229,.12);
  --warn: var(--warning-color, #ffa600); --warn-soft: rgba(255,166,0,.14); --bad: var(--error-color, #db4437); --bad-soft: rgba(219,68,55,.12);
  --shadow: var(--ha-card-box-shadow, none); --radius: var(--ha-card-border-radius, 12px);
  --s1:#257de0; --s2:#f47230; --ref:#8a8a8a; --grid: var(--divider-color, #e8e8e8);
  --font: var(--ha-font-family-body, var(--paper-font-body1_-_font-family, Roboto, Noto, sans-serif));
  --serif: var(--font); --sans: var(--font);
  background: var(--bg); color: var(--ink); font-family: var(--font); font-size:14px; -webkit-font-smoothing: antialiased; }
.nav { overflow-x:auto; scrollbar-width:none; } .nav::-webkit-scrollbar { display:none; } .nav button { white-space:nowrap; }
.ovhero { display:flex; gap:18px; align-items:center; flex-wrap:wrap; color:#fff; border:none; background:linear-gradient(135deg,#2f6f9e,#4aa3d8); }
.ovhero.ovm-heat { background:linear-gradient(135deg,#d9622b,#f2a14b); } .ovhero.ovm-warn { background:linear-gradient(135deg,#b7791f,#e0b04a); }
.ovhero.ovm-bad { background:linear-gradient(135deg,#b3261e,#e35d4f); } .ovhero.ovm-ok { background:linear-gradient(135deg,#2e7d5b,#4cae7f); }
.ovh-l { flex:1; min-width:220px; } .ovh-greet { font-size:15px; opacity:.9; } .ovh-mood { font-size:26px; font-weight:600; margin:4px 0 6px; line-height:1.2; }
.ovh-meta { font-size:14px; opacity:.9; } .ovh-r { display:flex; gap:22px; } .ovh-k { font-size:12px; opacity:.85; text-transform:uppercase; letter-spacing:.5px; }
.ovh-v { font-size:30px; font-weight:600; display:flex; align-items:center; gap:4px; }
.ovgrid { display:grid; grid-template-columns:repeat(auto-fill,minmax(260px,1fr)); gap:14px; margin-top:14px; }
.ovtile { cursor:pointer; transition:transform .12s, box-shadow .12s; margin:0; } .ovtile:hover { transform:translateY(-2px); box-shadow:0 6px 18px rgba(0,0,0,.08); }
.ovtile.ovhot { box-shadow:inset 0 0 0 2px rgba(255,122,26,.45); }
.ovt-h { display:flex; align-items:center; gap:6px; font-weight:600; color:var(--ink2); font-size:14px; } .ovt-go { margin-left:auto; font-size:20px; opacity:.5; }
.ovbig { font-size:34px; font-weight:600; margin:6px 0 2px; }
.ovr-n { overflow:hidden; text-overflow:ellipsis; white-space:nowrap; } .ovr-t { text-align:right; display:flex; justify-content:flex-end; align-items:center; gap:2px; }
:host(.dark) { --bg: var(--primary-background-color, #111111); --s1:#338ced; --s2:#e76624; --ref:#9c9c9c; }
* { box-sizing:border-box; }
.ic { vertical-align:-3px; flex:none; }
button { font:inherit; color:inherit; }
.top { display:flex; flex-wrap:wrap; align-items:center; gap:10px; padding:14px 20px 6px; max-width:1180px; margin:0 auto; }
.top h1 { font-weight:400; font-size:22px; margin:0; flex:1; }
.iconbtn { background:none; border:none; width:40px; height:40px; border-radius:50%; display:inline-flex; align-items:center; justify-content:center; cursor:pointer; color:var(--ink); }
.iconbtn:hover { background:var(--soft); }
.nav { display:flex; gap:4px; }
.nav button { border:none; background:none; padding:7px 14px; border-radius:999px; cursor:pointer; color:var(--ink2); }
.nav button.on { background:var(--accent); color:var(--accent-ink); }
.wrap { max-width:1180px; margin:0 auto; padding:8px 20px 90px; }
.greet { color:var(--ink2); margin:0 0 14px; }
.chips { display:flex; flex-wrap:wrap; gap:8px; margin-bottom:18px; }
.chip { display:inline-flex; align-items:center; gap:6px; background:var(--card); border:1px solid var(--line); border-radius:999px; padding:6px 12px; font-size:14px; }
.chip b { font-weight:600; }
.notes { display:flex; flex-direction:column; gap:8px; margin-bottom:20px; }
.note { display:flex; gap:10px; align-items:flex-start; padding:12px 14px; border-radius:var(--radius); background:var(--card); border:1px solid var(--line); cursor:pointer; }
.note .ico { width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; flex:none; }
.note.n-blue .ico { background:var(--blue-soft); color:var(--blue); } .note.n-warn .ico { background:var(--warn-soft); color:var(--warn); }
.note.n-bad .ico { background:var(--bad-soft); color:var(--bad); } .note.n-sage .ico { background:var(--sage-soft); color:var(--sage); }
.note .t { font-weight:600; } .note .d { color:var(--ink2); font-size:14px; }
.grid { display:grid; grid-template-columns:repeat(auto-fill, minmax(330px, 1fr)); gap:16px; }
.card { background:var(--card); border-radius:var(--radius); box-shadow:var(--shadow); border:1px solid var(--line); padding:16px; }
.room { display:flex; flex-direction:column; gap:12px; cursor:pointer; transition:transform .15s, box-shadow .15s; }
.room:hover { transform:translateY(-2px); }
.room-top { display:flex; gap:14px; align-items:center; }
.room h2, .h2 { font-weight:500; font-size:17px; margin:0 0 2px; }
.say { font-size:15px; } .sub { color:var(--ink2); font-size:14px; }
.tbl { border-collapse:collapse; } .tbl th { font-weight:500; color:var(--ink2); font-size:12px; padding:4px 6px; border-bottom:1px solid var(--line); } .tbl td { padding:5px 6px; border-bottom:1px solid var(--line); font-variant-numeric:tabular-nums; }
.state-ico { display:inline-flex; align-items:center; gap:6px; }
.heat { color:var(--heatc); } .cool { color:var(--blue); } .ok { color:var(--sage); } .warnc { color:var(--warn); } .badc { color:var(--bad); }
.room-foot { display:flex; align-items:center; gap:8px; }
.round { width:38px; height:38px; border-radius:50%; border:1px solid var(--line); background:var(--card2); display:inline-flex; align-items:center; justify-content:center; cursor:pointer; }
.round:hover { background:var(--soft); border-color:var(--accent); }
.pill { border:1px solid var(--line); background:var(--card2); border-radius:999px; padding:6px 12px; cursor:pointer; font-size:14px; }
.pill:hover { border-color:var(--accent); }
.hum { display:inline-flex; align-items:center; gap:5px; font-size:14px; color:var(--ink2); }
.section { font-size:16px; font-weight:500; margin:26px 0 10px; }
.more { display:flex; flex-wrap:wrap; gap:10px; }
.more .card { padding:12px 16px; display:flex; align-items:center; gap:12px; border-radius:16px; }
.btn { background:var(--accent); color:var(--accent-ink); border:none; padding:9px 18px; border-radius:999px; cursor:pointer; font-weight:600; }
.btn:disabled { opacity:.45; cursor:default; }
.btn.ghost { background:none; color:var(--accent); border:1px solid var(--line); font-weight:500; }
.btn.ghost:hover { border-color:var(--accent); }
.btn.danger { background:var(--bad); color:#fff; }
.stabs { display:flex; flex-direction:column; gap:10px; position:sticky; top:0; z-index:2; background:var(--bg, var(--primary-background-color)); padding:6px 0 10px; }
.stabs .tabs button { display:inline-flex; align-items:center; gap:6px; }
@media (max-width: 700px) { .stabs .tabs { flex-wrap:nowrap; overflow-x:auto; scrollbar-width:none; padding-bottom:2px; } .stabs .tabs::-webkit-scrollbar { display:none; } .ssearch { max-width:none; } }
.ssearch { display:flex; align-items:center; gap:8px; border:1px solid var(--line); border-radius:999px; padding:6px 14px; background:var(--card); color:var(--ink2); max-width:360px; }
.ssearch input { border:0; outline:0; background:transparent; flex:1; font:inherit; color:var(--ink); padding:2px 0; }
@media (max-width: 700px) { .plog > div { grid-template-columns:1fr; gap:0; } }
.news { border-left:4px solid var(--accent, var(--primary-color)); margin-bottom:14px; }
.news ul { margin:8px 0 0; padding-left:20px; line-height:1.55; }
.chip .x { border:0; background:transparent; cursor:pointer; color:inherit; padding:0 0 0 4px; font:inherit; }
button.chip { cursor:pointer; font:inherit; }
.tabs { display:flex; gap:6px; flex-wrap:wrap; margin:18px 0 16px; }
.tabs button { border:1px solid var(--line); background:var(--card); padding:8px 16px; border-radius:999px; cursor:pointer; color:var(--ink2); white-space:nowrap; }
.tabs button.on { background:var(--accent); color:var(--accent-ink); border-color:var(--accent); }
.hero { display:flex; gap:22px; align-items:center; flex-wrap:wrap; }
.hero .say { font-size:17px; }
.toggles { display:flex; gap:18px; margin-left:auto; flex-wrap:wrap; }
label.tg { display:inline-flex; align-items:center; gap:8px; cursor:pointer; }
.switch { position:relative; width:42px; height:24px; display:inline-block; flex:none; }
.switch input { opacity:0; width:0; height:0; }
.switch span { position:absolute; inset:0; background:var(--line); border-radius:24px; transition:.2s; cursor:pointer; }
.switch span::before { content:""; position:absolute; width:18px; height:18px; left:3px; top:3px; background:#fff; border-radius:50%; transition:.2s; box-shadow:0 1px 2px rgba(0,0,0,.2); }
.switch input:checked + span { background:var(--sage); }
.switch input:checked + span::before { transform:translateX(18px); }
.switch input:disabled + span { opacity:.5; }
.legend { display:flex; flex-wrap:wrap; gap:14px; align-items:center; color:var(--ink2); font-size:13px; margin-top:10px; }
input[type=datetime-local] { width:200px; }
.sw { width:22px; height:9px; border-radius:4px; display:inline-block; }
.editor { margin-top:22px; padding-top:18px; border-top:1px dashed var(--line); }
.dot { width:14px; height:14px; border-radius:50%; display:inline-block; }
input, select { font:inherit; color:var(--ink); background:var(--card); border:1px solid var(--line); border-radius:10px; padding:7px 10px; }
input:focus, select:focus { outline:2px solid var(--accent); outline-offset:0; border-color:transparent; }
input[type=number] { width:84px; } input[type=time] { width:112px; }
.stepper { display:inline-flex; align-items:center; gap:4px; }
.rows { display:grid; grid-template-columns:minmax(200px, 300px) 1fr; gap:14px 18px; align-items:center; }
.rows .lbl small { display:block; color:var(--ink2); font-size:13px; margin-top:2px; }
.hint { color:var(--ink2); font-size:13.5px; }
.warn { color:var(--warn); font-size:13.5px; }
.stack > * + * { margin-top:16px; }
.therm { border:1px solid var(--line); border-radius:var(--radius); padding:14px; }
.therm + .therm { margin-top:10px; }
.therm-head { display:flex; align-items:center; gap:10px; }
.therm-head .n { font-weight:600; flex:1; }
details { margin-top:10px; } summary { cursor:pointer; color:var(--ink2); font-size:14px; }
details[open] summary { margin-bottom:10px; }
.checks { display:flex; flex-wrap:wrap; gap:8px 18px; margin-top:8px; }
.badge { display:inline-flex; align-items:center; gap:5px; padding:3px 10px; border-radius:999px; font-size:13px; }
.badge.ok { background:var(--sage-soft); } .badge.warnb { background:var(--warn-soft); color:var(--warn); } .badge.badb { background:var(--bad-soft); color:var(--bad); }
.savebar { position:fixed; left:0; right:0; bottom:0; display:flex; justify-content:center; pointer-events:none; z-index:5; }
.savebar > div { pointer-events:auto; margin:0 16px 16px; background:#323232; color:#fff; border-radius:999px; padding:8px 8px 8px 18px; display:flex; gap:10px; align-items:center; box-shadow:0 6px 24px rgba(0,0,0,.25); }
.savebar .btn.ghost { color:#fff; border-color:rgba(255,255,255,.35); }
.toast { position:fixed; bottom:84px; left:50%; transform:translateX(-50%); background:#323232; color:#fff; padding:10px 18px; border-radius:12px; z-index:10; max-width:90vw; }
.big { font-size:38px; font-weight:400; line-height:1; }
.kv { display:grid; grid-template-columns:repeat(auto-fill, minmax(170px, 1fr)); gap:12px; }
.kv > div { background:var(--card2); border-radius:14px; padding:12px; }
.kv .k { color:var(--ink2); font-size:13px; } .kv .v { font-size:19px; margin-top:4px; }
.advice { display:flex; gap:12px; align-items:flex-start; border-radius:16px; padding:14px; }
.advice.blue { background:var(--blue-soft); } .advice.sage { background:var(--sage-soft); } .advice.warn { background:var(--warn-soft); } .advice.bad { background:var(--bad-soft); }
.dev { display:grid; grid-template-columns:1fr auto; gap:12px 16px; align-items:center; }
.dev .lbl small { display:block; color:var(--ink2); font-size:13px; }
.range { display:flex; gap:6px; margin-bottom:12px; }
.chart { position:relative; }
.chart svg { display:block; width:100%; overflow:visible; }
.chart .tip { position:absolute; pointer-events:none; background:var(--card); border:1px solid var(--line); box-shadow:var(--shadow); border-radius:10px; padding:8px 10px; font-size:13px; white-space:nowrap; display:none; z-index:3; }
.chart .tip b { font-weight:600; }
.clegend { display:flex; gap:16px; flex-wrap:wrap; font-size:13px; color:var(--ink2); margin:4px 0 8px; }
.clegend span { display:inline-flex; align-items:center; gap:6px; }
.empty { color:var(--ink2); font-size:14px; padding:20px 0; text-align:center; }
table.data { width:100%; border-collapse:collapse; font-size:14px; }
table.data td, table.data th { padding:6px 4px; border-bottom:1px solid var(--line); text-align:left; }
table.data td.r, table.data th.r { text-align:right; }
@media (max-width: 640px) {
  .wrap { padding:6px 12px 90px; } .top { padding:10px 12px 4px; } .top h1 { font-size:22px; }
  .nav { order:3; width:100%; } .nav button { flex:1; padding:7px 6px; }
  .rows { grid-template-columns:1fr; gap:6px 0; } .rows > .lbl { margin-top:10px; }
  .grid { grid-template-columns:1fr; } .toggles { margin-left:0; }
}
.ovhero { color:#fff; }
.ovhero.ovm-arm { background:linear-gradient(135deg,#3d6fb6,#6aa0e0); }
.ovhero.ovm-away { background:linear-gradient(135deg,#283b6b,#4560a8); }
.ovhero.ovm-night { background:linear-gradient(135deg,#3b2f6b,#6a54b0); }
.ovhero.ovm-vacation { background:linear-gradient(135deg,#1f5f6b,#3a95a3); }
.ovh-shield { width:64px; height:64px; border-radius:50%; background:rgba(255,255,255,.18); display:flex; align-items:center; justify-content:center; flex:none; }
.ovh-v small { font-size:18px; opacity:.8; }
.ovpulse { animation:ovpulse 1.2s ease-in-out infinite alternate; } @keyframes ovpulse { from { filter:saturate(1); } to { filter:saturate(1.35) brightness(1.08); } }
@media (prefers-reduced-motion: reduce) { .ovpulse { animation:none; } }
.modes { display:grid; grid-template-columns:repeat(auto-fit,minmax(170px,1fr)); gap:12px; margin-top:14px; }
.modebtn { display:flex; flex-direction:column; align-items:flex-start; gap:2px; text-align:left; border:1px solid var(--line); background:var(--card); border-radius:var(--radius); padding:14px 16px; cursor:pointer; transition:transform .12s, box-shadow .12s, border-color .12s; }
.modebtn:hover { transform:translateY(-2px); box-shadow:0 6px 18px rgba(0,0,0,.08); border-color:var(--accent); }
.modebtn .mb-ico { width:42px; height:42px; border-radius:50%; display:flex; align-items:center; justify-content:center; margin-bottom:6px; }
.modebtn .mb-t { font-size:17px; font-weight:600; } .modebtn .mb-s { font-size:13px; color:var(--ink2); }
.mb-away .mb-ico { background:rgba(69,96,168,.14); color:#4560a8; } .mb-night .mb-ico { background:rgba(106,84,176,.14); color:#6a54b0; }
.mb-vacation .mb-ico { background:rgba(58,149,163,.15); color:#2f8794; } .mb-off .mb-ico { background:var(--sage-soft); color:var(--sage); }
.mb-sil .mb-ico { background:var(--warn-soft); color:var(--warn); }
.modebtn.big { grid-column:span 2; } .modebtn.big .mb-t { font-size:20px; } .modebtn.small { padding:10px 14px; } .modebtn.small .mb-ico { width:34px; height:34px; }
.ctl { margin-top:14px; } .row-btns { display:flex; gap:10px; justify-content:flex-end; margin-top:14px; flex-wrap:wrap; }
.padcard { max-width:360px; margin-left:auto; margin-right:auto; text-align:center; } .padhead { display:flex; align-items:center; justify-content:center; gap:8px; }
.paddots { font-size:26px; letter-spacing:10px; margin:14px 0 8px; color:var(--accent); } .padErr { margin-bottom:6px; }
.pad { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; } .padkey { height:56px; border-radius:16px; border:1px solid var(--line); background:var(--card2); font-size:22px; cursor:pointer; }
.padkey:hover { border-color:var(--accent); } .padkey:active { background:var(--soft); }
.ovtile.ovwarn { box-shadow:inset 0 0 0 2px rgba(255,166,0,.45); } .ovtile.ovbad { box-shadow:inset 0 0 0 2px rgba(219,68,55,.55); }
.ovlist { margin-top:8px; display:flex; flex-direction:column; gap:4px; } .ovsens { display:grid; grid-template-columns:22px 1fr auto; gap:6px; align-items:center; font-size:13.5px; }
.ovr-n { overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.dgchips { display:flex; flex-wrap:wrap; gap:6px; margin-top:10px; }
.people { display:flex; flex-wrap:wrap; gap:8px; margin-top:10px; } .person { display:inline-flex; align-items:center; gap:6px; font-size:14px; color:var(--ink2); }
.person i { width:9px; height:9px; border-radius:50%; background:var(--line); } .person.home { color:var(--ink); } .person.home i { background:var(--sage); }
.ovlock { display:flex; gap:10px; align-items:center; margin-top:10px; }
.logl { display:flex; flex-direction:column; } .logr { display:grid; grid-template-columns:32px 1fr auto; gap:10px; align-items:center; padding:7px 0; border-bottom:1px solid var(--line); }
.logr:last-child { border-bottom:none; } .logi { width:28px; height:28px; border-radius:50%; display:flex; align-items:center; justify-content:center; }
.logi.n-blue { background:var(--blue-soft); color:var(--blue); } .logi.n-warn { background:var(--warn-soft); color:var(--warn); } .logi.n-bad { background:var(--bad-soft); color:var(--bad); } .logi.n-sage { background:var(--sage-soft); color:var(--sage); }
.logr .sub { white-space:nowrap; } .morel { text-align:center; margin-top:10px; }
@media (max-width:640px) { .logr { grid-template-columns:32px 1fr; } .logr .sub { grid-column:2; } .modebtn.big { grid-column:auto; } }
.srow { display:grid; grid-template-columns:36px 1fr auto; gap:10px; align-items:center; padding:8px 0; border-bottom:1px solid var(--line); } .srow:last-child { border-bottom:none; }
.srow.dim, .sedit.dim { opacity:.55; } .sname { min-width:0; } .sname .sub { font-size:12.5px; }
.sico { width:32px; height:32px; border-radius:50%; display:flex; align-items:center; justify-content:center; background:var(--card2); color:var(--ink2); }
.sico.warn { background:var(--warn-soft); color:var(--warn); } .sico.bad { background:var(--bad-soft); color:var(--bad); } .sico.off { opacity:.5; }
.sstate { display:flex; flex-direction:column; align-items:flex-end; gap:3px; }
.tag { font-size:11.5px; color:var(--ink2); border:1px solid var(--line); border-radius:999px; padding:1px 8px; } .tag.armed { color:#4560a8; border-color:rgba(69,96,168,.4); }
.stbl { padding:4px 16px; } .sedit { display:grid; grid-template-columns:46px 1fr; gap:4px 12px; align-items:center; padding:10px 0; border-bottom:1px solid var(--line); }
.sedit:last-child { border-bottom:none; } .sopts { grid-column:2; display:flex; flex-wrap:wrap; gap:8px 14px; align-items:center; margin-top:4px; }
.mchips { display:inline-flex; gap:6px; flex-wrap:wrap; } .mchip { border:1px solid var(--line); background:var(--card); border-radius:999px; padding:4px 10px; cursor:pointer; font-size:13px; color:var(--ink2); display:inline-flex; gap:4px; align-items:center; }
.mchip.on { background:var(--accent); color:var(--accent-ink); border-color:var(--accent); }
label.mini { display:inline-flex; align-items:center; gap:6px; font-size:13.5px; cursor:pointer; } label.mini input { width:auto; }
.plat { font-weight:500; } .hchips { display:flex; flex-wrap:wrap; gap:4px; margin-top:4px; } .hchip { font-size:11.5px; padding:1px 7px; }
.hchips:empty { display:none; } .sninput { width:210px; } .picker { display:flex; flex-wrap:wrap; gap:8px; align-items:center; } .picker select { max-width:320px; }
.section .ic { vertical-align:-3px; } .stabs { margin-bottom:6px; } code { background:var(--card2); padding:1px 5px; border-radius:5px; font-size:12.5px; }
`;

class SmartAlarmPanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this.st = { view: "overview", filter: "all", ssearch: "" };
    try { this.st.stab = localStorage.getItem("smartalarm-stab") || "sensors"; } catch (e) { this.st.stab = "sensors"; }
    this.config = null; this.status = null; this.cand = null; this.sdraft = null; this.sensDraft = null; this.usersDraft = null;
    this.dirty = false; this.pad = null; this.result = null;
  }
  set hass(hass) {
    const first = !this._hass; this._hass = hass;
    this.classList.toggle("dark", !!(hass.themes && hass.themes.darkMode));
    if (first) this._init();
  }
  get hass() { return this._hass; }
  set narrow(v) { this._narrow = v; }

  async _init() {
    this.shadowRoot.innerHTML = `<style>${STYLE}</style><div id="root"><div class="wrap"><p class="greet">SmartAlarm wird geladen …</p></div></div>`;
    try {
      [this.config, this.status, this.cand] = await Promise.all([this.ws("smartalarm/config"), this.ws("smartalarm/status"), this.ws("smartalarm/candidates")]);
      this._unsub = await this.hass.connection.subscribeMessage((ev) => {
        this.status = ev.status; clearTimeout(this._lt); this._lt = setTimeout(() => this._live(), 120);
      }, { type: "smartalarm/subscribe" });
    } catch (e) {
      this.shadowRoot.getElementById("root").innerHTML = `<div class="wrap"><div class="card">SmartAlarm konnte nicht geladen werden: ${esc(e.message || e)}</div></div>`;
      return;
    }
    this._tick = setInterval(() => { const s = this.status; if (s && (s.until || s.grace_until)) this._live(); }, 1000);
    this.render();
  }
  disconnectedCallback() { if (this._unsub) { this._unsub(); this._unsub = null; this._hass = null; } clearInterval(this._tick); }
  ws(type, extra = {}) { return this.hass.callWS({ type, ...extra }); }
  get isAdmin() { return !!(this.hass.user && this.hass.user.is_admin); }
  name(eid) {
    const x = this.status && this.status.sensors.find((y) => y.entity_id === eid); if (x) return x.name;
    const s = this.hass.states[eid]; return (s && s.attributes.friendly_name) || eid;
  }
  toast(msg) { const t = document.createElement("div"); t.className = "toast"; t.textContent = msg; this.shadowRoot.appendChild(t); setTimeout(() => t.remove(), 3200); }
  greeting() { const h = new Date().getHours(); return h < 11 ? "Guten Morgen" : h < 18 ? "Guten Tag" : "Guten Abend"; }
  ml(m) { return (this.config.mode_label || {})[m] || m; }
  tl(t) { return (this.config.type_label || {})[t] || t; }
  healthOf(eid) {
    const x = this.status && this.status.sensors.find((y) => y.entity_id === eid); if (x && x.health) return x.health;
    const aux = (this.candOf(eid).aux) || {}; const h = {}; const st = (e) => (this.hass.states[e] || {}).state;
    if (aux.battery_pct && !isNaN(parseFloat(st(aux.battery_pct)))) h.battery_level = parseFloat(st(aux.battery_pct));
    if (aux.battery && st(aux.battery)) h.battery_low = st(aux.battery) === "on";
    if (aux.online && st(aux.online)) h.online = st(aux.online) === "on";
    if (aux.fault && st(aux.fault)) h.fault = st(aux.fault) === "on";
    if (aux.eol && st(aux.eol)) h.eol = st(aux.eol) === "on";
    return h;
  }
  healthChips(eid, full = false) {
    const h = this.healthOf(eid); const out = [];
    const min = (this.config.settings.battery_min || 15);
    if (h.battery_level != null) out.push([h.battery_level < min ? "warnb" : "ok", "battery", `${Math.round(h.battery_level)} %`]);
    else if (h.battery_low != null) out.push([h.battery_low ? "warnb" : "ok", "battery", h.battery_low ? "Batterie leer" : "Batterie OK"]);
    if (h.online === false) out.push(["warnb", "wifioff", "offline"]); else if (h.online && full) out.push(["ok", "check", "online"]);
    if (h.fault) out.push(["badb", "alert", "Störung"]); else if (h.fault === false && full) out.push(["ok", "check", "keine Störung"]);
    if (h.eol) out.push(["badb", "alert", "Lebensdauer abgelaufen"]);
    return out.map(([c, i, t]) => `<span class="badge hchip ${c}">${icon(i, 13)} ${esc(t)}</span>`).join("");
  }
  candOf(eid) { return ((this.cand && this.cand.sensors) || []).find((c) => c.entity_id === eid) || {}; }

  go(view) {
    if (this.dirty && !confirm("Deine Änderungen sind noch nicht gespeichert. Verwerfen?")) return;
    this.dirty = false; this.st.view = view; this.pad = null; this.result = null;
    if (view === "settings") this._startDraft();
    this.render(); window.scrollTo?.(0, 0);
  }
  _startDraft() {
    this.sdraft = clone(this.config.settings);
    const conf = Object.fromEntries(this.config.sensors.map((s) => [s.entity_id, s]));
    this.sensDraft = this.cand.sensors.map((c) => conf[c.entity_id] ? { ...conf[c.entity_id], on: true } : { ...this._defaultsFor(c), on: false });
    for (const s of this.config.sensors) if (!this.cand.sensors.some((c) => c.entity_id === s.entity_id)) this.sensDraft.push({ ...s, on: true, missing: true });
    this.usersDraft = clone(this.config.users);
  }
  _defaultsFor(c) {
    const d = this.config.type_defaults[c.type] || this.config.type_defaults.other;
    return { entity_id: c.entity_id, type: c.type, name: "", modes: [...(d ? d.modes : ["away", "vacation"])], delay: d ? d.delay : false, allow_open: d ? d.allow_open : true, enabled: true };
  }
  _ch(fn) { fn(); this.dirty = true; this.render(); }

  /* -------------------------------------------------------------- render */
  render() {
    if (!this.config) return;
    const root = this.shadowRoot.getElementById("root");
    const v = this.st.view;
    const body = v === "sensors" ? this._sensorsPage() : v === "log" ? this._logPage() : v === "settings" ? this._settings() : this._overview();
    const title = { overview: "SmartAlarm", sensors: "Sensoren", log: "Verlauf", settings: "Einstellungen" }[v];
    root.innerHTML = `
      <div class="top">
        <button class="iconbtn" data-act="menu" title="Menü">${icon("menu", 22)}</button>
        <h1>${esc(title)}</h1>
        <div class="nav">
          ${[["overview", "Übersicht"], ["sensors", "Sensoren"], ["log", "Verlauf"]].map(([k, l]) => `<button class="${v === k ? "on" : ""}" data-act="nav" data-view="${k}">${l}</button>`).join("")}
          ${this.isAdmin ? `<button class="${v === "settings" ? "on" : ""}" data-act="nav" data-view="settings">Einstellungen</button>` : ""}
        </div>
      </div>
      <div class="wrap">${body}</div>
      ${v === "settings" && this.dirty ? `<div class="savebar"><div><span>Änderungen noch nicht gespeichert</span>
        <button class="btn ghost" data-act="discard">Verwerfen</button><button class="btn" data-act="save">Speichern</button></div></div>` : ""}`;
    this._bind(root);
  }
  _live() {
    if (!this.config) return;
    const root = this.shadowRoot.getElementById("root");
    const act = this.shadowRoot.activeElement;
    const id = { overview: "#ov-live", sensors: "#sens-live", log: "#log-live", settings: "#set-live" }[this.st.view];
    const g = root.querySelector(id);
    if (!g || (act && g.contains(act) && ["INPUT", "SELECT", "TEXTAREA"].includes(act.tagName))) return;
    const fn = { overview: () => this._ovLive(), sensors: () => this._sensLive(), log: () => this._logLive(), settings: () => this._setLive() }[this.st.view];
    g.innerHTML = fn(); this._bind(g);
  }
  _bind(root) {
    root.querySelectorAll("[data-act]").forEach((el) => {
      const ev = el.dataset.act === "sq" ? "input" : el.tagName === "INPUT" || el.tagName === "SELECT" ? "change" : "click";
      el.addEventListener(ev, (e) => { e.stopPropagation(); this._action(el.dataset.act, el, e); });
    });
  }

  /* -------------------------------------------------------------- overview */
  _overview() { return `<div id="ov-live">${this._ovLive()}</div>`; }

  _hero() {
    const s = this.status; const open = s.sensors.filter((x) => ["door", "window"].includes(x.type) && x.state === "on");
    const home = s.persons.filter((p) => p.home).length;
    let cls = "ovm-ok", mood = "Unscharf – alles ruhig", meta = "", shield = "shieldoff";
    if (s.state === "disarmed") {
      if (open.length) mood = `Unscharf – ${open.length === 1 ? `${open[0].name} offen` : `${open.length} Türen/Fenster offen`}`;
      meta = s.since ? `Seit ${when(s.since)}${s.by ? ` · ${s.by}` : ""}` : "";
    } else if (s.state === "arming") {
      cls = "ovm-arm"; shield = "clock"; mood = `${this.ml(s.mode)} – scharf in ${secsLeft(s.until)} s`; meta = "Bitte jetzt das Haus verlassen";
    } else if (s.state === "armed") {
      cls = `ovm-${s.mode}`; shield = "shieldok"; mood = `Scharf – ${this.ml(s.mode)}`;
      meta = `Seit ${when(s.since)}${s.by ? ` · ${s.by}` : ""}${s.grace_until ? ` · Heimkehr: Eingangstür noch ${Math.ceil(secsLeft(s.grace_until) / 60)} min frei` : ""}`;
    } else if (s.state === "pending") {
      cls = "ovm-warn ovpulse"; shield = "clock"; mood = `${s.triggered_name || "Sensor"} – Alarm in ${secsLeft(s.until)} s`; meta = "Eingangsverzögerung: jetzt unscharf schalten";
    } else if (s.state === "triggered") {
      cls = "ovm-bad ovpulse"; shield = "siren"; mood = `ALARM – ${s.triggered_name || "ausgelöst"}`; meta = `Modus ${this.ml(s.mode)}${s.sirens_on ? " · Sirene läuft" : ""}`;
    }
    if (s.dangers.length) {
      cls = "ovm-bad ovpulse"; shield = s.dangers[0].type === "water" ? "water" : s.dangers[0].type === "co" ? "co" : "smoke";
      mood = `${({ smoke: "Rauch", heat: "Hitze", co: "Kohlenmonoxid", water: "Wasser" })[s.dangers[0].type] || "Gefahr"}: ${s.dangers[0].name}`;
      meta = s.dangers.length > 1 ? `und ${s.dangers.length - 1} weitere Melder` : `seit ${hhmm(s.dangers[0].since)} Uhr`;
    }
    const lock = s.locks[0];
    const lockTxt = !lock ? null : lock.state === "locked" ? "zu" : lock.state === "unlocked" ? "offen" : lock.state === "open" ? "offen" : lock.state === "unavailable" ? "–" : lock.state;
    return `<div class="card ovhero ${cls}">
      <div class="ovh-shield">${icon(shield, 44)}</div>
      <div class="ovh-l"><div class="ovh-greet">${this.greeting()}!</div><div class="ovh-mood">${esc(mood)}</div><div class="ovh-meta">${esc(meta)}</div></div>
      <div class="ovh-r">
        <div><div class="ovh-k">Zu Hause</div><div class="ovh-v">${home}<small>/${s.persons.length}</small></div></div>
        <div><div class="ovh-k">Offen</div><div class="ovh-v">${open.length}</div></div>
        ${lock ? `<div><div class="ovh-k">Haustür</div><div class="ovh-v">${icon(lock.state === "locked" ? "lock" : "unlock", 22)}${esc(lockTxt)}</div></div>` : ""}
      </div></div>`;
  }

  _controls() {
    const s = this.status;
    if (this.pad) return this._padCard();
    if (this.result && !this.result.ok) {
      const names = this.result.blocking.map((e) => esc(this.name(e))).join(", ");
      return `<div class="card ctl"><div class="advice warn">${icon("alert", 22)}<div><b>${this.ml(this.result.mode)} geht gerade nicht</b><div class="sub">${names} ${this.result.blocking.length > 1 ? "sind" : "ist"} offen. Schließen oder für dieses Mal ignorieren.</div></div></div>
        <div class="row-btns"><button class="btn ghost" data-act="resclose">Abbrechen</button><button class="btn" data-act="arm" data-mode="${this.result.mode}" data-force="1">Trotzdem scharf schalten</button></div></div>`;
    }
    const enabled = this.config.modes.filter((m) => (this.config.settings.modes[m] || {}).enabled !== false);
    if (s.state === "disarmed") {
      return `<div class="modes">${enabled.map((m) => { const c = s.arm_check[m] || {};
        return `<button class="modebtn mb-${m}" data-act="arm" data-mode="${m}">
          <span class="mb-ico">${icon(MODE_ICON[m], 26)}</span><span class="mb-t">${this.ml(m)}</span>
          <span class="mb-s">${c.ok === false ? `<span class="warnc">${c.blocking.length} offen</span>` : c.bypass && c.bypass.length ? `${c.bypass.length} offen – wird ignoriert` : MODE_SUB[m]}</span></button>`; }).join("")}</div>`;
    }
    const busy = ["pending", "triggered"].includes(s.state);
    return `<div class="modes">
      <button class="modebtn mb-off ${busy ? "big" : ""}" data-act="disarm"><span class="mb-ico">${icon("shieldoff", 26)}</span><span class="mb-t">Unscharf schalten</span>
        <span class="mb-s">${s.code_disarm ? "mit Code" : busy ? "Alarm beenden" : `${this.ml(s.mode)} beenden`}</span></button>
      ${s.sirens_on ? `<button class="modebtn mb-sil" data-act="silence"><span class="mb-ico">${icon("belloff", 26)}</span><span class="mb-t">Sirene aus</span><span class="mb-s">Alarm bleibt bestehen</span></button>` : ""}
      ${s.state === "armed" ? enabled.filter((m) => m !== s.mode).map((m) => `<button class="modebtn mb-${m} small" data-act="arm" data-mode="${m}"><span class="mb-ico">${icon(MODE_ICON[m], 22)}</span><span class="mb-t">${this.ml(m)}</span><span class="mb-s">umschalten</span></button>`).join("") : ""}
    </div>`;
  }

  _padCard() {
    const p = this.pad; const dots = "●".repeat(p.code.length) + "○".repeat(Math.max(0, 4 - p.code.length));
    const keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "⌫"];
    return `<div class="card ctl padcard"><div class="padhead">${icon("key", 20)} <b>${p.action === "disarm" ? "Code zum Unscharfschalten" : `Code für ${this.ml(p.mode)}`}</b></div>
      <div class="paddots">${dots}</div>${p.error ? `<div class="badc padErr">${esc(p.error)}</div>` : ""}
      <div class="pad">${keys.map((k) => `<button class="padkey" data-act="padkey" data-k="${k}">${k}</button>`).join("")}</div>
      <div class="row-btns"><button class="btn ghost" data-act="padcancel">Abbrechen</button><button class="btn" data-act="padok" ${p.code.length < 4 ? "disabled" : ""}>OK</button></div></div>`;
  }

  _notes() {
    const s = this.status; const out = [];
    for (const d of s.dangers) out.push(["bad", d.type === "water" ? "water" : d.type === "co" ? "co" : "smoke", `${d.name}: ${({ smoke: "Rauch", heat: "Hitze", co: "Kohlenmonoxid", water: "Wasser" })[d.type]}!`, `Seit ${hhmm(d.since)} Uhr – bitte sofort nachsehen.`]);
    if (s.state === "triggered") out.push(["bad", "siren", `Einbruchsalarm: ${s.triggered_name}`, "Alle sind benachrichtigt. Unscharf schalten beendet den Alarm."]);
    const lock = s.locks.find((l) => l.state !== "locked" && l.state !== "unavailable");
    if (lock && s.state !== "disarmed" && s.mode !== "night") out.push(["warn", "unlock", `${lock.name} ist nicht versperrt`, "Die Alarmanlage ist scharf, die Tür aber nur zugezogen."]);
    if (s.state === "disarmed") {
      const blocked = this.config.modes.filter((m) => s.arm_check[m] && !s.arm_check[m].ok);
      const ids = [...new Set(blocked.flatMap((m) => s.arm_check[m].blocking))];
      if (ids.length) out.push(["warn", "door", `${ids.map((e) => this.name(e)).join(", ")} ${ids.length > 1 ? "sind" : "ist"} offen`, `Muss zu sein für: ${blocked.map((m) => this.ml(m)).join(", ")}.`]);
      if (s.away_since && this.config.settings.auto_arm) out.push(["blue", "walk", "Niemand zu Hause", `SmartAlarm schaltet ${this.config.settings.auto_arm_minutes} Minuten nach dem Gehen automatisch scharf.`]);
    }
    if (s.bypassed.length && s.state !== "disarmed") out.push(["blue", "window", `Ignoriert: ${s.bypassed.map((e) => this.name(e)).join(", ")}`, "War beim Scharfschalten offen – wird erst nach dem Unscharfschalten wieder überwacht."]);
    const PD = { battery: ["warn", "battery", "Bitte bald die Batterie tauschen."], offline: ["warn", "wifioff", "Bitte prüfen – solange kann dieser Melder keinen Alarm auslösen."],
      fault: ["bad", "alert", "Der Melder meldet selbst einen Fehler – bitte prüfen (X-Sense-App)."], eol: ["bad", "alert", "Die Lebensdauer des Melders ist abgelaufen – bitte austauschen."] };
    for (const p of s.problems) { const [c, i, d] = PD[p.kind] || PD.offline; out.push([c, i, p.text, d]); }
    if (!out.length) return "";
    return `<div class="section">Hinweise</div><div class="notes">${out.map(([c, i, t, d]) => `<div class="note n-${c}"><div class="ico">${icon(i, 18)}</div><div><div class="t">${esc(t)}</div><div class="d">${esc(d)}</div></div></div>`).join("")}</div>`;
  }

  _tiles() {
    const s = this.status; const by = (types) => s.sensors.filter((x) => types.includes(x.type) && x.enabled);
    const dw = by(["door", "window", "vibration"]); const openDw = dw.filter((x) => x.state === "on");
    const mv = by(["motion", "presence"]); const act = mv.filter((x) => x.state === "on");
    const dg = by(["smoke", "heat", "co", "water"]); const dgOn = dg.filter((x) => x.state === "on"); const dgOff = dg.filter((x) => ["unavailable", "unknown"].includes(x.state));
    const lastMove = mv.filter((x) => x.changed).sort((a, b) => b.changed.localeCompare(a.changed))[0];
    const row = (x) => `<div class="ovsens"><span class="${x.state === "on" ? "warnc" : "sub"}">${icon(x.type, 16)}</span><span class="ovr-n">${esc(x.name)}</span><span class="${x.state === "on" ? "warnc" : "sub"}">${(STATE_WORD[x.type] || STATE_WORD.other)[x.state === "on" ? 1 : 0]}</span></div>`;
    const tiles = [];
    tiles.push(`<div class="card ovtile ${openDw.length ? "ovwarn" : ""}" data-act="nav" data-view="sensors" data-filter="door"><div class="ovt-h">${icon("door", 18)} Türen & Fenster <span class="ovt-go">›</span></div>
      <div class="ovbig">${openDw.length ? `${openDw.length} offen` : "Alles zu"}</div><div class="sub">${dw.length} Kontakte & Erschütterungssensoren</div>
      <div class="ovlist">${(openDw.length ? openDw : []).slice(0, 5).map(row).join("")}</div></div>`);
    tiles.push(`<div class="card ovtile" data-act="nav" data-view="sensors" data-filter="motion"><div class="ovt-h">${icon("motion", 18)} Bewegung & Präsenz <span class="ovt-go">›</span></div>
      <div class="ovbig">${act.length ? `${act.length} aktiv` : "Ruhig"}</div><div class="sub">${lastMove ? `Zuletzt: ${esc(lastMove.name)}, ${ago(lastMove.changed)}` : `${mv.length} Melder`}</div>
      <div class="ovlist">${act.slice(0, 5).map(row).join("")}</div></div>`);
    tiles.push(`<div class="card ovtile ${dgOn.length ? "ovbad" : ""}" data-act="nav" data-view="sensors" data-filter="smoke"><div class="ovt-h">${icon("smoke", 18)} Rauch, Hitze, CO & Wasser <span class="ovt-go">›</span></div>
      <div class="ovbig ${dgOn.length ? "badc" : ""}">${dgOn.length ? "ALARM" : dgOff.length ? `${dgOff.length} offline` : "Alles OK"}</div>
      <div class="sub">${dg.length} Melder · rund um die Uhr überwacht</div>
      <div class="dgchips">${["smoke", "heat", "co", "water"].map((t) => { const n = dg.filter((x) => x.type === t); return n.length ? `<span class="badge ${n.some((x) => x.state === "on") ? "badb" : "ok"}">${icon(t, 14)} ${n.length} ${this.tl(t)}</span>` : ""; }).join("")}</div></div>`);
    tiles.push(`<div class="card ovtile" data-act="nav" data-view="settings" data-stab="auto"><div class="ovt-h">${icon("person", 18)} Anwesenheit <span class="ovt-go">›</span></div>
      <div class="ovbig">${s.persons.filter((p) => p.home).length ? `${s.persons.filter((p) => p.home).length} zu Hause` : "Niemand da"}</div>
      <div class="people">${s.persons.map((p) => `<span class="person ${p.home ? "home" : ""}"><i></i>${esc(p.name)}</span>`).join("")}</div></div>`);
    if (s.locks.length) tiles.push(`<div class="card ovtile" data-act="nav" data-view="settings" data-stab="alarm"><div class="ovt-h">${icon("lock", 18)} Schlösser <span class="ovt-go">›</span></div>
      ${s.locks.map((l) => `<div class="ovlock"><span class="${l.state === "locked" ? "ok" : "warnc"}">${icon(l.state === "locked" ? "lock" : "unlock", 22)}</span><div><b>${esc(l.name)}</b><div class="sub">${({ locked: "Versperrt", unlocked: "Nicht versperrt", open: "Offen", locking: "Sperrt …", unlocking: "Entsperrt …", jammed: "Blockiert!" })[l.state] || l.state}</div></div></div>`).join("")}</div>`);
    return `<div class="ovgrid">${tiles.join("")}</div>`;
  }

  _logRows(log) {
    if (!log.length) return `<div class="empty">Noch keine Ereignisse.</div>`;
    return `<div class="logl">${log.map((l) => { const [i, c] = LOG_ICON[l.kind] || ["other", "blue"];
      return `<div class="logr"><span class="logi n-${c}">${icon(i, 16)}</span><span class="logt">${esc(l.text)}</span><span class="sub">${when(l.at)}</span></div>`; }).join("")}</div>`;
  }

  _ovLive() {
    return `${this._hero()}${this._controls()}${this._notes()}${this._tiles()}
      <div class="section">Zuletzt</div><div class="card">${this._logRows(this.status.log.slice(0, 8))}
      ${this.status.log.length > 8 ? `<div class="morel"><button class="btn ghost" data-act="nav" data-view="log">Ganzer Verlauf</button></div>` : ""}</div>`;
  }

  /* -------------------------------------------------------------- sensors */
  _sensorsPage() {
    const f = this.st.filter;
    const groups = [["all", "Alle"], ["door", "Türen & Fenster"], ["motion", "Bewegung"], ["smoke", "Rauch, CO & Wasser"]];
    return `<div class="tabs">${groups.map(([k, l]) => `<button class="${f === k ? "on" : ""}" data-act="filter" data-f="${k}">${l}</button>`).join("")}</div><div id="sens-live">${this._sensLive()}</div>`;
  }
  _sensLive() {
    const s = this.status; const f = this.st.filter;
    const fl = { door: ["door", "window", "vibration", "tamper"], motion: ["motion", "presence"], smoke: ["smoke", "heat", "co", "water"] }[f];
    const list = s.sensors.filter((x) => !fl || fl.includes(x.type));
    if (!list.length) return `<div class="empty">Keine Sensoren${this.isAdmin ? " – unter Einstellungen → Sensoren auswählen." : "."}</div>`;
    const byArea = {};
    for (const x of list) { const a = x.area || this.candOf(x.entity_id).area || "Ohne Bereich"; (byArea[a] = byArea[a] || []).push(x); }
    return `<div class="grid">${Object.keys(byArea).sort((a, b) => a === "Ohne Bereich" ? 1 : b === "Ohne Bereich" ? -1 : a.localeCompare(b)).map((a) => `<div class="card">
      <div class="h2">${esc(a)}</div>${byArea[a].map((x) => {
        const off = ["unavailable", "unknown"].includes(x.state); const on = x.state === "on";
        const danger = ["smoke", "heat", "co", "water"].includes(x.type);
        const word = off ? "offline" : (STATE_WORD[x.type] || STATE_WORD.other)[on ? 1 : 0];
        const c = this.candOf(x.entity_id);
        return `<div class="srow ${x.enabled ? "" : "dim"}"><span class="sico ${on ? (danger ? "bad" : "warn") : off ? "off" : ""}">${icon(x.type, 18)}</span>
          <div class="sname">${esc(x.name)}<div class="sub">${this.tl(x.type)}${c.platform ? ` · ${c.platform === "mqtt" ? "MQTT" : c.platform === "xsense" ? "X-Sense Cloud" : esc(c.platform)}` : ""}${x.changed ? ` · ${ago(x.changed)}` : ""}</div><div class="hchips">${this.healthChips(x.entity_id)}</div></div>
          <div class="sstate"><span class="badge ${off ? "warnb" : on ? (danger ? "badb" : "warnb") : "ok"}">${esc(word)}</span>
          ${danger ? `<span class="tag">24/7</span>` : x.bypassed ? `<span class="tag">ignoriert</span>` : x.armed ? `<span class="tag armed">scharf</span>` : ""}</div></div>`; }).join("")}</div>`).join("")}</div>`;
  }

  /* -------------------------------------------------------------- log */
  _logPage() { return `<div id="log-live">${this._logLive()}</div>`; }
  _logLive() { return `<div class="card">${this._logRows(this.status.log)}</div><p class="hint">Die letzten Ereignisse; der komplette Verlauf (300 Einträge) steckt im Diagnose-Download.</p>`; }

  /* -------------------------------------------------------------- settings */
  _settings() {
    const t = this.st.stab;
    return `<div class="stabs"><div class="tabs">${SETTINGS_TABS.map(([k, l, i]) => `<button class="${t === k ? "on" : ""}" data-act="stab" data-t="${k}">${icon(i, 16)} ${l}</button>`).join("")}</div></div>
      <div id="set-live">${this._setLive()}</div>`;
  }
  _setLive() {
    const t = this.st.stab;
    return { sensors: () => this._sSensors(), modes: () => this._sModes(), users: () => this._sUsers(), auto: () => this._sAuto(),
      alarm: () => this._sAlarm(), danger: () => this._sDanger(), notify: () => this._sNotify() }[t]?.() || "";
  }
  tg(key, label, sub = "", path = null) {
    const val = path ? path.reduce((o, k) => o && o[k], this.sdraft) : this.sdraft[key];
    return `<div class="lbl">${label}${sub ? `<small>${sub}</small>` : ""}</div>
      <label class="switch"><input type="checkbox" data-act="set" data-key="${key}" ${path ? `data-path="${path.join(".")}"` : ""} ${val ? "checked" : ""}><span></span></label>`;
  }
  nm(key, label, sub, unit, min = 0, max = 3600, path = null) {
    const val = path ? path.reduce((o, k) => o && o[k], this.sdraft) : this.sdraft[key];
    return `<div class="lbl">${label}${sub ? `<small>${sub}</small>` : ""}</div>
      <div><input type="number" min="${min}" max="${max}" value="${val ?? ""}" data-act="set" data-key="${key}" data-num="1" ${path ? `data-path="${path.join(".")}"` : ""}> <span class="sub">${unit}</span></div>`;
  }
  picker(key, opts, placeholder, single = false) {
    const cur = single ? (this.sdraft[key] ? [this.sdraft[key]] : []) : (this.sdraft[key] || []);
    const nm = (e) => { const o = opts.find((x) => x.entity_id === e); return o ? o.name : this.name(e); };
    const free = opts.filter((o) => !cur.includes(o.entity_id));
    return `<div class="picker">${cur.map((e) => `<span class="chip">${esc(nm(e))}<button class="x" data-act="pickdel" data-key="${key}" data-e="${esc(e)}" ${single ? 'data-single="1"' : ""}>×</button></span>`).join("")}
      ${single && cur.length ? "" : `<select data-act="pickadd" data-key="${key}" ${single ? 'data-single="1"' : ""}><option value="">${esc(placeholder)}</option>${free.map((o) => `<option value="${esc(o.entity_id)}">${esc(o.name)}${o.platform === "xsense" ? " (X-Sense)" : ""}</option>`).join("")}</select>`}</div>`;
  }

  _sSensors() {
    const q = (this.st.ssearch || "").toLowerCase();
    const rows = this.sensDraft.filter((d) => { const c = this.candOf(d.entity_id); return !q || `${d.entity_id} ${c.name || ""} ${c.area || ""} ${d.name || ""}`.toLowerCase().includes(q); });
    const order = this.config.types;
    rows.sort((a, b) => order.indexOf(a.type) - order.indexOf(b.type) || (this.candOf(a.entity_id).area || "~").localeCompare(this.candOf(b.entity_id).area || "~"));
    const n = this.sensDraft.filter((d) => d.on).length; const dups = this.sensDraft.filter((d) => d.on && this.candOf(d.entity_id).duplicate).length;
    const groups = {}; for (const r of rows) (groups[r.type] = groups[r.type] || []).push(r);
    return `<div class="card"><div class="h2">Sensoren für SmartAlarm</div>
      <p class="sub">${n} von ${this.sensDraft.length} gefundenen Sensoren sind ausgewählt. X-Sense-Melder kommen bevorzugt über MQTT; dieselben Melder aus der X-Sense-Cloud sind als <span class="badge warnb">doppelt</span> markiert und nicht ausgewählt.
      Rauch-, Hitze-, CO- und Wassermelder sind immer scharf; bei allen anderen legst du fest, in welchen Modi sie zählen.</p>
      ${dups ? `<div class="advice warn">${icon("alert", 20)}<div>${dups} doppelte X-Sense-Sensoren sind ausgewählt – ein Ereignis käme dann zweimal.</div></div>` : ""}
      <div class="ssearch">${icon("search", 16)}<input placeholder="Suchen: Name, Raum …" value="${esc(this.st.ssearch || "")}" data-act="sq"></div></div>
      ${Object.keys(groups).map((t) => `<div class="section">${icon(t, 18)} ${this.tl(t)}</div><div class="card stbl">${groups[t].map((d) => this._sensorRow(d)).join("")}</div>`).join("")}`;
  }
  _sensorRow(d) {
    const c = this.candOf(d.entity_id); const i = this.sensDraft.indexOf(d);
    const danger = ["smoke", "heat", "co", "water"].includes(d.type);
    const plat = c.platform === "mqtt" ? "MQTT" : c.platform === "xsense" ? "X-Sense Cloud" : c.platform || (d.missing ? "fehlt" : "");
    return `<div class="sedit ${d.on ? "" : "dim"}">
      <label class="switch"><input type="checkbox" data-act="sens" data-i="${i}" data-f="on" ${d.on ? "checked" : ""}><span></span></label>
      <div class="sname">${esc(d.name || c.auto_name || c.name || this.name(d.entity_id))}
        <div class="sub">${esc(c.area || "ohne Bereich")} · <span class="plat">${esc(plat)}</span>${c.duplicate ? ` <span class="badge warnb">doppelt</span>` : ""}${d.missing ? ` <span class="badge badb">nicht gefunden</span>` : ""}
          ${c.device_name && (c.auto_name || "") !== c.device_name ? ` · <span title="${esc(c.entity_id)}">${esc(c.device_name)}</span>` : ""}</div>
        <div class="hchips">${this.healthChips(d.entity_id, true)}</div></div>
      ${d.on ? `<div class="sopts">
        <input class="sninput" placeholder="${esc(c.auto_name || c.name || "Name")}" value="${esc(d.name || "")}" data-act="sens" data-i="${i}" data-f="name" title="Eigener Name (leer = automatisch)">
        <select data-act="sens" data-i="${i}" data-f="type">${this.config.types.map((t) => `<option value="${t}" ${t === d.type ? "selected" : ""}>${this.tl(t)}</option>`).join("")}</select>
        ${danger ? `<span class="tag">immer scharf</span>` : `<span class="mchips">${this.config.modes.map((m) => `<button class="mchip ${d.modes.includes(m) ? "on" : ""}" data-act="sensmode" data-i="${i}" data-m="${m}" title="${this.ml(m)}">${icon(MODE_ICON[m], 14)} ${this.ml(m)}</button>`).join("")}</span>
        <label class="mini" title="Beim Öffnen läuft die Eingangsverzögerung (z. B. Haustür)"><input type="checkbox" data-act="sens" data-i="${i}" data-f="delay" ${d.delay ? "checked" : ""}> Eingangsverzögerung</label>
        <label class="mini" title="Darf beim Scharfschalten offen sein und wird dann ignoriert"><input type="checkbox" data-act="sens" data-i="${i}" data-f="allow_open" ${d.allow_open ? "checked" : ""}> darf offen sein</label>`}
      </div>` : ""}</div>`;
  }

  _sModes() {
    return `<div class="grid">${this.config.modes.map((m) => `<div class="card"><div class="therm-head">${icon(MODE_ICON[m], 22)}<span class="n">${this.ml(m)}</span>
        <label class="switch"><input type="checkbox" data-act="set" data-key="modes" data-path="modes.${m}.enabled" ${this.sdraft.modes[m].enabled !== false ? "checked" : ""}><span></span></label></div>
      <p class="sub">${({ away: "Alle Sensoren, die für „Abwesend“ markiert sind – auch Bewegungsmelder.", night: "Türen, Fenster und Erschütterung; Bewegungsmelder nur, wenn du sie bei den Sensoren für „Nacht“ markierst (z. B. Keller, EG).", vacation: "Wie Abwesend. Wird automatisch gewählt, wenn beim Gehen der Urlaubs-Schalter an ist." })[m]}</p>
      <div class="rows">${this.nm("modes", "Ausgangsverzögerung", "Zeit zum Verlassen des Hauses", "s", 0, 600, ["modes", m, "exit_delay"])}
        ${this.nm("modes", "Eingangsverzögerung", "Zeit zum Unscharfschalten nach dem Öffnen der Haustür", "s", 0, 600, ["modes", m, "entry_delay"])}
        ${this.nm("modes", "Alarmdauer", "So lange laufen Sirene und Licht", "s", 0, 3600, ["modes", m, "trigger_time"])}</div></div>`).join("")}</div>
      <div class="card" style="margin-top:16px"><div class="rows">${this.tg("disarm_after_trigger", "Nach der Alarmdauer unscharf", "Sonst schaltet SmartAlarm wieder scharf – der auslösende Sensor wird dann ignoriert, bis du unscharf schaltest.")}</div></div>`;
  }

  _sUsers() {
    return `<div class="card"><div class="h2">Benutzer & Codes</div>
      <p class="sub">Codes gelten im Panel, in der Alarm-Karte von Home Assistant und für das X-Sense-Keypad. Gespeichert wird nur ein Prüfwert, nicht der Code selbst.</p>
      ${this.usersDraft.map((u, i) => `<div class="therm"><div class="therm-head">${icon("person", 20)}<input value="${esc(u.name)}" data-act="user" data-i="${i}" data-f="name" style="flex:1">
        <button class="iconbtn" data-act="userdel" data-i="${i}" title="Löschen">${icon("trash", 18)}</button></div>
        <div class="checks"><span>${u.has_code && !u.code ? `<span class="badge ok">${icon("check", 14)} Code gesetzt</span>` : ""}</span>
          <input type="password" inputmode="numeric" placeholder="${u.has_code ? "Neuer Code (leer = bleibt)" : "Code, mind. 4 Ziffern"}" value="${esc(u.code || "")}" data-act="user" data-i="${i}" data-f="code" style="width:200px">
          <label class="mini"><input type="checkbox" data-act="user" data-i="${i}" data-f="can_arm" ${u.can_arm !== false ? "checked" : ""}> darf scharf schalten</label>
          <label class="mini"><input type="checkbox" data-act="user" data-i="${i}" data-f="can_disarm" ${u.can_disarm !== false ? "checked" : ""}> darf unscharf schalten</label></div></div>`).join("")}
      <button class="btn ghost" data-act="useradd" style="margin-top:12px">${icon("plus", 16)} Benutzer hinzufügen</button></div>
      <div class="card" style="margin-top:16px"><div class="rows">
        ${this.tg("code_disarm_required", "Code zum Unscharfschalten", "Im Panel und in der Alarm-Karte (nicht für Automatik und Push-Knopf)")}
        ${this.tg("code_arm_required", "Code zum Scharfschalten")}
        ${this.tg("keypad_trust_xsense", "X-Sense-Keypad: jeden gültigen Code annehmen", "Das Keypad schickt nur Codes, die in der X-Sense-App angelegt sind. Aus = nur Codes, die auch hier eingetragen sind.")}
        <div class="lbl">Keypad-Taste „Home“<small>Welcher Modus beim Drücken von Home am Keypad</small></div>
        <select data-act="set" data-key="keypad_home_mode">${this.config.modes.map((m) => `<option value="${m}" ${this.sdraft.keypad_home_mode === m ? "selected" : ""}>${this.ml(m)}</option>`).join("")}</select></div>
        <p class="hint">Das Keypad kommt über die X-Sense-Cloud-Integration (Ereignis <code>xsense_keypad_code</code>) – über MQTT meldet X-Sense keine Keypad-Eingaben.</p></div>`;
  }

  _sAuto() {
    const o = this.cand.options;
    return `<div class="card"><div class="h2">Anwesenheit</div><div class="rows">
      <div class="lbl">Personen<small>Leer = alle Personen in Home Assistant</small></div>${this.picker("persons", o.persons, "Person hinzufügen …")}
      ${this.tg("auto_arm", "Scharf, wenn alle weg sind", "Offene Fenster werden dabei ignoriert und in der Push genannt")}
      ${this.nm("auto_arm_minutes", "Wartezeit", "Erst wenn so lange niemand zu Hause ist", "min", 0, 120)}
      <div class="lbl">Urlaubs-Schalter<small>Ist er an, wird „Urlaub“ statt „Abwesend“ scharf geschaltet (z. B. euer Helfer „Urlaub“ aus SmartHeat)</small></div>${this.picker("vacation_entity", o.vacation, "Schalter wählen …", true)}
      ${this.tg("auto_disarm", "Unscharf beim Heimkommen", "Sobald eine Person die Home-Zone erreicht")}
      <div class="lbl">… in diesen Modi</div><div class="mchips">${["away", "vacation"].map((m) => `<button class="mchip ${(this.sdraft.auto_disarm_modes || []).includes(m) ? "on" : ""}" data-act="listtoggle" data-key="auto_disarm_modes" data-v="${m}">${icon(MODE_ICON[m], 14)} ${this.ml(m)}</button>`).join("")}</div>
      ${this.nm("night_arrival_grace", "Nacht: Heimkehrer-Fenster", "Kommt jemand nachts heim, bleibt der Nachtmodus an – Türen mit Eingangsverzögerung sind so lange frei", "min", 0, 60)}
      </div></div>`;
  }

  _sAlarm() {
    const o = this.cand.options;
    return `<div class="card"><div class="h2">${icon("siren", 20)} Sirenen</div>
      <p class="sub">Die X-Sense-Basisstation (SBS50) schlägt über „SOS“ Alarm – sie kommt aus der X-Sense-Cloud-Integration. Außerdem gehen Sirenen, Schalter und die X-Sense-Feuerübung.</p>
      ${this.picker("sirens", o.sirens, "Sirene hinzufügen …")}</div>
      <div class="card" style="margin-top:16px"><div class="h2">${icon("bulb", 20)} Licht</div><p class="sub">Geht bei Alarm an.</p>${this.picker("lights", o.lights, "Licht hinzufügen …")}
      <div class="rows" style="margin-top:12px">${this.tg("lights_restore", "Danach wieder ausschalten", "Beim Unscharfschalten gehen nur die Lichter aus, die vorher aus waren")}</div></div>
      <div class="card" style="margin-top:16px"><div class="h2">${icon("lock", 20)} Schlösser</div><p class="sub">Werden bei Einbruchsalarm versperrt (Nuki). Bei Rauch oder CO nie.</p>${this.picker("locks", o.locks, "Schloss hinzufügen …")}
      <div class="rows" style="margin-top:12px">${this.tg("lock_on_arm", "Beim Scharfschalten versperren", "Abwesend und Urlaub")}</div></div>
      <div class="card" style="margin-top:16px"><div class="h2">${icon("bolt", 20)} Eigene Skripte</div><p class="sub">Laufen bei Alarm mit den Variablen <code>event</code>, <code>sensor</code>, <code>name</code>, <code>mode</code>.</p>${this.picker("scripts", o.scripts, "Skript hinzufügen …")}</div>`;
  }

  _sDanger() {
    const o = this.cand.options;
    return `<div class="card"><div class="h2">Rauch, Hitze, Kohlenmonoxid & Wasser</div>
      <p class="sub">Diese Melder sind immer scharf – auch unscharf geschaltet. Es kommt sofort eine kritische Push an alle (auch im Nicht-stören-Modus). Die X-Sense-Melder piepen selbst und sind untereinander verbunden.</p>
      <div class="rows">${this.tg("danger_lights", "Licht an bei Rauch, Hitze oder CO", "Die Lichter von „Bei Alarm“ – damit man nachts den Weg findet")}
      ${this.tg("danger_sirens", "Auch die Sirenen", "Zusätzlich zu den Meldern selbst")}
      ${this.tg("danger_unlock", "Haustür entsperren bei Rauch, Hitze oder CO", "Fluchtweg und Zugang für die Feuerwehr. Achtung: Die Tür ist dann offen.")}
      <div class="lbl">Wasser-Absperrventil<small>Wird bei Wasseralarm geschlossen</small></div>${this.picker("water_valve", o.valves, "Ventil oder Schalter wählen …", true)}</div></div>`;
  }

  _sNotify() {
    const o = this.cand.options; const tg = this.sdraft.notify_targets || [];
    const mobile = o.notify.filter((n) => n.startsWith("mobile_app_")); const others = o.notify.filter((n) => !n.startsWith("mobile_app_"));
    return `<div class="card"><div class="h2">Empfänger</div><p class="sub">Nichts ausgewählt = alle Handys mit der Home-Assistant-App. Alarm und Gefahrenmelder kommen als <b>kritische</b> Nachricht.</p>
      <div class="checks">${[...mobile, ...others].map((n) => `<label class="mini"><input type="checkbox" data-act="listtoggle" data-key="notify_targets" data-v="${n}" ${tg.includes(n) ? "checked" : ""}> ${esc(n.replace("mobile_app_", "📱 "))}</label>`).join("")}</div></div>
      <div class="card" style="margin-top:16px"><div class="h2">Wann</div><p class="sub">Einbruchsalarm und Gefahrenmelder kommen immer.</p>
      <div class="checks">${Object.entries(this.config.notify_events).map(([k, l]) => `<label class="mini"><input type="checkbox" data-act="listtoggle" data-key="notify_events" data-v="${k}" ${(this.sdraft.notify_events || []).includes(k) || ["triggered", "danger"].includes(k) ? "checked" : ""} ${["triggered", "danger"].includes(k) ? "disabled" : ""}> ${esc(l)}</label>`).join("")}</div>
      <div class="rows" style="margin-top:14px">${this.tg("push_disarm_button", "Knopf „Unscharf schalten“ in der Push", "Mit Face ID / Entsperren am Handy")}
      ${this.nm("battery_min", "Batterie-Warnung unter", "", "%", 1, 50)}${this.nm("unavailable_minutes", "Offline-Warnung nach", "", "min", 5, 1440)}</div>
      <div class="row-btns" style="justify-content:flex-start"><button class="btn ghost" data-act="ntest">Test senden</button><button class="btn ghost" data-act="ntest" data-crit="1">Kritische Test-Nachricht</button></div></div>`;
  }

  /* -------------------------------------------------------------- actions */
  async _action(act, el, e) {
    const d = el.dataset;
    if (act === "menu") { this.dispatchEvent(new Event("hass-toggle-menu", { bubbles: true, composed: true })); return; }
    if (act === "nav") {
      if (d.filter) this.st.filter = d.filter;
      if (d.stab) { this.st.stab = d.stab; }
      this.go(d.view); return;
    }
    if (act === "filter") { this.st.filter = d.f; this.render(); return; }
    if (act === "stab") { this.st.stab = d.t; try { localStorage.setItem("smartalarm-stab", d.t); } catch (x) {} this.render(); return; }
    if (act === "arm") {
      const mode = d.mode; const force = !!d.force;
      if (this.status.code_arm && !(this.pad && this.pad.code)) { this.pad = { action: "arm", mode, force, code: "" }; this.render(); return; }
      return this._doArm(mode, force, this.pad && this.pad.code);
    }
    if (act === "disarm") {
      if (this.status.code_disarm) { this.pad = { action: "disarm", code: "" }; this.render(); return; }
      return this._doDisarm(null);
    }
    if (act === "padkey") {
      const k = d.k; const p = this.pad; p.error = null;
      if (k === "C") p.code = ""; else if (k === "⌫") p.code = p.code.slice(0, -1); else if (p.code.length < 10) p.code += k;
      this.render(); return;
    }
    if (act === "padcancel") { this.pad = null; this.render(); return; }
    if (act === "padok") { const p = this.pad; return p.action === "disarm" ? this._doDisarm(p.code) : this._doArm(p.mode, p.force, p.code); }
    if (act === "resclose") { this.result = null; this.render(); return; }
    if (act === "silence") { await this.ws("smartalarm/silence"); this.toast("Sirene aus"); return; }
    if (act === "discard") { this.dirty = false; this._startDraft(); this.render(); return; }
    if (act === "save") return this._save();
    if (act === "sq") { this.st.ssearch = el.value; const g = this.shadowRoot.getElementById("set-live"); const pos = el.selectionStart;
      g.innerHTML = this._setLive(); this._bind(g); const ni = g.querySelector("[data-act=sq]"); ni.focus(); ni.setSelectionRange(pos, pos); return; }
    if (act === "set") {
      let v = el.type === "checkbox" ? el.checked : el.value; if (d.num) v = v === "" ? null : Number(v);
      return this._ch(() => { if (d.path) { const p = d.path.split("."); let o = this.sdraft; for (const k of p.slice(0, -1)) o = o[k]; o[p[p.length - 1]] = v; } else this.sdraft[d.key] = v; });
    }
    if (act === "pickadd") { if (!el.value) return; const v = el.value; return this._ch(() => { if (d.single) this.sdraft[d.key] = v; else this.sdraft[d.key] = [...(this.sdraft[d.key] || []), v]; }); }
    if (act === "pickdel") return this._ch(() => { if (d.single) this.sdraft[d.key] = ""; else this.sdraft[d.key] = (this.sdraft[d.key] || []).filter((x) => x !== d.e); });
    if (act === "listtoggle") return this._ch(() => { const l = new Set(this.sdraft[d.key] || []); l.has(d.v) ? l.delete(d.v) : l.add(d.v); this.sdraft[d.key] = [...l]; });
    if (act === "sens") return this._ch(() => { const s = this.sensDraft[+d.i]; const v = el.type === "checkbox" ? el.checked : el.value;
      if (d.f === "name") s.name = v.trim();
      else if (d.f === "type" && v !== s.type) { const df = this._defaultsFor({ entity_id: s.entity_id, type: v }); Object.assign(s, { type: v, modes: df.modes, delay: df.delay, allow_open: df.allow_open }); }
      else s[d.f] = v; });
    if (act === "sensmode") return this._ch(() => { const s = this.sensDraft[+d.i]; s.modes = s.modes.includes(d.m) ? s.modes.filter((x) => x !== d.m) : [...s.modes, d.m]; });
    if (act === "user") return this._ch(() => { const u = this.usersDraft[+d.i]; u[d.f] = el.type === "checkbox" ? el.checked : el.value; });
    if (act === "useradd") return this._ch(() => this.usersDraft.push({ name: "", code: "", can_arm: true, can_disarm: true }));
    if (act === "userdel") { if (!confirm("Benutzer löschen?")) return; return this._ch(() => this.usersDraft.splice(+d.i, 1)); }
    if (act === "ntest") { try { const r = await this.ws("smartalarm/notify/test", { critical: !!d.crit }); this.toast(r.sent ? `An ${r.sent} Empfänger geschickt` : "Kein Empfänger gefunden"); } catch (x) { this.toast(x.message); } return; }
  }

  async _doArm(mode, force, code) {
    try {
      const r = await this.ws("smartalarm/arm", { mode, force, code: code || null });
      this.pad = null;
      this.result = r.ok ? null : { ...r, mode };
      if (r.ok) this.toast(r.state === "arming" ? `${this.ml(mode)}: Ausgangsverzögerung läuft` : `${this.ml(mode)} scharf`);
    } catch (x) { if (this.pad) { this.pad.error = x.message; this.pad.code = ""; } else this.toast(x.message); }
    this.render();
  }
  async _doDisarm(code) {
    try { await this.ws("smartalarm/disarm", { code: code || null }); this.pad = null; this.toast("Unscharf"); }
    catch (x) { if (this.pad) { this.pad.error = x.message; this.pad.code = ""; } else this.toast(x.message); }
    this.render();
  }
  async _save() {
    try {
      const settings = await this.ws("smartalarm/settings/save", { settings: this.sdraft });
      const sensors = this.sensDraft.filter((s) => s.on).map(({ on, missing, ...s }) => s);
      await this.ws("smartalarm/sensors/save", { sensors });
      const users = await this.ws("smartalarm/users/save", { users: this.usersDraft.map((u) => ({ id: u.id, name: u.name, code: u.code || "", can_arm: u.can_arm, can_disarm: u.can_disarm })) });
      [this.config, this.status] = await Promise.all([this.ws("smartalarm/config"), this.ws("smartalarm/status")]);
      this.config.settings = settings; this.config.users = users;
      this.dirty = false; this._startDraft(); this.toast("Gespeichert"); this.render();
    } catch (x) { this.toast(`Nicht gespeichert: ${x.message}`); }
  }
}
customElements.define("smartalarm-panel", SmartAlarmPanel);
