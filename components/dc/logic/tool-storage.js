// @generated from source/canvas/tool-storage.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const DEF = {"rec": "0.5", "daily": "300", "hrs": "2", "peak": "300", "res": "0"};
const META = {"h1": "Well Water Storage & Cistern Calculator", "lead": "See how much stored water a low-recovery well needs so that showers, laundry and irrigation do not run the well dry.", "assume": "Recovery rate should come from a measured well yield test. The 25% margin and tank sizes are planning conveniences, not standards.", "limit": "Preliminary estimate. It does not guarantee against running a well dry; pump controls, booster pumps and cistern sanitation need professional design.", "method": ["Supply during peak = recovery GPM × 60 × peak hours", "Shortfall = peak use − supply (not below 0)", "Storage = shortfall + reserve; daily supply = recovery × 1,440"], "sources": ["National Ground Water Association — low-yield well guidance", "State well construction programs", "The Driller — Booster systems for low-yield wells", "New York State Department of Health — Fact sheet #2: water storage", "US EPA WaterSense — How we use water"], "related": [{"label": "Household water usage", "href": "tool-water-usage.dc.html"}, {"label": "Well pump sizing", "href": "tool-well-pump.dc.html"}], "next": [{"label": "Find a well professional", "href": "LocalLookup.dc.html"}, {"label": "Estimate household use", "href": "tool-water-usage.dc.html"}], "guide": [{"h": "Worked example (our arithmetic)", "ps": ["A well recovering 2 gpm supplies 2 × 60 × 2 = 240 gallons over a 2-hour peak. If the household uses 400 gallons in that window, the shortfall is 160 gallons; add a 100-gallon reserve for 260 gallons of storage."], "items": []}, {"h": "Storage system basics", "ps": [], "items": ["Use a tank rated for potable water (NSF/ANSI 61).", "Add a booster pump and pressure tank after storage.", "Screen vents and overflows; keep hatches sealed."]}, {"h": "Count the well’s own storage (our arithmetic)", "ps": ["A 6-inch well holds about 1.4–1.5 gallons per foot. The Driller gives an example: static level 30 ft and pumping level 70 ft leave 40 ft × 1.4 = 56 gallons available. Subtract that from the tank size you need."], "items": []}, {"h": "Daily supply versus peak", "ps": ["A 1 gpm well supplies 1,440 gallons in 24 hours (our arithmetic). Most low-yield problems are about peak hours, not the daily total — which is why storage, not a bigger pump, is usually the fix."], "items": []}, {"h": "Days of storage (our arithmetic)", "ps": ["EPA WaterSense cites about 82 gallons per person per day at home. For 4 people that is about 328 gallons a day, so a 500-gallon tank covers roughly a day and a half if the well stopped."], "items": []}, {"h": "Keep stored water safe", "ps": [], "items": ["Use a covered tank made for drinking water.", "Screen vents and overflows against insects and animals.", "Test the water after any tank or well work.", "Clean and disinfect the tank as its maker directs."]}], "faq": [{"q": "How big a storage tank does a low-yield well need?", "a": "Enough to cover the gap between peak use and what the well supplies in that time, plus a reserve."}, {"q": "Does a slow well always need a storage tank?", "a": "Not always. If water stored in the casing covers your peak use, a tank may not be needed."}, {"q": "How much storage does a family need?", "a": "Start from daily use — about 82 gallons per person per EPA WaterSense — and the peak hours your well cannot meet."}]};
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

    const fields = [F('rec', 'Well recovery rate', 'GPM', { help: 'Measured sustainable yield, from a well test.' }), F('daily', 'Daily household demand', 'gal'), F('hrs', 'Peak period length', 'hours'), F('peak', 'Water used during that peak', 'gal'), F('res', 'Extra reserve you want', 'gal')];
    const R = n('rec'), Dd = n('daily'), h = n('hrs'), P = n('peak'), res = n('res');
    if (!(R >= 0 && Dd > 0 && h > 0 && P >= 0 && res >= 0)) r = { bad: true, error: 'Enter a recovery rate, daily demand, peak period and peak use.', fields };
    else {
      const sup = R * 60 * h, short = Math.max(0, P - sup), need = short + res, dayCap = R * 1440;
      const sizes = [300, 500, 1000, 1500, 2500, 5000, 10000];
      const pick = sizes.find(z => z >= need * 1.25);
      const notes = [];
      if (P > Dd) notes.push({ tone: 'warn', title: 'Check the two water figures.', text: 'The peak use you entered is larger than the whole day’s demand.' });
      if (dayCap < Dd) notes.push({ tone: 'danger', title: 'The well cannot meet daily demand.', text: 'Even pumping 24 hours, recovery supplies less than you use. Storage alone will not fix this — talk to a well professional about yield and conservation.' });
      r = { ok: true, fields, headLabel: 'Storage needed for the peak', headValue: need > 0 ? fmt(need) + ' gal' : 'None', headSub: !(need > 0) ? 'The well supplies the whole peak by itself at this recovery rate. Add a reserve if you want water during a power cut.' : (pick ? 'A ' + fmt(pick) + '-gallon tank covers this with at least 25% margin.' : 'With a 25% margin this is above 10,000 gallons, so it needs a custom design.') + ' Final size depends on pump controls and local practice.',
        tiles: [{ label: 'Well supplies during peak', value: fmt(sup) + ' gal' }, { label: 'Peak shortfall', value: fmt(short) + ' gal' }, { label: 'Max daily well supply', value: fmt(dayCap) + ' gal' }],
        steps: ['Supply during peak = ' + R + ' GPM × 60 × ' + h + ' h = ' + fmt(sup) + ' gal', 'Shortfall = max(0, ' + P + ' − ' + fmt(sup) + ') = ' + fmt(short) + ' gal', 'Storage = shortfall + reserve = ' + fmt(need) + ' gal'], notes };
    }
    r.fields = r.fields || fields;

    return { calc: Object.assign({}, META, r) };
  }
}

export default Component;
