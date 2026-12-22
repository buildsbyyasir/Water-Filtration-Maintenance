// @generated from source/canvas/ReportAnalyzer.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { src: 'well', vals: {}, units: { as:'ppb', pb:'ppb', hd:'gpg' }, paste: '', msg: '' };
  }
  // Reads "name  result  unit" lines. A value is filled only when its unit is on the same line, so nothing is guessed.
  read(text) {
    const KEYS = [['ec', /\be\.?\s?coli\b/i], ['tc', /\b(total )?coliforms?\b/i], ['no3', /\bnitrate\b/i], ['as', /\barsenic\b/i], ['pb', /\blead\b/i], ['fe', /\biron\b/i], ['mn', /\bmanganese\b/i], ['ph', /\bpH\b/], ['tds', /\b(total dissolved solids|TDS)\b/i], ['hd', /\b(total )?hardness\b/i]];
    const NAME = { ec: 'E. coli', tc: 'total coliform', no3: 'nitrate', as: 'arsenic', pb: 'lead', fe: 'iron', mn: 'manganese', ph: 'pH', tds: 'TDS', hd: 'hardness' };
    const vals = Object.assign({}, this.state.vals), units = Object.assign({}, this.state.units), got = [], skip = [];
    String(text || '').split(/\r?\n/).forEach(line => {
      const l = line.replace(/\b(EPA|SM|ASTM|Method)\s*[#:]?\s*[\w.-]*\d[\w.-]*/gi, ' ').replace(/["\t;|]/g, ' ').replace(/,(?!\d{3}(\D|$))/g, ' ').replace(/\bug\s*\/\s*L\b/gi, 'µg/L').replace(/μ/g, 'µ');
      const hit = KEYS.find(([, re]) => re.test(l)); if (!hit) return;
      const id = hit[0]; if (got.includes(id)) return;
      const rest = l.slice(l.search(hit[1])).replace(hit[1], ' ');
      const word = rest.match(/\b(absent|present|negative|positive|not detected|none detected|non-?detect|ND|BDL|TNTC)\b/i);
      if (id === 'ec' || id === 'tc') {
        const n = rest.replace(/\/?\s*100\s*mL/gi, ' ').match(/(<\s*)?\d+(\.\d+)?/);
        if (word) { vals[id] = word[0]; units[id] = 'P/A'; got.push(id); } else if (n) { vals[id] = n[0].replace(/\s/g, ''); units[id] = 'CFU/100mL'; got.push(id); } else skip.push(NAME[id]);
        return;
      }
      if (id === 'no3' && (/NO3(?!\s*-?\s*N)/i.test(rest) || /nitrite/i.test(rest))) { skip.push('nitrate (enter the “as N” figure by hand)'); return; }
      const val = rest.replace(/\bas\s+(CaCO3|N)\b/gi, ' ').replace(/CaCO3/gi, ' ').match(/(<\s*)?(\d{1,3}(,\d{3})+|\d+)?(\.\d+)?(?=\s|$|[a-zµ])/gi);
      const first = (val || []).map(x => x.trim()).find(x => /\d/.test(x));
      const um = rest.match(/mg\s*\/\s*L|µg\s*\/\s*L|\bppm\b|\bppb\b|\bgpg\b|grains?\s*(per|\/)\s*gal/i);
      const unit = um ? (/grain|gpg/i.test(um[0]) ? 'gpg' : /µg/i.test(um[0]) ? 'µg/L' : /mg/i.test(um[0]) ? 'mg/L' : um[0].toLowerCase()) : '';
      const OK = { no3: ['mg/L','ppm','ppb'], as: ['ppb','µg/L','mg/L','ppm'], pb: ['ppb','µg/L','mg/L','ppm'], fe: ['mg/L','ppm','ppb'], mn: ['mg/L','ppm','ppb'], tds: ['mg/L','ppm'], hd: ['gpg','mg/L','ppm'] };
      if (id === 'ph') { if (first) { vals.ph = first; got.push(id); } else skip.push('pH'); return; }
      const u = unit === 'µg/L' && !OK[id].includes('µg/L') ? 'ppb' : unit;
      if (word && !first) { vals[id] = 'ND'; got.push(id); }
      else if (first && OK[id].includes(u)) { vals[id] = first.replace(/\s/g, ''); units[id] = u; got.push(id); }
      else skip.push(NAME[id] + (first ? ' (no unit on that line)' : ''));
    });
    const msg = !String(text || '').trim() ? 'Paste some results first.' : !got.length && !skip.length ? 'No known test names were found. Type the values into the table below.' : (got.length ? 'Filled: ' + got.map(i => NAME[i]).join(', ') + '. ' : '') + (skip.length ? 'Please enter by hand: ' + skip.join(', ') + '. ' : '') + 'Check every value against your report.';
    this.setState({ vals, units, msg });
  }
  renderVals() {
    const P = [
      { id:'tc', name:'Total coliform', kind:'Health · indicator', units:['P/A','CFU/100mL'], type:'pa', ref:'Absent', note:'Indicator that surface water or contamination may be reaching the well.' },
      { id:'ec', name:'E. coli', kind:'Health · MCL', units:['P/A','CFU/100mL'], type:'pa', ref:'Absent', note:'Indicates fecal contamination. Any positive needs immediate action.' },
      { id:'no3', name:'Nitrate (as N)', kind:'Health · MCL', units:['mg/L','ppm','ppb'], type:'max', lim:10, ref:'10 mg/L', note:'Of particular concern for infants. Sources include fertilizer and septic systems.' },
      { id:'as', name:'Arsenic', kind:'Health · MCL', units:['ppb','µg/L','mg/L','ppm'], type:'max', lim:0.010, ref:'0.010 mg/L (10 ppb)', note:'Usually naturally occurring in groundwater. Treatment depends on arsenic form.' },
      { id:'pb', name:'Lead', kind:'Health · action level', units:['ppb','µg/L','mg/L','ppm'], type:'max', lim:0.015, ref:'0.015 mg/L (15 ppb)*', note:'Usually from plumbing, not the source. *Drops to 10 ppb on November 1, 2027. No level of lead is known to be safe.' },
      { id:'fe', name:'Iron', kind:'Aesthetic · SMCL', units:['mg/L','ppm','ppb'], type:'max', lim:0.3, ref:'0.3 mg/L', note:'Orange staining and metallic taste.' },
      { id:'mn', name:'Manganese', kind:'Aesthetic · SMCL', units:['mg/L','ppm','ppb'], type:'max', lim:0.05, ref:'0.05 mg/L', note:'Black staining. EPA also publishes a separate health advisory level.' },
      { id:'ph', name:'pH', kind:'Aesthetic · SMCL', units:['pH'], type:'range', lo:6.5, hi:8.5, ref:'6.5 – 8.5', note:'Low pH can corrode plumbing and raise lead and copper.' },
      { id:'tds', name:'Total dissolved solids', kind:'Aesthetic · SMCL', units:['mg/L','ppm'], type:'max', lim:500, ref:'500 mg/L', note:'General mineral content; a TDS meter does not identify which minerals.' },
      { id:'hd', name:'Hardness', kind:'No federal limit', units:['gpg','mg/L','ppm'], type:'hard', ref:'Classification only', note:'Scaling and soap use. 1 gpg = 17.1 mg/L as CaCO₃.' }
    ];
    const s = this.state;
    const toMgL = (v, u) => (u === 'ppb' || u === 'µg/L') ? v / 1000 : (u === 'mg/L' || u === 'ppm') ? v : NaN;
    const fmt = (n) => String(Number(n >= 100 ? n.toFixed(0) : n >= 1 ? n.toFixed(2) : n.toFixed(5)));
    // Lab numbers: thousands commas are allowed, anything else that is not a number stays a non-number.
    const num = (t) => { const c = String(t).replace(/[<>\s]/g, '').replace(/,(?=\d{3}(\D|$))/g, ''); return /^\d*\.?\d+$/.test(c) ? parseFloat(c) : NaN; };
    const ND = /^(nd|bdl|bql|non-?detect(ed)?|not detected|none detected|absent)$/i;
    const ST = { within: ['Within reference','#ECFDF5','#065F46'], above: ['Above reference','#FEF2F2','#991B1B'], out: ['Outside range','#FEF2F2','#991B1B'], missing: ['Missing','#F1F5F9','#334155'], unit: ['Reporting limit too high','#FFFBEB','#92400E'], nc: ['Not directly comparable','#FFFBEB','#92400E'], pro: ['Needs professional interpretation','#EEF2FF','#3730A3'] };
    const sum = { above:0, within:0, nc:0, missing:0 };
    let bacteria = false;
    const rows = P.map(p => {
      const raw = (s.vals[p.id] ?? '').trim();
      const u = s.units[p.id] ?? p.units[0];
      let st = 'missing', conv = '';
      if (raw !== '') {
        if (p.type === 'pa') {
          const r = raw.toLowerCase();
          const n = num(raw);
          if (/^(absent|a|negative|neg|not detected|none detected|nd|<\s*1(\.0)?|0)$/.test(r)) st = 'within';
          else if (/^(present|p|positive|pos|detected|tntc|too numerous to count)$/.test(r)) { st = 'above'; bacteria = true; }
          else if (isFinite(n)) { st = n > 0 ? 'above' : 'within'; if (n > 0) bacteria = true; conv = n + ' per 100 mL'; }
          else st = 'pro';
        } else if (p.type === 'range') {
          const n = num(raw);
          if (!isFinite(n) || n < 0 || n > 14) st = 'nc'; else st = (n < p.lo || n > p.hi) ? 'out' : 'within';
          if (st === 'out') conv = n < p.lo ? 'below 6.5' : 'above 8.5';
        } else if (p.type === 'hard') {
          const n = num(raw);
          if (!isFinite(n)) st = 'nc'; else { const g = u === 'gpg' ? n : n / 17.1; st = 'within'; conv = fmt(g) + ' gpg · ' + fmt(g * 17.1) + ' mg/L'; }
        } else {
          const n = num(raw);
          const m = toMgL(n, u);
          if (ND.test(raw)) { st = 'within'; conv = 'not detected by the lab'; }
          else if (raw.startsWith('<') && isFinite(m)) { st = m <= p.lim ? 'within' : 'unit'; conv = m <= p.lim ? 'below the lab’s reporting limit' : 'the lab’s limit is above the reference level; ask for a lower one'; }
          else if (!isFinite(m)) st = 'nc';
          else { st = m > p.lim ? 'above' : 'within'; conv = '= ' + fmt(m) + ' mg/L'; }
        }
      }
      if (st === 'above' || st === 'out') sum.above++; else if (st === 'within') sum.within++; else if (st === 'missing') sum.missing++; else sum.nc++;
      const kindColor = p.kind.startsWith('Health') ? '#991B1B' : '#64748B';
      return { name: p.name, kind: p.kind, kindColor, units: p.units, v: raw, u, ref: p.ref, note: p.note, status: ST[st][0], sBg: ST[st][1], sFg: ST[st][2], conv,
        setV: (e) => this.setState({ vals: Object.assign({}, this.state.vals, { [p.id]: e.target.value }) }),
        setU: (e) => this.setState({ units: Object.assign({}, this.state.units, { [p.id]: e.target.value }) }) };
    });
    const well = s.src === 'well';
    return {
      rows, sum, bacteria,
      srcWell: well ? 'true' : 'false', srcCity: well ? 'false' : 'true',
      wellBorder: well ? '#1F4E5F' : '#E2E8F0', wellBg: well ? '#F0F9FF' : '#FFFFFF',
      cityBorder: well ? '#E2E8F0' : '#1F4E5F', cityBg: well ? '#FFFFFF' : '#F0F9FF',
      srcNote: well ? 'Private wells are not regulated under the Safe Drinking Water Act. EPA levels are shown as reference benchmarks; your state may have its own guidance.' : 'Your utility must meet EPA MCLs at the treatment plant. Compare with its annual Consumer Confidence Report; lead and copper often come from household plumbing.',
      pickWell: () => this.setState({ src: 'well' }), pickCity: () => this.setState({ src: 'city' }),
      exLabel: Object.values(s.vals).some(v => String(v || '').trim()) ? 'Clear all values' : 'Show how it works',
      loadExample: () => Object.values(this.state.vals).some(v => String(v || '').trim()) ? this.setState({ vals: {}, units: { as:'ppb', pb:'ppb', hd:'gpg' }, msg: '', paste: '' }) : this.setState({ vals: { tc:'Absent', ec:'Absent', no3:'4.2', as:'14', pb:'<1', fe:'0.8', mn:'0.03', ph:'6.2', tds:'340', hd:'15' }, units: { as:'ppb', pb:'ppb', hd:'gpg' }, msg: 'These are made-up numbers to show how the table reads. Clear them before you enter your own.' }),
      paste: s.paste, readMsg: s.msg, setPaste: (e) => this.setState({ paste: e.target.value }), readPaste: () => this.read(this.state.paste),
      readFile: (e) => { const f = e.target.files && e.target.files[0]; if (!f) return; if (f.size > 500000) return this.setState({ msg: 'That file is too large. Copy the results lines and paste them instead.' }); const r = new FileReader(); r.onload = () => { this.setState({ paste: String(r.result).slice(0, 20000) }); this.read(String(r.result)); }; r.readAsText(f); e.target.value = ''; }
    };
  }
}

export default Component;
