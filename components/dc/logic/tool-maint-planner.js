// @generated from source/canvas/tool-maint-planner.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"well": true, "tank": true, "soft": true, "carbon": false, "ro": true, "septic": true};
const META = {"h1": "Home Water Maintenance Planner", "lead": "Tick the equipment you have and get one combined maintenance calendar — then export reminders from My Water Records.", "assume": "Intervals are general guidance from CDC and EPA (testing and septic) and common manufacturer practice; your manuals take priority.", "limit": "Planner only; it does not replace manufacturer instructions or professional inspection.", "method": ["Each ticked asset adds its recurring task and interval", "Green items come from federal guidance; blue items from manufacturer practice"], "sources": ["CDC — private well testing", "US EPA SepticSmart", "Equipment manuals", "US EPA — How to care for your septic system", "CDC — Testing water from private wells", "Amtrol — Well tank FAQs", "National Ground Water Association — Annual well inspection recommendations", "Angi — Sump pump backup options"], "related": [{"label": "Septic maintenance planner", "href": "tool-septic-planner.dc.html"}, {"label": "Filter replacement planner", "href": "tool-filter-interval.dc.html"}], "next": [{"label": "Export to calendar (.ics)", "href": "Dashboard.dc.html"}, {"label": "Open My Water Records", "href": "Dashboard.dc.html"}], "inTitle": "1. Your equipment", "outTitle": "2. Your maintenance calendar", "guide": [{"h": "How to use the plan", "ps": [], "items": ["Tick each system you have.", "Add the tasks to your calendar with the intervals shown.", "Write down dates and readings — records make troubleshooting easier."]}, {"h": "About the intervals", "ps": ["Green items follow federal guidance (for example CDC well testing and EPA septic inspection). Blue items follow common manufacturer practice — your manual wins where it differs."], "items": []}, {"h": "Sourced intervals", "ps": [], "items": ["Well water: test yearly for coliform and nitrate (CDC, extension services).", "After well disinfection: retest at least 7–10 days later (Kentucky guidance).", "Septic: inspect about every 3 years; pump typically every 3–5 years (EPA).", "Pressure tank: check precharge — 2 psi below cut-in, tank empty (Amtrol, Pentair).", "UV: replace the lamp yearly (most maker manuals)."]}, {"h": "Keep a simple log", "ps": ["For each task write the date, the reading (pressure, hardness, sludge depth) and what you changed. Trends show problems earlier than a single reading."], "items": []}, {"h": "What the yearly well checkup covers", "ps": [], "items": ["Flow test with water level before and during pumping (NGWA).", "Pump motor: amp load, grounding, line voltage.", "Pressure tank and pressure switch contact.", "Cap, casing and sanitary condition.", "Water test: coliform, nitrate and local concerns."]}, {"h": "Other dated items", "ps": [], "items": ["Sump pump backup battery: Angi says even good ones last up to about five years.", "Sewer scope: before buying an older home, and when drains keep backing up.", "Water heater: drain and check the anode as the maker directs."]}], "faq": [{"q": "What maintenance does a home on a well and septic need?", "a": "At minimum yearly well water testing and septic inspection about every three years, plus your equipment makers’ schedules."}, {"q": "How often should a septic tank be pumped?", "a": "EPA says typically every 3–5 years, with inspection about every 3; measured sludge depth decides."}, {"q": "How long does a sump pump backup battery last?", "a": "Angi says even a high-quality backup battery is meant to last up to about five years."}]};
class Component extends DCLogic {
  constructor(p) { super(p); this.state = Object.assign({}, DEF); }
  renderVals() {
    const s = this.state;
    const n = (k) => { const v = parseFloat(s[k]); return isFinite(v) ? v : NaN; };
    const F = (id, label, unit, extra) => Object.assign({ label, unit, value: s[id], onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const C = (id, label, extra) => Object.assign({ type: 'check', label, checked: !!s[id], onChange: () => this.setState({ [id]: !this.state[id] }) }, extra || {});
    const Sel = (id, label, opts, extra) => Object.assign({ type: 'select', label, value: s[id], options: opts.map(([v, l]) => ({ v, l })), onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const fmt = (x, d) => Number(x).toLocaleString('en-US', { maximumFractionDigits: d == null ? 0 : d });
    const money = (x) => '$' + Number(x).toLocaleString('en-US', { maximumFractionDigits: 0 });
    let r = { ok: false, bad: false };

    const fields = [C('well', 'Well pump'), C('tank', 'Pressure tank'), C('soft', 'Water softener'), C('carbon', 'Whole-house carbon filter'), C('ro', 'Under-sink RO'), C('septic', 'Septic tank')];
    const T = [];
    if (s.well) T.push(['ok', 'Well — every spring:', 'test water (coliform, nitrate, TDS, pH) and inspect the wellhead and cap.']);
    if (s.tank) T.push(['info', 'Pressure tank — yearly:', 'check pre-charge with the tank drained and power off, per the tank manual.']);
    if (s.soft) T.push(['info', 'Softener — monthly:', 'check salt and salt bridges; clean the brine tank as the manual recommends.']);
    if (s.carbon) T.push(['info', 'Carbon filter — per rating:', 'replace media or cartridges by gallons treated or the manufacturer’s time limit.']);
    if (s.ro) T.push(['info', 'RO — per manual:', 'change pre- and post-filters on schedule; track TDS to time membrane replacement.']);
    if (s.septic) T.push(['ok', 'Septic — every 3 years:', 'professional inspection (EPA); pumping typically every 3–5 years as inspection shows.']);
    if (!T.length) r = { bad: true, error: 'Tick at least one piece of equipment.', fields };
    else r = { ok: true, fields, headLabel: 'Your household calendar', headValue: T.length + ' recurring tasks', headSub: 'Manufacturer and authority schedules take priority over these general intervals.', tiles: [], notes: T.map(([t, a, b]) => ({ tone: t, title: a, text: b })) };
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
