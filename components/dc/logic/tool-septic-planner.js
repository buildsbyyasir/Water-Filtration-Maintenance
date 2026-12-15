// @generated from source/canvas/tool-septic-planner.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"type": "conv", "pump": "2024-06-01", "insp": "2024-06-01", "filt": true, "riser": true};
const META = {"h1": "Septic System Maintenance Planner", "lead": "Turn your septic records into a simple schedule — then save reminders to your calendar from My Water Records.", "assume": "General intervals follow EPA SepticSmart guidance; your permit, system manufacturer or maintenance contract takes priority.", "limit": "Planner only. Never open, enter or lean into a septic tank — inspections and pumping are professional work.", "method": ["Inspection = last inspection + 3 years", "Pumping review = last pumping + 3 to 5 years", "Extra tasks added by system type and components"], "sources": ["US EPA SepticSmart", "NOWRA homeowner resources", "System manufacturer manuals"], "related": [{"label": "Pumping frequency calculator", "href": "tool-septic-pumping.dc.html"}, {"label": "Septic warning signs", "href": "prob-septic-warning-signs.dc.html"}], "next": [{"label": "Save reminders (.ics)", "href": "Dashboard.dc.html"}, {"label": "Book an inspection", "href": "LocalLookup.dc.html"}], "guide": [{"h": "Building your schedule", "ps": [], "items": ["Enter the dates of your last inspection and pumping.", "Add components like pumps, alarms or effluent filters.", "Save the dates in your calendar and keep service reports."]}, {"h": "Why inspection is separate from pumping", "ps": ["EPA recommends inspection at least every three years. The inspector measures sludge and scum, and that measurement — not the calendar — decides when to pump."], "items": []}], "faq": [{"q": "How often should a septic system be inspected?", "a": "EPA recommends at least every three years; alternative systems often need more frequent service."}]};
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

    const fields = [Sel('type', 'System type', [['conv', 'Conventional gravity'], ['pump', 'Pumped / pressure dosed'], ['atu', 'Aerobic treatment unit'], ['mound', 'Mound']]), { type: 'date', label: 'Last pumped', value: s.pump, onChange: (e) => this.setState({ pump: e.target.value }) }, { type: 'date', label: 'Last professional inspection', value: s.insp, onChange: (e) => this.setState({ insp: e.target.value }) }, C('filt', 'Effluent filter installed'), C('riser', 'Risers at grade')];
    const add = (iso, yrs) => { const d = new Date(iso + 'T12:00:00'); d.setFullYear(d.getFullYear() + yrs); return d.toLocaleDateString('en-US', { year: 'numeric', month: 'short' }); };
    if (!/^\d{4}-\d{2}-\d{2}$/.test(s.insp) || !/^\d{4}-\d{2}-\d{2}$/.test(s.pump)) r = { bad: true, error: 'Enter the dates of the last pumping and inspection (an estimate is fine).', fields };
    else {
      const notes = [{ tone: 'ok', title: 'Professional inspection —', text: 'next by ' + add(s.insp, 3) + ' (EPA: at least every 3 years).' }, { tone: 'ok', title: 'Pumping review —', text: 'typically 3–5 years after ' + add(s.pump, 0) + ', i.e. ' + add(s.pump, 3) + ' to ' + add(s.pump, 5) + ', confirmed by measured sludge and scum.' }];
      if (s.type === 'atu') notes.push({ tone: 'warn', title: 'Aerobic unit —', text: 'these usually need more frequent servicing under a maintenance contract; follow the manufacturer and your permit.' });
      if (s.type === 'pump' || s.type === 'mound') notes.push({ tone: 'info', title: 'Pump & alarm —', text: 'have the pump and high-water alarm checked at each service visit.' });
      if (s.filt) notes.push({ tone: 'info', title: 'Effluent filter —', text: 'clean or replace per the manufacturer, usually at inspection or pumping visits.' });
      notes.push({ tone: 'info', title: s.riser ? 'Riser lids —' : 'Access —', text: s.riser ? 'check each spring that lids are secured and undamaged.' : 'consider risers so inspections do not require digging.' });
      notes.push({ tone: 'info', title: 'Every season —', text: 'keep vehicles off the drain field, spread out laundry, fix leaks and divert roof water away.' });
      r = { ok: true, fields, headLabel: 'Next professional inspection', headValue: add(s.insp, 3), headSub: 'Pumping review window: ' + add(s.pump, 3) + ' – ' + add(s.pump, 5), tiles: [{ label: 'Tasks in your plan', value: String(notes.length) }], notes };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
