// @generated from source/canvas/ToolsHub.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { cat: 'All', q: '' }; }
  renderVals() {
    const T = [
      [1,'Water softener sizing calculator','Daily grain load, capacity and resin volume from hardness, iron and household use.','Water filtration','SoftenerCalc.dc.html'],
      [2,'Water softener salt consumption','Monthly and annual salt, 40-lb bags and cost from capacity, hardness and salt setting.','Water filtration','tool-salt.dc.html'],
      [3,'Water hardness & unit converter','gpg ↔ mg/L ↔ ppm as CaCO₃ with WQA and USGS classifications.','Water quality','tool-hardness-converter.dc.html'],
      [4,'Household water usage calculator','Daily, monthly and annual gallons from occupants, showers, laundry and irrigation.','Cost estimation','tool-water-usage.dc.html'],
      [5,'Peak flow rate & pipe sizing','Estimated peak GPM for preliminary equipment selection — not a code sizing.','Water filtration','tool-peak-flow.dc.html'],
      [6,'Water pressure & static head loss','0.433 psi per foot of elevation plus Hazen-Williams friction loss.','Well systems','tool-head-loss.dc.html'],
      [7,'Well pump sizing estimator','Total dynamic head and required GPM; final selection uses manufacturer pump curves.','Well systems','tool-well-pump.dc.html'],
      [8,'Pressure tank drawdown calculator','Usable gallons per cycle at 30/50, 40/60 and 50/70 settings.','Well systems','TankDrawdown.dc.html'],
      [9,'Well storage & cistern calculator','Storage needed from well recovery rate and household demand.','Well systems','tool-storage.dc.html'],
      [10,'Well drilling & installation cost estimator','Itemized drilling, casing, pump, tank and trenching estimate with dated inputs.','Cost estimation','tool-well-cost.dc.html'],
      [11,'Septic tank size planner','Preliminary capacity from bedrooms and usage — never a permit-ready design.','Septic systems','tool-septic-size.dc.html'],
      [12,'Septic pumping frequency planner','Suggested review window; actual timing comes from inspection of sludge and scum.','Septic systems','tool-septic-pumping.dc.html'],
      [13,'Septic drain field planning tool','Educational absorption-area estimate; local code and site evaluation control.','Septic systems','tool-drain-field.dc.html'],
      [14,'RO recovery ratio & wastewater','Pure water, reject water and recovery ratio from your measurements.','Water filtration','ROAnalyzer.dc.html'],
      [15,'Filter replacement interval planner','Estimated replacement date with .ics reminder; the manual takes priority.','Maintenance','tool-filter-interval.dc.html'],
      [16,'Filter & system lifecycle cost','1-, 5- and 10-year total cost of ownership and cost per gallon.','Cost estimation','tool-lifecycle.dc.html'],
      [17,'Water quality report analyzer','Unit recognition and EPA MCL / SMCL comparison with plain-language notes.','Water quality','ReportAnalyzer.dc.html'],
      [18,'Smart water treatment system builder','Guided steps to an explained, test-based treatment sequence.','Water filtration','SystemBuilder.dc.html'],
      [19,'Filter compatibility & cross-reference','Verified replacements by brand, model, OEM number or housing size.','Product comparison','FilterFinder.dc.html'],
      [20,'Water system troubleshooting assistant','Symptom decision tree with safe checks and clear stop-and-call points.','Maintenance','TroubleAssistant.dc.html'],
      [21,'RO system performance analyzer','Percent TDS rejection compared with your membrane specification.','Water filtration','ROAnalyzer.dc.html'],
      [22,'Private well water testing planner','Which tests to discuss based on land use, septic, plumbing and history.','Water quality','tool-well-testing.dc.html'],
      [23,'Septic system maintenance planner','Seasonal care schedule with PDF and .ics export.','Septic systems','tool-septic-planner.dc.html'],
      [24,'Side-by-side product comparison','Up to four products: GPM, micron rating, certifications, warranty, 5-year TCO.','Product comparison','tool-compare.dc.html'],
      [25,'Home water quality risk assessment','Testing priorities from home age, plumbing and source — not a health verdict.','Water quality','tool-risk.dc.html'],
      [26,'Total cost of ownership comparison','Bottled water vs pitcher vs under-sink RO vs whole-house over 5 and 10 years.','Cost estimation','tool-tco.dc.html'],
      [27,'Home water maintenance planner','One household calendar for pump, tank, softener, filters, RO and septic.','Maintenance','tool-maint-planner.dc.html'],
      [28,'Home water management dashboard','Equipment, test results, logs and reminders — stored on your device.','Maintenance','Dashboard.dc.html'],
      [29,'Water hardness by state lookup','State selector with sourced hardness data for each state.','Water quality','tool-hardness-map.dc.html'],
      [30,'Well yield & recovery calculator','Specific capacity, drawdown and recovery from your pump test.','Well systems','tool-well-yield.dc.html'],
      [31,'UV system sizing & pretreatment check','Minimum GPM at NSF/ANSI 55 Class A plus iron, hardness and turbidity limits.','Water filtration','tool-uv-sizing.dc.html'],
      [32,'Iron, manganese & sulfur filter sizing','Tank diameter from media service rate; backwash vs well output check.','Water filtration','tool-iron-filter.dc.html'],
      [33,'Booster pump calculator','Pressure boost and water horsepower needed at your target flow.','Well systems','tool-booster-pump.dc.html'],
      [34,'Water heater anode rod advisor','When to inspect or change the anode — odor, softened water, heater age.','Maintenance','tool-anode-rod.dc.html'],
      [35,'Water hardness by ZIP code','Measured hardness and groundwater results from official stations near a ZIP code.','Water quality','tool-zip-hardness.dc.html']
    ];
    const cats = ['All','Water filtration','Water quality','Well systems','Septic systems','Maintenance','Product comparison','Cost estimation'];
    const q = (this.state.q || '').toLowerCase().trim();
    const all = T.map(([n,title,body,cat,href]) => ({ n: String(n).padStart(2,'0'), title, body, cat, href,
      kind: n <= 16 ? 'Calculator' : 'Advanced tool', kBg: n <= 16 ? '#F0F9FF' : '#EEF2FF', kFg: n <= 16 ? '#0369A1' : '#3730A3' }));
    const list = all.filter(t => (this.state.cat === 'All' || t.cat === this.state.cat) && (!q || (t.title + ' ' + t.body).toLowerCase().includes(q)));
    return {
      q: this.state.q, list, shown: list.length, empty: list.length === 0,
      cats: cats.map(c => { const on = c === this.state.cat; return { label: c, count: c === 'All' ? 35 : all.filter(t => t.cat === c).length, pressed: on ? 'true' : 'false', bg: on ? '#1F4E5F' : '#FFFFFF', fg: on ? '#FFFFFF' : '#1E293B', border: on ? '#1F4E5F' : '#CBD5E1', pick: () => this.setState({ cat: c }) }; }),
      setQ: (e) => this.setState({ q: e.target.value }), noSubmit: (e) => e.preventDefault()
    };
  }
}

export default Component;
