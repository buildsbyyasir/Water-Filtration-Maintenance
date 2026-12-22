// @generated from source/canvas/tool-filter-interval.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"cap": "500", "mo": "6", "ppl": "4", "use": "1", "start": "", "mode": "pou"};
const META = {"h1": "Water Filter Replacement Interval Calculator", "lead": "Find the replacement date for a filter cartridge from its rated gallons and your household use — then save a free .ics reminder without an account.", "assume": "Drinking-water filters start at 1 gallon per person per day; whole-house filters start at 82 gallons per person per day, the EPA WaterSense average. Change either to match your use.", "limit": "Always follow the manufacturer’s replacement instructions. Actual life varies with water quality and use.", "method": ["Days by capacity = rated gallons ÷ (people × gallons per person per day)", "Days by time = maximum months × 30.4", "Replacement date = install date + the smaller number of days"], "sources": ["Cartridge manufacturer performance data sheets", "NSF/ANSI certified capacity listings", "NSF — Change your water filters (consumer guidance)", "Brita — Pitcher and faucet filter FAQs (replacement intervals)", "US EPA WaterSense — How we use water"], "related": [{"label": "Filter compatibility finder", "href": "FilterFinder.dc.html"}, {"label": "Water filter clogging", "href": "prob-water-filter-clogging.dc.html"}], "next": [{"label": "Create the .ics reminder", "href": "Dashboard.dc.html"}, {"label": "Find a compatible replacement", "href": "FilterFinder.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A cartridge rated 300 gallons for 3 people using about 1 gallon each per day lasts 300 ÷ 3 = 100 days by capacity. If the maker also says 6 months maximum (about 182 days), replace at the smaller number: 100 days."], "items": []}, {"h": "Replace sooner if", "ps": [], "items": ["Flow drops noticeably.", "Taste or odor returns.", "The housing sat unused for weeks.", "Your water has high sediment."]}, {"h": "Why an old filter is a problem", "ps": ["NSF, the standards body that certifies water filters, warns that filters left in too long lose their benefit and can become hosts for bacteria and other microorganisms. Slower flow from the tap is one clue; otherwise a full filter is hard to notice, so follow the maker’s schedule rather than waiting for a change in taste."], "items": []}, {"h": "Published intervals, for reference", "ps": [], "items": ["Brita Standard pitcher filter: 40 gallons, about 2 months (Brita FAQ).", "Brita Elite pitcher filter: 120 gallons, about 6 months (Brita FAQ).", "Brita faucet filters: 100 gallons, about 4 months (Brita FAQ).", "Everything else: the gallons and months printed on your cartridge or in its manual. Enter those numbers in the calculator above."]}, {"h": "Before you buy a filter", "ps": ["NSF suggests checking how many gallons a cartridge is rated for and what replacements cost before you choose a system. A cheap housing with short-lived cartridges can cost more each year than a pricier one with long-life cartridges."], "items": []}], "faq": [{"q": "Should I change filters by time or gallons?", "a": "Whichever comes first, as the manufacturer states."}, {"q": "Does a filter keep working after its rated capacity?", "a": "It may still pass water, but certified reduction claims only apply up to the rated capacity."}, {"q": "Can bacteria grow in an old water filter?", "a": "Yes. NSF warns that filters not changed on schedule can host bacteria and other microorganisms."}, {"q": "How do I know my filter is used up?", "a": "Slower flow is one clue, and some systems have indicator lights. The safest guide is the gallon and time rating from the maker."}]};
class Component extends DCLogic {
  constructor(p) { super(p); const t = new Date(); this.state = Object.assign({}, DEF, { start: t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0') }); }
  renderVals() {
    const s = this.state;
    const n = (k) => { const v = parseFloat(s[k]); return isFinite(v) ? v : NaN; };
    const F = (id, label, unit, extra) => Object.assign({ label, unit, value: s[id], onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const C = (id, label, extra) => Object.assign({ type: 'check', label, checked: !!s[id], onChange: () => this.setState({ [id]: !this.state[id] }) }, extra || {});
    const Sel = (id, label, opts, extra) => Object.assign({ type: 'select', label, value: s[id], options: opts.map(([v, l]) => ({ v, l })), onChange: (e) => this.setState({ [id]: e.target.value }) }, extra || {});
    const fmt = (x, d) => Number(x).toLocaleString('en-US', { maximumFractionDigits: d == null ? 0 : d });
    const money = (x) => '$' + Number(x).toLocaleString('en-US', { maximumFractionDigits: 0 });
    let r = { ok: false, bad: false };

    const fields = [Sel('mode', 'Filter type', [['pou', 'Drinking-water (point-of-use)'], ['whole', 'Whole-house']], { onChange: (e) => this.setState(e.target.value === 'whole' ? { mode: 'whole', use: '82', cap: '' } : { mode: 'pou', use: '1', cap: '500' }) }), F('cap', 'Rated capacity', 'gal', { help: 'From the cartridge label or manual.' }), F('mo', 'Manufacturer maximum interval', 'months'), F('ppl', 'People', '', { help: '' }), F('use', s.mode === 'pou' ? 'Filtered water per person per day' : 'Water per person per day', 'gal', s.mode === 'pou' ? {} : { help: 'EPA WaterSense average: about 82 gallons a day at home.' }), { type: 'date', label: 'Installed on', value: s.start, onChange: (e) => this.setState({ start: e.target.value }) }];
    const cap = n('cap'), mo = n('mo'), p = n('ppl'), u = n('use');
    if (s.cap === '') r = { bad: true, wait: true, error: 'Enter the rated gallons printed on the cartridge or in its manual.', fields };
    else if (!(cap > 0 && mo > 0 && p >= 1 && u > 0 && /^\d{4}-\d{2}-\d{2}$/.test(s.start))) r = { bad: true, error: 'Enter capacity, maximum interval, people, daily use and the install date.', fields };
    else {
      const daily = p * u, byCap = cap / daily, byTime = mo * 30.4, days = Math.min(byCap, byTime, 36500);
      const d = new Date(s.start + 'T12:00:00'); d.setDate(d.getDate() + Math.floor(days));
      const due = d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });
      r = { ok: true, fields, headLabel: 'Replace by', headValue: due, headSub: (byCap < byTime ? 'Capacity is reached first' : 'The manufacturer’s time limit comes first') + ' — after about ' + fmt(days) + ' days.',
        tiles: [{ label: 'Daily filtered water', value: fmt(daily, 1) + ' gal' }, { label: 'Days by capacity', value: fmt(byCap) }, { label: 'Days by time limit', value: fmt(byTime) }],
        steps: ['Days by capacity = ' + cap + ' ÷ ' + fmt(daily, 1) + ' = ' + fmt(byCap), 'Days by time = ' + mo + ' × 30.4 = ' + fmt(byTime), 'Replace at the smaller of the two'],
        notes: [{ tone: 'info', title: 'Manual first:', text: 'heavy sediment, iron or chlorine load can shorten life. Replace sooner if flow drops or taste returns.' }] };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
