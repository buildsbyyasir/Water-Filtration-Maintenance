// @generated from source/canvas/TroubleAssistant.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { eq: 'well', sym: 0 }; }
  renderVals() {
    const D = {
      well: { label: 'Well pump & tank', pro: 'Find a licensed pump technician', syms: [
        { title: 'Pump clicks on and off rapidly (short-cycling)', checks: ['Watch the gauge while one tap runs: does pressure swing between cut-in and cut-out within seconds?', 'Look for running toilets, dripping fixtures or a leaking outdoor line.', 'Tap the tank: a waterlogged tank often sounds solid all the way up instead of hollow near the top.'], causes: ['Pressure tank waterlogged or lost pre-charge', 'Leak in the plumbing or a stuck check valve', 'Pressure switch or switch-tube problem'], stop: ['Short-cycling continues — the pump motor can overheat', 'Checking pre-charge would require draining the tank and you are not following the tank manual', 'You smell burning or hear humming with no water'], guide: '/problems/pressure-tank-problems' },
        { title: 'No water at any tap', checks: ['Confirm with a second tap and an outdoor spigot.', 'Check the well-pump breaker once.', 'Read the pressure gauge.'], causes: ['No power to the pump', 'Pressure switch or control failure', 'Pump failure or low well water level'], stop: ['The breaker trips again', 'Anything inside an electrical box needs checking'], guide: '/problems/no-water-from-well', urgent: 'No water from a private well affects drinking, sanitation and fire safety.' },
        { title: 'Low pressure throughout the house', checks: ['Compare the gauge reading with your switch setting.', 'If a filter bypass valve is fitted, bypass the filters briefly and compare flow.', 'Note whether pressure is low all the time or only during heavy use.'], causes: ['Clogged sediment or whole-house filter', 'Switch setting or worn pump', 'Well yield lower than demand'], stop: ['Pressure keeps falling or the pump runs constantly'], guide: '/problems/low-water-pressure' } ] },
      soft: { label: 'Water softener', pro: 'Find a softener service pro', syms: [
        { title: 'Hard water is back', checks: ['Check the salt level and look for a hard salt crust (bridge) in the brine tank.', 'Confirm the bypass valve is in service position.', 'Check the controller clock and settings after any power outage.'], causes: ['Out of salt or salt bridge', 'Bypass left open or wrong settings', 'Hardness higher than the settings; aging resin'], stop: ['Control valve errors or leaks', 'Resin beads appear at faucets'], guide: '/problems/water-softener-problems' },
        { title: 'Brine tank full of water', checks: ['Note the water level and when the last regeneration ran.', 'Look for kinks in the drain and brine lines without disconnecting them.'], causes: ['Blocked injector or brine line', 'Drain line restriction', 'Float or valve fault'], stop: ['Any repair inside the control valve'], guide: '/problems/water-softener-problems' } ] },
      whf: { label: 'Whole-house filter', pro: 'Find a water treatment installer', syms: [
        { title: 'Leak at a filter housing', checks: ['Close the inlet valve and press the pressure-relief button before touching the housing.', 'Check that the O-ring is seated, lubricated and not twisted.', 'Confirm the cartridge is the correct size for the housing.'], causes: ['O-ring seating or damage', 'Cracked housing', 'Incorrect cartridge'], stop: ['The housing is cracked or the leak continues after reseating'], guide: '/problems/water-filter-leak', urgent: 'An active leak can damage property — shut off water first.' },
        { title: 'Pressure dropped after the last change', checks: ['Note the cartridge micron rating — finer cartridges restrict more flow.', 'Compare with the system’s rated GPM.'], causes: ['Micron rating too fine for demand', 'Cartridge loading quickly with sediment'], stop: ['Pressure loss with no obvious filter cause'], guide: '/problems/water-filter-clogging' } ] },
      ro: { label: 'Reverse osmosis', pro: 'Find an RO service pro', syms: [
        { title: 'Slow output or a weak faucet stream', checks: ['Check when pre-filters were last changed.', 'With the tank empty, compare the tank air pressure with the manual’s value.', 'Measure feed and product TDS to check rejection.'], causes: ['Clogged pre-filters', 'Low feed pressure or cold water', 'Tank pre-charge or membrane fouling'], stop: ['Leaks at fittings that do not stop after reseating'], guide: '/problems/slow-ro-water-output' } ] },
      sep: { label: 'Septic system', pro: 'Find a licensed septic professional', syms: [
        { title: 'Slow drains or gurgling', checks: ['Note whether one fixture or the whole house is slow.', 'Reduce water use — spread out laundry and showers.', 'Look (from a distance) for wet, spongy or unusually green areas over the drain field.'], causes: ['Tank due for pumping', 'Clogged effluent filter or line', 'Drain field stress or failure'], stop: ['Odors, wet areas or slow drains persist', 'Anyone suggests opening the tank without a professional'], guide: '/problems/septic-drainage-problems' },
        { title: 'Sewage backing up into the house', checks: ['Stop using water immediately.', 'Keep people and pets away from affected areas.'], causes: ['Full tank or blocked outlet', 'Blocked house sewer line', 'Failed drain field'], stop: ['Always — sewage exposure is a health hazard'], guide: '/problems/septic-backup', urgent: 'Sewage contains pathogens. Do not clean up without protection or enter a tank or pit.' } ] }
    };
    const s = this.state, cur = D[s.eq];
    const sym = cur.syms[Math.min(s.sym, cur.syms.length - 1)];
    return {
      eqs: Object.keys(D).map(k => { const on = k === s.eq; return { label: D[k].label, sel: on ? 'true' : 'false', border: on ? '#1F4E5F' : '#E2E8F0', bg: on ? '#F0F9FF' : '#FFFFFF', pick: () => this.setState({ eq: k, sym: 0 }) }; }),
      syms: cur.syms.map((m, i) => { const on = i === s.sym; return { label: m.title, sel: on ? 'true' : 'false', border: on ? '#1F4E5F' : '#E2E8F0', bg: on ? '#F0F9FF' : '#FFFFFF', pick: () => this.setState({ sym: i }) }; }),
      r: { title: sym.title, checks: sym.checks, causes: sym.causes, stop: sym.stop, guide: sym.guide, urgent: !!sym.urgent, urgentText: sym.urgent || '', pro: cur.pro }
    };
  }
}

export default Component;
