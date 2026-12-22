// @generated from source/canvas/tool-well-pump.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"pwl": "120", "lift": "10", "fric": "15", "psi": "60", "gpm": "10"};
const META = {"h1": "Well Pump Horsepower & Sizing Calculator", "lead": "Work out the total dynamic head your pump must overcome and the flow it must deliver — the two numbers needed to read a pump curve.", "assume": "Pressure head = psi × 2.31 ft. Friction loss is entered from the head loss calculator. Required flow should cover your peak demand (see the peak flow calculator).", "limit": "Preliminary framework only. Final pump model and horsepower must come from manufacturer pump curves and a qualified well professional.", "method": ["TDH = pumping water level + elevation to tank + friction loss + pressure head", "Pressure head (ft) = psi × 2.31", "Water horsepower = GPM × TDH ÷ 3,960"], "sources": ["Water Systems Council — pump sizing guidance", "Pump manufacturer performance curves", "National Ground Water Association", "New York State Department of Health — Individual water supply wells fact sheet #2", "National Driller — Sizing a well pump (Water Systems Council)"], "related": [{"label": "Head loss calculator", "href": "tool-head-loss.dc.html"}, {"label": "Pressure tank drawdown", "href": "TankDrawdown.dc.html"}, {"label": "Well pump problems", "href": "prob-well-pump-problems.dc.html"}], "next": [{"label": "Find a licensed pump technician", "href": "LocalLookup.dc.html"}, {"label": "Size the pressure tank", "href": "TankDrawdown.dc.html"}], "diagram": {"title": "Where the submersible pump sits in a well system", "src": "/_blob/16ccb283883583915a1876058a857d2c", "alt": "Schematic of a whole-house well water treatment train from the submersible pump through the pressure tank, sediment pre-filter, oxidation filter, softener, UV chamber and under-sink RO."}, "guide": [{"h": "Worked example (our arithmetic)", "ps": ["Pumping water level 100 ft + 10 ft rise to the tank + 15 ft friction + 50 psi × 2.31 (115.5 ft) gives total dynamic head ≈ 240.5 ft. At 10 GPM, water horsepower = 10 × 240.5 ÷ 3,960 ≈ 0.61 hp before efficiency."], "items": []}, {"h": "From horsepower to a real pump", "ps": [], "items": ["Pick a pump whose curve delivers your GPM at your TDH.", "Do not exceed your well’s sustainable yield.", "Match the pressure tank drawdown to minimum run time."]}, {"h": "How much flow do you need?", "ps": ["The Water Systems Council’s simple rule is to count every fixture and faucet in the house; the count is roughly the gallons per minute the pump should supply at peak. A second method uses the water a household draws in a seven-minute peak, such as showers and a washing machine at once. Both give similar results."], "items": []}, {"h": "When the well cannot keep up", "ps": [], "items": ["Never install a pump that can deliver more than the well’s sustainable yield; it can pull the water level down to the pump.", "If peak demand is higher than the yield, size the pump to the well and add storage — a larger pressure tank or a storage tank with a booster pump.", "New York’s health department uses about 110 gallons per day per bedroom to estimate daily household use (our arithmetic: about 330 gallons a day for three bedrooms)."]}], "faq": [{"q": "What horsepower well pump do I need?", "a": "Calculate total dynamic head and required flow, then read the maker’s pump curve."}, {"q": "What is total dynamic head?", "a": "Lift from the pumping water level, plus elevation, friction and pressure head."}, {"q": "How many GPM does a house need from a well?", "a": "A common rule is about 1 gallon per minute for each fixture and faucet in the house, but never more than the well can sustain."}]};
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

    const fields = [F('pwl', 'Pumping water level', 'ft', { help: 'Depth to water while pumping — not total well depth.' }), F('lift', 'Elevation from wellhead to pressure tank', 'ft', { neg: true, help: 'Negative if the tank sits lower than the wellhead.' }), F('fric', 'Friction loss in pipe', 'ft', { help: 'From the head loss calculator (psi × 2.31).' }), F('psi', 'Pressure switch cut-out', 'psi'), F('gpm', 'Required flow', 'GPM')];
    const a = n('pwl'), b = n('lift'), f = n('fric'), p = n('psi'), q = n('gpm');
    if (!(a >= 0 && f >= 0 && p > 0 && q > 0 && isFinite(b))) r = { bad: true, error: 'Enter a pumping water level, friction loss, cut-out pressure and required flow.', fields };
    else {
      const pft = p * 2.31, tdh = a + b + f + pft, whp = q * tdh / 3960;
      const type = a <= 25 ? 'A shallow-well jet pump may be possible (suction lift is generally limited to about 25 ft); a submersible also works.' : 'A submersible pump is the usual choice at this depth; deep-well jet pumps are used in some shallower deep wells.';
      r = { ok: true, fields, headLabel: 'Total dynamic head (TDH)', headValue: fmt(tdh) + ' ft at ' + fmt(q, 1) + ' GPM', headSub: 'Select a pump whose manufacturer curve delivers at least this flow at this head, near its best-efficiency range.',
        tiles: [{ label: 'Pressure head', value: fmt(pft) + ' ft' }, { label: 'Lift + elevation', value: fmt(a + b) + ' ft' }, { label: 'Water horsepower', value: fmt(whp, 2) + ' hp' }],
        steps: ['Pressure head = ' + p + ' psi × 2.31 = ' + fmt(pft, 1) + ' ft', 'TDH = ' + a + ' + ' + b + ' + ' + f + ' + ' + fmt(pft, 1) + ' = ' + fmt(tdh, 1) + ' ft', 'Water hp = GPM × TDH ÷ 3,960 = ' + fmt(whp, 2)],
        notes: [{ tone: 'warn', title: 'Not motor horsepower.', text: 'Water horsepower ignores pump and motor efficiency. Motor size comes from the manufacturer’s curve — never from well depth alone.' }, { tone: 'info', title: 'Pump type:', text: type }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
