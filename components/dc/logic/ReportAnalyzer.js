// @generated from source/canvas/ReportAnalyzer.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { src: 'well', vals: { tc:'Absent', ec:'Absent', no3:'4.2', as:'14', pb:'', fe:'0.8', mn:'0.03', ph:'6.2', tds:'340', hd:'15' }, units: { as:'ppb', pb:'ppb', hd:'gpg' } };
  }
  renderVals() {
    const P = [
      { id:'tc', name:'Total coliform', kind:'Health · indicator', units:['P/A','CFU/100mL'], type:'pa', ref:'Absent', note:'Indicator that surface water or contamination may be reaching the well.' },
      { id:'ec', name:'E. coli', kind:'Health · MCL', units:['P/A','CFU/100mL'], type:'pa', ref:'Absent', note:'Indicates fecal contamination. Any positive needs immediate action.' },
      { id:'no3', name:'Nitrate (as N)', kind:'Health · MCL', units:['mg/L','ppm','ppb'], type:'max', lim:10, ref:'10 mg/L', note:'Of particular concern for infants. Sources include fertilizer and septic systems.' },
      { id:'as', name:'Arsenic', kind:'Health · MCL', units:['ppb','µg/L','mg/L','ppm'], type:'max', lim:0.010, ref:'0.010 mg/L (10 ppb)', note:'Usually naturally occurring in groundwater. Treatment depends on arsenic form.' },
      { id:'pb', name:'Lead', kind:'Health · action level', units:['ppb','µg/L','mg/L','ppm'], type:'max', lim:0.015, ref:'0.015 mg/L (15 ppb)*', note:'Usually from plumbing, not the source. *Action level is lowering to 10 ppb under the LCRI — check status.' },
      { id:'fe', name:'Iron', kind:'Aesthetic · SMCL', units:['mg/L','ppm','ppb'], type:'max', lim:0.3, ref:'0.3 mg/L', note:'Orange staining and metallic taste.' },
      { id:'mn', name:'Manganese', kind:'Aesthetic · SMCL', units:['mg/L','ppm','ppb'], type:'max', lim:0.05, ref:'0.05 mg/L', note:'Black staining. EPA also publishes a separate health advisory level.' },
      { id:'ph', name:'pH', kind:'Aesthetic · SMCL', units:['pH'], type:'range', lo:6.5, hi:8.5, ref:'6.5 – 8.5', note:'Low pH can corrode plumbing and raise lead and copper.' },
      { id:'tds', name:'Total dissolved solids', kind:'Aesthetic · SMCL', units:['mg/L','ppm'], type:'max', lim:500, ref:'500 mg/L', note:'General mineral content; a TDS meter does not identify which minerals.' },
      { id:'hd', name:'Hardness', kind:'No federal limit', units:['gpg','mg/L','ppm'], type:'hard', ref:'Classification only', note:'Scaling and soap use. 1 gpg = 17.1 mg/L as CaCO₃.' }
    ];
    const s = this.state;
    const toMgL = (v, u) => (u === 'ppb' || u === 'µg/L') ? v / 1000 : (u === 'mg/L' || u === 'ppm') ? v : NaN;
    const fmt = (n) => (n >= 100 ? n.toFixed(0) : n >= 1 ? n.toFixed(2) : n.toFixed(4)).replace(/\.?0+$/, '');
    const ST = { within: ['Within reference','#ECFDF5','#065F46'], above: ['Above reference','#FEF2F2','#991B1B'], missing: ['Missing','#F1F5F9','#334155'], nc: ['Not directly comparable','#FFFBEB','#92400E'], pro: ['Needs professional interpretation','#EEF2FF','#3730A3'] };
    const sum = { above:0, within:0, nc:0, missing:0 };
    let bacteria = false;
    const rows = P.map(p => {
      const raw = (s.vals[p.id] ?? '').trim();
      const u = s.units[p.id] ?? p.units[0];
      let st = 'missing', conv = '';
      if (raw !== '') {
        if (p.type === 'pa') {
          const r = raw.toLowerCase();
          const n = parseFloat(raw);
          if (u === 'P/A' && /^(absent|a|negative|neg|not detected|nd|<1)$/.test(r)) st = 'within';
          else if (u === 'P/A' && /^(present|p|positive|pos|detected)$/.test(r)) { st = 'above'; bacteria = true; }
          else if (u === 'CFU/100mL' && isFinite(n)) { st = n > 0 ? 'above' : 'within'; if (n > 0) bacteria = true; conv = n + ' CFU/100 mL'; }
          else st = 'pro';
        } else if (p.type === 'range') {
          const n = parseFloat(raw);
          if (!isFinite(n) || n < 0 || n > 14) st = 'nc'; else st = (n < p.lo || n > p.hi) ? 'above' : 'within';
          if (st === 'above' && n < p.lo) conv = 'below range';
        } else if (p.type === 'hard') {
          const n = parseFloat(raw);
          if (!isFinite(n)) st = 'nc'; else { const g = u === 'gpg' ? n : n / 17.1; st = 'within'; conv = fmt(g) + ' gpg · ' + fmt(g * 17.1) + ' mg/L'; }
        } else {
          const n = parseFloat(raw.replace('<',''));
          const m = toMgL(n, u);
          if (raw.startsWith('<')) { st = 'within'; conv = 'below lab reporting limit'; }
          else if (!isFinite(m)) st = 'nc';
          else { st = m > p.lim ? 'above' : 'within'; conv = '= ' + fmt(m) + ' mg/L'; }
        }
      }
      if (st === 'above') sum.above++; else if (st === 'within') sum.within++; else if (st === 'missing') sum.missing++; else sum.nc++;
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
      loadExample: () => this.setState({ vals: { tc:'Absent', ec:'Absent', no3:'4.2', as:'14', pb:'<1', fe:'0.8', mn:'0.03', ph:'6.2', tds:'340', hd:'15' }, units: { as:'ppb', pb:'ppb', hd:'gpg' } })
    };
  }
}

export default Component;
