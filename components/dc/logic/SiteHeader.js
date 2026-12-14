// @generated from source/canvas/SiteHeader.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

const MENU = [
  ['filtration', 'Water Filtration', 'hub-water-filtration.dc.html', [['Whole-House Filters','bg-whole-house-filters.dc.html'],['Reverse Osmosis Systems','bg-reverse-osmosis.dc.html'],['Water Softeners','bg-water-softeners.dc.html'],['Best Water Softener Guide','soft-best-water-softener.dc.html'],['Under-Sink Carbon Filters','filt-under-sink-carbon.dc.html'],['UV Disinfection','tr-uv-disinfection.dc.html'],['PFAS Filtration','filt-pfas.dc.html'],['Changing Filter Cartridges','filt-cartridge-replacement.dc.html']]],
  ['well', 'Well Water', 'HubWell.dc.html', [['How a Private Well Works','well-anatomy.dc.html'],['Pressure Tanks','well-pressure-tanks.dc.html'],['Well Pump Repair','well-pump-repair.dc.html'],['Submersible vs Jet Pumps','well-submersible-vs-jet.dc.html'],['Shock Chlorination','well-shock-chlorination.dc.html'],['Annual Well Inspection','well-annual-inspection.dc.html'],['No Water From the Well','Troubleshoot.dc.html']]],
  ['septic', 'Septic Systems', 'hub-septic.dc.html', [['How Septic Systems Work','sep-how-it-works.dc.html'],['Septic Pumping','sep-pumping.dc.html'],['Septic Tank Sizes','sep-tank-sizes.dc.html'],['Septic Warning Signs','prob-septic-warning-signs.dc.html'],['Drain Field Failure','sep-drain-field-failure.dc.html'],['Septic Installation Cost','cost-septic-installation.dc.html'],['Buying a Home With Septic','sep-home-buying.dc.html']]],
  ['quality', 'Water Quality', 'hub-water-quality.dc.html', [['Hard Water','wq-hardness.dc.html'],['Iron & Manganese','Guide.dc.html'],['Lead in Drinking Water','wq-lead.dc.html'],['Nitrate','wq-nitrate.dc.html'],['Arsenic','wq-arsenic.dc.html'],['Test Kits vs Certified Labs','wq-test-kits-vs-labs.dc.html'],['Reading a Lab Report','wq-read-lab-report.dc.html'],['EPA Drinking Water Standards','wq-epa-standards.dc.html'],['PFAS Limits (PFOA & PFOS)','wq-pfas-limits.dc.html']]],
  ['maintenance', 'Maintenance', 'hub-maintenance.dc.html', [['Maintenance Planner','tool-maint-planner.dc.html'],['Septic Maintenance Guide','sep-maintenance-guide.dc.html'],['Water Heater Maintenance','home-wh-maintenance.dc.html'],['Sump Pumps','home-sump-pumps.dc.html'],['Sewer Line Cleaning','home-sewer-cleaning.dc.html'],['Cost Guides','hub-costs.dc.html'],['Problems & Troubleshooting','hub-problems.dc.html']]],
  ['products', 'Products', 'hub-products.dc.html', [['Brita','brand-brita.dc.html'],['PUR','brand-pur.dc.html'],['Culligan','brand-culligan.dc.html'],['Aquasana','brand-aquasana.dc.html'],['SpringWell','brand-springwell.dc.html'],['Pentair Big Blue','brand-pentair-big-blue.dc.html'],['Refrigerator Filters by Brand','filt-fridge-brands.dc.html']]],
  ['tools', 'Tools & Calculators', 'ToolsHub.dc.html', [['Water Softener Sizing','SoftenerCalc.dc.html'],['Pressure Tank Drawdown','TankDrawdown.dc.html'],['Well Pump Sizing','tool-well-pump.dc.html'],['Septic Tank Size','tool-septic-size.dc.html'],['RO Performance Analyzer','ROAnalyzer.dc.html'],['Water Test Analyzer','ReportAnalyzer.dc.html'],['Softener Salt Calculator','tool-salt.dc.html']]],
  ['resources', 'Resources', 'hub-states.dc.html', [['50-State Directory','hub-states.dc.html'],['ZIP Water Lookup & Pros','LocalLookup.dc.html'],['My Water Records','Dashboard.dc.html'],['Learning Center','hub-learn.dc.html'],['Calculation Methodology','Methodology.dc.html'],['Editorial Policy','trust-editorial-policy.dc.html'],['About Us','trust-about.dc.html']]]
];
class Component extends DCLogic {
  renderVals() {
    const active = this.props.active ?? 'tools';
    const menu = MENU.map(([k, label, href, links]) => ({ label, href, cur: k === active ? 'page' : null, links: links.map(([l, h]) => ({ label: l, href: h })) }));
    const raw = this.props.crumbs ?? 'Home=Main.dc.html|Tools=ToolsHub.dc.html|Water Softener Sizing Calculator';
    const parts = raw ? raw.split('|') : [];
    const crumbs = parts.map((p, i) => {
      const [label, href] = p.split('=');
      const last = i === parts.length - 1;
      return { label, href: href || '#', link: !last, last, cur: last ? 'page' : null };
    });
    return { menu, homeCur: active === 'home' ? 'page' : null, crumbs, hasCrumbs: parts.length > 1, noSubmit: (e) => e.preventDefault() };
  }
}

export default Component;
