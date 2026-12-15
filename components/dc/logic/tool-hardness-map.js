// @generated from source/canvas/tool-hardness-map.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"st": "pennsylvania", "src": "city"};
const META = {"h1": "U.S. Water Hardness Map & State Directory", "lead": "Find the right hardness source for your home and the verification status of each state’s data.", "assume": "No state averages are shown until verified with source, date and geographic scope.", "limit": "Regional values never describe an individual household’s water.", "method": ["Utility customers: hardness from the utility CCR for the service area", "Private wells: individual test only", "Regional context: USGS hardness data, labeled by area and date"], "sources": ["USGS — Hardness of Water and national hardness map", "Utility Consumer Confidence Reports"], "related": [{"label": "Hardness converter", "href": "tool-hardness-converter.dc.html"}, {"label": "State directory", "href": "hub-states.dc.html"}, {"label": "Water hardness explained", "href": "wq-hardness.dc.html"}], "next": [{"label": "Look up by ZIP code", "href": "LocalLookup.dc.html"}, {"label": "Size a softener", "href": "SoftenerCalc.dc.html"}], "inTitle": "1. Choose a state", "outTitle": "2. Hardness data for this state", "guide": [{"h": "Using local data well", "ps": [], "items": ["On city water, read your utility’s Consumer Confidence Report for your service area.", "On a private well, only a test of your own water tells you its hardness.", "Regional maps show patterns, not your house."]}, {"h": "Next step", "ps": ["Once you have a number, convert units with our hardness converter and size a softener with the sizing calculator."], "items": []}], "faq": [{"q": "Can a map tell me my exact water hardness?", "a": "No. Use your utility report or test your own water."}]};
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

    const opts = [['alabama', 'Alabama'], ['alaska', 'Alaska'], ['arizona', 'Arizona'], ['arkansas', 'Arkansas'], ['california', 'California'], ['colorado', 'Colorado'], ['connecticut', 'Connecticut'], ['delaware', 'Delaware'], ['florida', 'Florida'], ['georgia', 'Georgia'], ['hawaii', 'Hawaii'], ['idaho', 'Idaho'], ['illinois', 'Illinois'], ['indiana', 'Indiana'], ['iowa', 'Iowa'], ['kansas', 'Kansas'], ['kentucky', 'Kentucky'], ['louisiana', 'Louisiana'], ['maine', 'Maine'], ['maryland', 'Maryland'], ['massachusetts', 'Massachusetts'], ['michigan', 'Michigan'], ['minnesota', 'Minnesota'], ['mississippi', 'Mississippi'], ['missouri', 'Missouri'], ['montana', 'Montana'], ['nebraska', 'Nebraska'], ['nevada', 'Nevada'], ['new-hampshire', 'New Hampshire'], ['new-jersey', 'New Jersey'], ['new-mexico', 'New Mexico'], ['new-york', 'New York'], ['north-carolina', 'North Carolina'], ['north-dakota', 'North Dakota'], ['ohio', 'Ohio'], ['oklahoma', 'Oklahoma'], ['oregon', 'Oregon'], ['pennsylvania', 'Pennsylvania'], ['rhode-island', 'Rhode Island'], ['south-carolina', 'South Carolina'], ['south-dakota', 'South Dakota'], ['tennessee', 'Tennessee'], ['texas', 'Texas'], ['utah', 'Utah'], ['vermont', 'Vermont'], ['virginia', 'Virginia'], ['washington', 'Washington'], ['west-virginia', 'West Virginia'], ['wisconsin', 'Wisconsin'], ['wyoming', 'Wyoming']];
    const name = (opts.find(o => o[0] === s.st) || ['', ''])[1];
    const fields = [Sel('st', 'State', opts), Sel('src', 'Your water source', [['city', 'Public / city water'], ['well', 'Private well']])];
    r = { ok: true, fields, headLabel: name + ' — hardness data status', headValue: 'Verification in progress', headSub: 'We publish a value only with its source, date and the area it describes (utility, county, aquifer or monitoring site).',
      tiles: [{ label: 'Best source for you', value: s.src === 'city' ? 'Utility CCR' : 'Your own lab test' }, { label: 'State page', value: 'research stage' }],
      notes: [{ tone: 'info', title: s.src === 'city' ? 'City water:' : 'Private well:', text: s.src === 'city' ? 'your utility’s Consumer Confidence Report or customer service gives hardness for your service area — the most relevant number for you.' : 'hardness varies well to well, even next door. A hardness test strip or certified lab test of your own water is the only reliable value.' },
        { tone: 'warn', title: 'Why no state average here:', text: 'a single state number hides large local differences and is not a measurement of any home’s water. The national USGS hardness map is linked in sources for regional context.' }] };

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
