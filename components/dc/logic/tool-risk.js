// @generated from source/canvas/tool-risk.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"src": "well", "age": "pre", "pipe": "unknown", "last": "never", "ag": false, "sep": false};
const META = {"h1": "Home Water Quality Risk Assessment", "lead": "Answer six questions to see which tests matter most for your home. The output is a testing plan, not a health verdict.", "assume": "Factors follow EPA and CDC guidance on lead in plumbing and private well testing.", "limit": "This tool never scores water as safe or unsafe and does not diagnose health effects.", "method": ["Each answer maps to a testing priority with its reason", "Ordering: known lead first, then plumbing age, then source-water tests"], "sources": ["US EPA — Lead in drinking water", "CDC — Private well testing", "Your utility’s Consumer Confidence Report", "CDC — Testing water from private wells", "University of Nebraska–Lincoln — Nitrate in drinking water", "Oregon State University Extension — Nitrate in your drinking water", "New Jersey Geological and Water Survey — Arsenic overview"], "related": [{"label": "Well testing planner", "href": "tool-well-testing.dc.html"}, {"label": "Report analyzer", "href": "ReportAnalyzer.dc.html"}], "next": [{"label": "Find a certified lab", "href": "LocalLookup.dc.html"}, {"label": "Analyze results", "href": "ReportAnalyzer.dc.html"}], "inTitle": "1. About your home", "outTitle": "2. Your testing priorities", "guide": [{"h": "How the priorities are set", "ps": ["Known lead sources come first, then the age of your plumbing, then the source of your water. Each item shows why it was added so you can decide what to test."], "items": []}, {"h": "After you test", "ps": [], "items": ["Use a certified lab for results you will act on.", "Read results with our report analyzer.", "Retest after any treatment is installed."]}, {"h": "Tests most often recommended for private wells", "ps": [], "items": ["Coliform bacteria and nitrate every year (CDC, University of Nebraska–Lincoln).", "Arsenic, especially in known high-arsenic areas — New Jersey recommends it for all Piedmont-region wells.", "Lead when pipes or fixtures may contain it.", "After flooding, well work or a change in taste, color or smell."]}, {"h": "Why nitrate deserves attention", "ps": ["Oregon State University Extension reports that about 1 in 5 households using private wells have nitrate above the level allowed in public supplies. Nitrate has no taste or smell, so only a test shows it."], "items": []}], "faq": [{"q": "Is this a diagnosis of my water?", "a": "No. It is a list of testing priorities; only a lab test shows what is in your water."}, {"q": "How often should well water be tested?", "a": "At least yearly for coliform bacteria and nitrate, plus other contaminants common in your area."}]};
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

    const fields = [Sel('src', 'Water source', [['well', 'Private well'], ['city', 'Public / city water']]), Sel('age', 'Home built', [['pre', 'Before 1986'], ['post', '1986 or later'], ['unk', 'Not sure']]), Sel('pipe', 'Service line / pipes', [['lead', 'Lead service line known'], ['galv', 'Galvanized steel'], ['copper', 'Copper'], ['plastic', 'Plastic'], ['unknown', 'Not sure']]), Sel('last', 'Last water test', [['never', 'Never'], ['old', 'More than a year ago'], ['recent', 'Within a year']]), C('ag', 'Farming nearby'), C('sep', 'Septic nearby')];
    const P = [];
    if (s.pipe === 'lead') P.push(['danger', 'Lead — priority.', 'A known lead service line: test at the tap and contact your utility about replacement programs.']);
    if (s.age !== 'post' || s.pipe === 'galv' || s.pipe === 'unknown') P.push(['warn', 'Lead and copper at the tap.', 'Lead solder and fixtures were common before the 1986 ban; galvanized pipe can hold lead from upstream.']);
    if (s.src === 'well') { P.push([s.last === 'recent' ? 'info' : 'warn', 'Annual well tests.', 'Total coliform, nitrate, TDS and pH yearly (CDC).']); if (s.ag || s.sep) P.push(['warn', 'Nitrate and bacteria.', 'Farming or septic nearby raises the importance of these tests.']); }
    else P.push(['info', 'Read your Consumer Confidence Report.', 'Your utility tests the source; household plumbing issues are yours to check.']);
    r = { ok: true, fields, headLabel: 'Testing priorities', headValue: P.length + ' to review', headSub: 'Priorities for testing — not a judgement that your water is safe or unsafe.', tiles: [], notes: P.map(([t, a, b]) => ({ tone: t, title: a, text: b })) };

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
