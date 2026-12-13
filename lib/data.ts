/* ------------------------------------------------------------------ */
/* Site data: hubs, guide topics, 28 tools, brands, states.            */
/* No invented prices, rankings, reviews, credentials or local data.   */
/* ------------------------------------------------------------------ */

export const SITE = {
  name: "Water Filtration & Maintenance",
  domain: "WaterFiltrationMaintenance.com",
  url: "https://waterfiltrationmaintenance.com",
  tagline: "Home water, private well & septic systems for US homeowners",
};

export type FieldType = "number" | "select" | "checkbox" | "text" | "date";
export interface ToolField {
  name: string;
  label: string;
  type: FieldType;
  unit?: string;
  def?: number | string | boolean;
  min?: number;
  max?: number;
  step?: number;
  options?: { value: string; label: string }[];
  help?: string;
  required?: boolean;
}
export interface Tool {
  slug: string;
  title: string;
  short: string;
  category: "Filtration" | "Water Quality" | "Well Systems" | "Septic" | "Maintenance" | "Comparison" | "Cost";
  advanced?: boolean;
  intro: string;
  methodology: string;
  limitations: string;
  diagram?: string;
  diagramCaption?: string;
  fields: ToolField[];
  related: string[]; // tool slugs or /paths
}

const n = (name: string, label: string, def: number, unit = "", extra: Partial<ToolField> = {}): ToolField =>
  ({ name, label, type: "number", def, unit, min: 0, step: "any" as unknown as number, required: true, ...extra });
const sel = (name: string, label: string, def: string, options: [string, string][], extra: Partial<ToolField> = {}): ToolField =>
  ({ name, label, type: "select", def, options: options.map(([value, l]) => ({ value, label: l })), ...extra });
const chk = (name: string, label: string, def = false): ToolField => ({ name, label, type: "checkbox", def });
const txt = (name: string, label: string, def = ""): ToolField => ({ name, label, type: "text", def });

export const TOOLS: Tool[] = [
  {
    slug: "water-softener-size-calculator", title: "Water Softener Size Calculator",
    short: "Size a softener in grains from household size, hardness, iron and manganese.",
    category: "Filtration",
    intro: "Enter your household size and measured water hardness to estimate daily grain load and the softener capacity (in grains) that regenerates on a sensible cycle.",
    methodology: "Daily grain load = people × gallons per person per day × compensated hardness. Compensated hardness adds about 4 grains per gallon (gpg) for each 1 mg/L of iron and about 2 gpg for each 1 mg/L of manganese, a common industry allowance. Recommended capacity targets roughly 7 days between regenerations, rounded up to a standard tank size. The 75 gal/person/day figure is an adjustable starting assumption, not a measurement of your home.",
    limitations: "Preliminary sizing only. Confirm hardness with a real test, check peak flow rate (service flow) separately, and follow the manufacturer's sizing table for the exact model. Very high iron, manganese, or sulfur usually needs dedicated treatment before a softener.",
    diagram: "/diagrams/softener-regeneration.svg",
    diagramCaption: "Ion-exchange softener: service, backwash, brine draw and regeneration cycle.",
    fields: [
      n("people", "People in household", 4, "people", { min: 1, max: 30 }),
      n("gallonsPerPerson", "Water use per person per day", 75, "gal/day", { min: 20, max: 200, help: "75 gal is a common planning assumption. Lower it for efficient fixtures." }),
      n("hardnessGpg", "Water hardness", 10, "grains per gallon (gpg)", { min: 0, max: 100, help: "From a test kit or lab report. 1 gpg = 17.1 mg/L (ppm)." }),
      n("ironMgL", "Iron (optional)", 0, "mg/L", { required: false }),
      n("manganeseMgL", "Manganese (optional)", 0, "mg/L", { required: false }),
    ],
    related: ["water-softener-salt-calculator", "water-hardness-converter", "/water-filtration/water-softeners"],
  },
  {
    slug: "water-softener-salt-calculator", title: "Water Softener Salt Consumption Calculator",
    short: "Estimate monthly and yearly salt use, 40-lb bags and running cost.",
    category: "Maintenance",
    intro: "Estimate how much salt your softener will use based on capacity, hardness, household size and the salt dose (efficiency) setting.",
    methodology: "Regenerations per year = annual grain load ÷ usable capacity per regeneration. Salt per regeneration is estimated from the dose setting: high-efficiency settings use roughly 6 lb of salt per 20,000 grains regenerated, standard about 9 lb, and maximum-capacity about 15 lb. These are planning approximations; your control valve's programmed dose is the real number.",
    limitations: "Actual use depends on the programmed salt dose, brine refill time, water temperature and how much capacity you actually use before regeneration. Check the salt level monthly regardless of any estimate.",
    fields: [
      n("capacityGrains", "Softener capacity", 32000, "grains", { min: 8000, max: 120000 }),
      n("hardnessGpg", "Water hardness", 10, "gpg"),
      n("people", "People in household", 4, "people", { min: 1 }),
      n("gallonsPerPerson", "Water use per person per day", 75, "gal/day"),
      sel("efficiency", "Salt dose setting", "standard", [["efficient", "High efficiency (low salt dose)"], ["standard", "Standard"], ["max", "Maximum capacity (high salt dose)"]]),
      n("bagPrice", "Price per 40-lb bag (your local price)", 7, "USD", { required: false, help: "Enter what you actually pay. We do not publish prices." }),
    ],
    related: ["water-softener-size-calculator", "/maintenance/softener-salt-and-brine-tank"],
  },
  {
    slug: "water-hardness-converter", title: "Water Hardness & Unit Converter",
    short: "Convert hardness between grains per gallon, ppm and mg/L, with classification.",
    category: "Water Quality",
    intro: "Convert a hardness reading between grains per gallon (gpg), parts per million (ppm) and milligrams per litre (mg/L), and see how it classifies.",
    methodology: "1 grain per gallon = 17.1 mg/L as calcium carbonate. For dilute drinking water, mg/L and ppm are effectively equal. Classification follows the commonly used USGS scale: 0–60 mg/L soft, 61–120 moderately hard, 121–180 hard, above 180 very hard.",
    limitations: "Hardness classification scales vary slightly between organisations. A converter cannot tell you whether you need a softener — that depends on your fixtures, water heater and tolerance for scale.",
    fields: [
      n("value", "Hardness value", 10),
      sel("from", "Convert from", "gpg", [["gpg", "Grains per gallon (gpg)"], ["ppm", "Parts per million (ppm)"], ["mgL", "Milligrams per litre (mg/L)"]]),
    ],
    related: ["water-softener-size-calculator", "/water-quality-testing/water-hardness"],
  },
  {
    slug: "household-water-usage-calculator", title: "Household Water Usage Calculator",
    short: "Estimate daily, monthly and annual household water demand.",
    category: "Water Quality",
    intro: "Build a demand estimate from occupants and fixture use. Useful before sizing filtration, a well pump, storage, or a septic system.",
    methodology: "Each use is multiplied by a typical volume: shower 2.0 gal/min (modern showerheads are rated at or below 2.5 gpm), toilet 1.6 gal/flush (older toilets up to 3.5+), dishwasher about 6 gal/load, washing machine about 20 gal/load for a modern HE machine. Adjust the counts to your real routine.",
    limitations: "Planning estimate only. Leaks, guests, irrigation and seasonal use can change real demand a lot. Your water bill or a meter reading beats any calculator.",
    fields: [
      n("people", "People in household", 4, "people", { min: 1 }),
      n("showersPerDay", "Showers per day (whole house)", 4),
      n("showerMinutes", "Average shower length", 8, "minutes"),
      n("flushesPerPerson", "Toilet flushes per person per day", 5),
      n("dishwasherLoads", "Dishwasher loads per week", 5),
      n("laundryLoads", "Laundry loads per week", 6),
      n("irrigationGallons", "Outdoor / irrigation use per week (optional)", 0, "gal", { required: false }),
    ],
    related: ["peak-flow-pipe-sizing-calculator", "well-storage-cistern-calculator", "septic-tank-size-calculator"],
  },
  {
    slug: "peak-flow-pipe-sizing-calculator", title: "Peak Flow Rate & Pipe Sizing Calculator",
    short: "Estimate simultaneous-use peak flow (GPM) and a sensible main pipe size.",
    category: "Filtration",
    intro: "Filtration and softeners must be sized for peak flow, not average use. Add up the fixtures that realistically run at the same time.",
    methodology: "Fixture flow allowances: shower 2.0 gpm, bath faucet 2.5 gpm, kitchen faucet 2.2 gpm, toilet refill 2.5 gpm, washing machine 3.5 gpm, dishwasher 2.5 gpm, hose bib 5 gpm. Peak flow is the sum for simultaneous use. Pipe guidance targets keeping velocity in a reasonable residential range; it is not a substitute for fixture-unit (Hunter curve) design.",
    limitations: "Preliminary only — not a professional hydraulic design. Local plumbing code, actual pipe material/length and available pressure govern final sizing.",
    fields: [
      n("showers", "Showers running at once", 2),
      n("bathFaucets", "Bathroom faucets at once", 1),
      n("kitchenFaucets", "Kitchen faucets at once", 1),
      n("toilets", "Toilets refilling at once", 1),
      n("washingMachines", "Washing machines filling", 1),
      n("dishwashers", "Dishwashers running", 0),
      n("hoseBibs", "Hose bibs / outdoor taps", 0),
    ],
    related: ["household-water-usage-calculator", "/water-filtration/whole-house-water-filters"],
  },
  {
    slug: "water-pressure-head-loss-calculator", title: "Water Pressure & Static Head Loss Calculator",
    short: "Pressure lost to elevation (0.433 psi/ft) plus estimated pipe friction.",
    category: "Well Systems",
    intro: "Work out how much pressure you lose lifting water uphill and pushing it through pipe — essential for well systems, booster pumps and upstairs fixtures.",
    methodology: "Static loss = elevation rise × 0.433 psi per foot. Friction loss uses the Hazen–Williams equation with a roughness coefficient for the pipe material you select, applied to straight pipe length plus an allowance for fittings.",
    limitations: "Friction estimates depend on real internal diameter, pipe condition and fitting count. Measure pressure with a gauge at the fixture for decisions that matter.",
    fields: [
      n("startPressure", "Starting pressure", 60, "psi"),
      n("elevationRise", "Elevation rise to fixture", 20, "feet"),
      n("pipeLength", "Pipe length", 100, "feet"),
      n("flowGpm", "Flow rate", 8, "gpm"),
      sel("pipe", "Pipe size & material", "pex1", [
        ["pex075", "3/4\" PEX"], ["pex1", "1\" PEX"], ["pex125", "1-1/4\" PEX"],
        ["copper075", "3/4\" copper"], ["copper1", "1\" copper"],
        ["pvc1", "1\" PVC"], ["pvc125", "1-1/4\" PVC"],
      ]),
      n("fittings", "Number of elbows / fittings (allowance)", 8),
    ],
    related: ["well-pump-sizing-calculator", "/well-systems/pressure-tanks-and-switches"],
  },
  {
    slug: "well-pump-sizing-calculator", title: "Well Pump Horsepower & Sizing Calculator",
    short: "Total dynamic head and required pump capacity for a private well.",
    category: "Well Systems",
    intro: "Estimate total dynamic head (TDH) and the flow your pump must deliver at that head, so you can read a manufacturer pump curve correctly.",
    methodology: "TDH = pumping water level depth + elevation to the pressure tank + pressure head (desired psi × 2.31 ft/psi) + friction allowance. Required capacity is your peak demand. Horsepower is shown only as a rough band — a pump is selected from its published curve at your TDH and GPM, never from depth alone.",
    limitations: "You need the real pumping (drawdown) water level, not just total well depth, plus well yield. Final selection must use the manufacturer's curve and a licensed well contractor where required.",
    diagram: "/diagrams/whole-house-well-treatment-train.svg",
    diagramCaption: "Where the pump, pressure tank and treatment equipment sit in a typical well system.",
    fields: [
      n("pumpingLevel", "Pumping water level (depth while running)", 120, "feet"),
      n("elevation", "Elevation from wellhead to pressure tank", 10, "feet"),
      n("desiredPressure", "Desired pressure at tank (cut-out)", 60, "psi"),
      n("peakGpm", "Peak household demand", 10, "gpm"),
      n("frictionAllowance", "Friction allowance", 15, "feet of head"),
      sel("pumpType", "Pump type you are considering", "submersible", [["submersible", "Submersible"], ["jet", "Jet pump (shallow / convertible)"]]),
    ],
    related: ["pressure-tank-drawdown-calculator", "/well-systems/well-pumps"],
  },
  {
    slug: "pressure-tank-drawdown-calculator", title: "Well Pressure Tank Drawdown Calculator",
    short: "Usable gallons per cycle at 30/50, 40/60 or 50/70 psi switch settings.",
    category: "Well Systems",
    intro: "A pressure tank's label size is not its usable water. Calculate real drawdown between pump cut-in and cut-out.",
    methodology: "Drawdown uses Boyle's law on the air charge: usable fraction = pre-charge pressure (absolute) × (1/cut-in absolute − 1/cut-out absolute). Pre-charge is assumed 2 psi below cut-in, the standard setup. Pump run time = drawdown ÷ (pump delivery − household draw), shown with no household draw as the best case.",
    limitations: "Assumes a correctly pre-charged bladder/diaphragm tank. A waterlogged tank or wrong pre-charge will draw down far less — check pre-charge with the pump off and system drained.",
    diagram: "/diagrams/pressure-tank-cutaway.svg",
    diagramCaption: "Pressure tank cutaway: bladder, pre-charge valve, pressure switch and tank tee.",
    fields: [
      n("tankGallons", "Tank total volume (label size)", 44, "gallons"),
      sel("switchSetting", "Pressure switch setting", "40-60", [["30-50", "30 / 50 psi"], ["40-60", "40 / 60 psi"], ["50-70", "50 / 70 psi"]]),
      n("pumpGpm", "Pump delivery rate", 10, "gpm"),
    ],
    related: ["well-pump-sizing-calculator", "/well-systems/pressure-tanks-and-switches"],
  },
  {
    slug: "well-storage-cistern-calculator", title: "Well Water Storage & Cistern Calculator",
    short: "Storage needed when well recovery is slower than household demand.",
    category: "Well Systems",
    intro: "If your well recovers slowly, atmospheric storage plus a booster pump can bridge peak demand. Estimate the storage volume required.",
    methodology: "Daily deficit = daily demand − (recovery rate × minutes pumped per day at a sustainable duty cycle). Peak buffer covers your busiest hours. Recommended storage is the larger of the daily-deficit reserve and the peak buffer, with a safety margin you choose.",
    limitations: "Recovery rate must come from a proper well yield test. Storage tanks need sanitary vents, overflow, freeze protection and disinfection planning — involve a well contractor.",
    fields: [
      n("recoveryGpm", "Well recovery rate", 2, "gpm"),
      n("dailyDemand", "Daily household demand", 300, "gallons/day"),
      n("peakHours", "Peak-use period length", 3, "hours"),
      n("peakGpm", "Demand during peak period", 8, "gpm"),
      n("reserveDays", "Reserve you want stored", 1, "days"),
    ],
    related: ["household-water-usage-calculator", "/well-systems/well-storage-and-cisterns"],
  },
  {
    slug: "well-drilling-cost-calculator", title: "Well Drilling & Installation Cost Estimator",
    short: "Itemised estimate from your depth and your local per-foot rate.",
    category: "Cost",
    intro: "Build an itemised drilling estimate using rates you enter from local quotes. We do not publish national prices — drilling costs are intensely local.",
    methodology: "Total = (depth × your per-foot drilling rate) + casing + pump + pressure tank + trenching/electrical + permits/fees you enter. Every rate is yours; the tool only does the arithmetic and shows the breakdown.",
    limitations: "Get at least two written quotes from licensed drillers. Geology, casing requirements, grouting, permits and water quality treatment can change the real price substantially.",
    fields: [
      n("depthFeet", "Planned well depth", 200, "feet"),
      n("ratePerFoot", "Drilling rate from your quote", 35, "USD/foot"),
      n("casingCost", "Casing, screen & grout", 1500, "USD"),
      n("pumpCost", "Pump, drop pipe & wire", 1800, "USD"),
      n("tankCost", "Pressure tank & controls", 700, "USD"),
      n("trenchingCost", "Trenching, plumbing & electrical", 1200, "USD"),
      n("permitCost", "Permits & fees", 300, "USD"),
    ],
    related: ["/well-systems/well-drilling-and-installation-cost", "/professionals"],
  },
  {
    slug: "septic-tank-size-calculator", title: "Septic Tank Size Calculator",
    short: "Preliminary tank capacity from bedrooms and household size.",
    category: "Septic",
    intro: "Estimate a preliminary septic tank capacity. Final sizing is set by your state/county code and a site evaluation — this is a planning starting point.",
    methodology: "Uses the widely used bedroom-based planning table (2 BR ≈ 750 gal, 3 BR ≈ 1,000 gal, 4 BR ≈ 1,250 gal, 5 BR ≈ 1,500 gal, +250 gal per extra bedroom) and cross-checks against occupants at roughly 75 gal/person/day with about 2 days of retention. A garbage disposal adds an allowance. Your local code table overrides this estimate.",
    limitations: "Never permit-ready design. Soil evaluation, setbacks, groundwater, system type and local regulations determine the approved system. Work with a licensed designer/installer and your health department.",
    diagram: "/diagrams/septic-system-cross-section.svg",
    diagramCaption: "Conventional septic system: tank layers, baffles, distribution box and drain field.",
    fields: [
      n("bedrooms", "Bedrooms", 3, "", { min: 1, max: 12 }),
      n("occupants", "Occupants", 4, "people", { min: 1 }),
      chk("garbageDisposal", "Garbage disposal fitted"),
      chk("highWaterUse", "High water use (large tubs, frequent guests, home business)"),
    ],
    related: ["septic-pumping-frequency-calculator", "septic-drain-field-calculator", "/septic-systems/septic-tank-sizing"],
  },
  {
    slug: "septic-pumping-frequency-calculator", title: "Septic Tank Pumping Frequency Calculator",
    short: "How often to pump based on tank size, occupants and disposal use.",
    category: "Septic",
    intro: "Estimate a sensible pumping interval. Regular pumping is the single cheapest way to protect a drain field.",
    methodology: "Based on the standard planning approach used in EPA homeowner guidance: interval shortens as occupants rise and tank size falls; a garbage disposal increases solids loading. The tool interpolates a base interval from tank size and occupants, then adjusts for disposal use, and reports when the next pump-out is due from your last service.",
    limitations: "Only an inspection measuring scum and sludge layers tells you the true condition. Pump sooner if solids approach the outlet baffle, and follow any stricter local requirement.",
    fields: [
      n("tankGallons", "Tank capacity", 1000, "gallons"),
      n("occupants", "Occupants", 4, "people", { min: 1 }),
      chk("garbageDisposal", "Garbage disposal fitted"),
      n("yearsSincePumped", "Years since last pumping", 2, "years"),
    ],
    related: ["septic-maintenance-planner", "/septic-systems/septic-tank-pumping"],
  },
  {
    slug: "septic-drain-field-calculator", title: "Septic Drain Field Sizing Calculator",
    short: "Preliminary absorption area from daily flow and soil loading rate.",
    category: "Septic",
    intro: "Estimate preliminary drain-field absorption area. Real design requires a soil/site evaluation by a licensed professional.",
    methodology: "Absorption area = design daily flow ÷ soil application rate. Design flow is estimated from bedrooms (commonly 120–150 gal/bedroom/day in many codes). Soil application rates shown are illustrative planning bands by soil texture — your perc test and local code table govern.",
    limitations: "Preliminary only. Perc tests, seasonal high water table, setbacks, reserve area and local code decide the permitted field. Never build from this estimate.",
    diagram: "/diagrams/septic-system-cross-section.svg",
    diagramCaption: "Effluent flows from the tank through a distribution box to drain-field trenches.",
    fields: [
      n("bedrooms", "Bedrooms", 3, "", { min: 1, max: 12 }),
      n("flowPerBedroom", "Design flow per bedroom (your code value)", 150, "gal/day"),
      sel("soil", "Soil texture (planning band)", "loam", [
        ["sand", "Sand / loamy sand (fast)"], ["sandyloam", "Sandy loam"], ["loam", "Loam"],
        ["clayloam", "Clay loam (slow)"], ["clay", "Clay (very slow — often unsuitable)"],
      ]),
      n("trenchWidth", "Trench width", 3, "feet"),
    ],
    related: ["septic-tank-size-calculator", "/septic-systems/drain-fields"],
  },
  {
    slug: "ro-recovery-wastewater-calculator", title: "Reverse Osmosis Recovery & Wastewater Calculator",
    short: "Pure-water output, reject water and recovery percentage for an RO system.",
    category: "Filtration",
    intro: "See how much water your reverse osmosis system sends to drain for every gallon of purified water it makes.",
    methodology: "Recovery % = permeate ÷ (permeate + concentrate) × 100. Enter measured permeate and drain flow, or use the membrane's rated ratio. Daily wastewater scales with how much purified water you actually use. Cold feed water and low pressure reduce permeate flow and recovery.",
    limitations: "Manufacturer ratios are measured at stated test pressure/temperature. Measure your own drain flow with a jug and timer for a real figure.",
    diagram: "/diagrams/ro-five-stage-flow.svg",
    diagramCaption: "Five-stage RO flow: sediment, carbon, membrane, tank and polishing filter.",
    fields: [
      n("permeateGpd", "Purified water you use per day", 3, "gallons/day"),
      n("ratioReject", "Reject water per 1 gallon purified", 3, "gallons", { help: "Traditional tank RO is often about 3–4:1; efficient systems can be near 1:1. Check your manual." }),
      chk("permeatePump", "Permeate pump fitted (improves recovery)"),
      n("waterCostPer1000", "Your water + sewer cost per 1,000 gal (optional)", 0, "USD", { required: false }),
    ],
    related: ["ro-performance-analyzer", "/water-filtration/reverse-osmosis-systems"],
  },
  {
    slug: "filter-replacement-interval-calculator", title: "Water Filter Replacement Interval Calculator",
    short: "Replacement date from rated capacity and your actual usage, with calendar download.",
    category: "Maintenance",
    intro: "Turn a cartridge's rated capacity into a real replacement date for your household, then download a calendar reminder (.ics).",
    methodology: "Days of life = rated capacity (gallons) ÷ your daily filtered-water use, capped at the manufacturer's maximum time in service. Incoming water quality (sediment, chlorine) can shorten real life — pressure drop and taste change are also replacement signals.",
    limitations: "Manufacturer instructions for your exact cartridge always take priority over this estimate. Never extend a cartridge beyond its rated life for health-related contaminants.",
    fields: [
      n("ratedGallons", "Cartridge rated capacity", 1000, "gallons"),
      n("dailyUse", "Filtered water used per day", 5, "gallons/day"),
      n("maxMonths", "Manufacturer max months in service", 6, "months"),
      { name: "installDate", label: "Install date", type: "date", def: "" },
    ],
    related: ["maintenance-planner", "filter-compatibility-finder", "/maintenance/filter-cartridge-replacement"],
  },
  {
    slug: "filter-lifecycle-cost-calculator", title: "Filter & System Lifecycle Cost Calculator",
    short: "1, 5 and 10-year total cost of ownership and cost per gallon.",
    category: "Cost",
    intro: "The purchase price is the small part. Compare systems on total cost of ownership using your own prices.",
    methodology: "Total = purchase + installation + (annual cartridges/parts + annual service + annual water/salt/energy you enter) × years. Cost per gallon divides by your annual filtered volume. All prices are entered by you — we publish no prices.",
    limitations: "Excludes repairs and price inflation. Use quotes and the manufacturer's replacement schedule for the exact model.",
    fields: [
      n("purchase", "System purchase price (your quote)", 600, "USD"),
      n("installation", "Installation cost", 250, "USD"),
      n("annualCartridges", "Cartridges / media per year", 120, "USD/year"),
      n("annualService", "Service, salt, energy per year", 60, "USD/year"),
      n("annualGallons", "Filtered water per year", 2000, "gallons/year"),
    ],
    related: ["total-cost-of-ownership-comparison", "side-by-side-comparison"],
  },

  /* ---------------- Advanced tools ---------------- */
  {
    slug: "water-quality-report-analyzer", title: "Water Quality Report Analyzer", advanced: true,
    short: "Compare your test results against EPA MCL / SMCL reference levels.",
    category: "Water Quality",
    intro: "Enter results from a lab report or Consumer Confidence Report. Each parameter is compared with the US EPA maximum contaminant level (MCL, health-based) or secondary MCL (SMCL, aesthetic/operational). Leave fields blank if not tested.",
    methodology: "Reference levels: lead action level 15 ppb, nitrate (as N) MCL 10 mg/L, arsenic MCL 10 ppb, copper action level 1.3 mg/L, fluoride MCL 4 mg/L, TDS SMCL 500 mg/L, iron SMCL 0.3 mg/L, manganese SMCL 0.05 mg/L, chloride SMCL 250 mg/L, sulfate SMCL 250 mg/L, pH SMCL range 6.5–8.5. Units: mg/L ≈ ppm; ppb = µg/L; hardness 1 gpg = 17.1 mg/L.",
    limitations: "This tool compares numbers with federal reference levels. It does not diagnose health risk and cannot declare water 'safe'. Private wells are not regulated by EPA MCLs — they are used here as health reference benchmarks. Discuss exceedances with your state drinking-water program or a certified lab.",
    fields: [
      n("leadPpb", "Lead", 0, "ppb (µg/L)", { required: false }),
      n("nitrateMgL", "Nitrate (as nitrogen)", 0, "mg/L", { required: false }),
      n("arsenicPpb", "Arsenic", 0, "ppb (µg/L)", { required: false }),
      n("copperMgL", "Copper", 0, "mg/L", { required: false }),
      n("fluorideMgL", "Fluoride", 0, "mg/L", { required: false }),
      n("tdsMgL", "Total dissolved solids (TDS)", 0, "mg/L", { required: false }),
      n("ironMgL", "Iron", 0, "mg/L", { required: false }),
      n("manganeseMgL", "Manganese", 0, "mg/L", { required: false }),
      n("hardnessGpg", "Hardness", 0, "gpg", { required: false }),
      n("ph", "pH", 0, "", { required: false }),
      chk("coliformPresent", "Total coliform detected"),
      chk("ecoliPresent", "E. coli detected"),
    ],
    related: ["well-testing-planner", "/water-quality-testing/water-test-kits-and-labs"],
  },
  {
    slug: "smart-treatment-builder", title: "Smart Water Treatment System Builder", advanced: true,
    short: "A guided treatment sequence matched to your source and test results.",
    category: "Filtration",
    intro: "Answer a few questions about your water source and confirmed problems. The builder proposes a treatment sequence in the correct order, with what each stage can and cannot do.",
    methodology: "Stages are ordered the way installers sequence them: sediment first, then iron/sulfur oxidation, softening, carbon, UV disinfection, and point-of-use RO last. Only problems you confirm (ideally from a test) add stages — no universal setup is recommended.",
    limitations: "A starting framework, not a design. Size each stage for flow and contaminant load, verify with a real water test, and have well/septic-adjacent work checked by a licensed professional.",
    diagram: "/diagrams/whole-house-well-treatment-train.svg",
    diagramCaption: "Example treatment train order for a private well home.",
    fields: [
      sel("source", "Water source", "well", [["well", "Private well"], ["city", "City / municipal water"]]),
      n("people", "People in household", 4, "people", { min: 1 }),
      chk("sediment", "Sediment / grit / cloudy water"),
      chk("hardness", "Hard water (scale, spots) confirmed"),
      chk("iron", "Iron staining (orange/red)"),
      chk("sulfur", "Rotten-egg sulfur odor"),
      chk("chlorine", "Chlorine taste/odor (city water)"),
      chk("bacteria", "Bacteria concern / coliform history"),
      chk("drinking", "Want purified drinking water at one tap"),
      sel("maintenance", "Maintenance preference", "medium", [["low", "As little as possible"], ["medium", "Occasional cartridge / salt"], ["high", "Fine with regular upkeep"]]),
    ],
    related: ["water-quality-report-analyzer", "water-softener-size-calculator", "/treatment-technologies"],
  },
  {
    slug: "filter-compatibility-finder", title: "Filter Compatibility & Cross-Reference Finder", advanced: true,
    short: "Match cartridge dimensions and housing size to replacement categories.",
    category: "Maintenance",
    intro: "Enter your housing size and cartridge dimensions. The finder identifies the standard cartridge family — then you verify the exact part number against the manufacturer's documentation.",
    methodology: "Standard families: 10\"×2.5\" slim, 10\"×4.5\" Big Blue, 20\"×2.5\", 20\"×4.5\" Big Blue, plus under-sink inline and RO membrane sizes (e.g. 1812/2012). Matching is by measured length/diameter and connection type.",
    limitations: "Similar dimensions alone do NOT prove compatibility. End-cap style, O-rings, flow rating, micron rating and certification scope must match. Always confirm the OEM part number or a manufacturer cross-reference before buying.",
    fields: [
      sel("housing", "Housing / system type", "bigblue10", [
        ["slim10", "10\" slim housing"], ["bigblue10", "10\" Big Blue housing"],
        ["slim20", "20\" slim housing"], ["bigblue20", "20\" Big Blue housing"],
        ["inline", "Under-sink inline cartridge"], ["ro", "RO membrane"], ["fridge", "Refrigerator filter"],
      ]),
      n("lengthIn", "Cartridge length", 10, "inches"),
      n("diameterIn", "Cartridge diameter", 4.5, "inches"),
      sel("media", "Cartridge media you need", "sediment", [
        ["sediment", "Sediment (pleated / spun)"], ["carbon-block", "Carbon block"],
        ["gac", "Granular activated carbon"], ["iron", "Iron reduction"], ["softening", "Softening / scale"],
      ]),
    ],
    related: ["filter-replacement-interval-calculator", "/brands", "/maintenance/filter-cartridge-replacement"],
  },
  {
    slug: "troubleshooting-assistant", title: "Water System Troubleshooting Assistant", advanced: true,
    short: "Safe, symptom-first checks before you call a professional.",
    category: "Maintenance",
    intro: "Pick your symptom and water source. You get safe first checks in order, what not to touch, and when to stop and call a licensed professional.",
    methodology: "Decision paths follow the same order a technician uses: confirm the symptom scope (one fixture vs whole house), check the obvious (valves, filters, power, pressure), then isolate the failing component. No step requires opening pressurised or electrical equipment.",
    limitations: "Guidance only. Never open a septic tank, work on live electrical circuits, or bypass safety controls. Sewage backup, gas odor, or no water with a medical need means call a professional now.",
    fields: [
      sel("symptom", "Main symptom", "low-pressure", [
        ["low-pressure", "Low water pressure"], ["no-water", "No water at all"],
        ["brown-water", "Brown / orange water"], ["rotten-egg", "Rotten-egg odor"],
        ["cloudy", "Cloudy / milky water"], ["slow-ro", "RO faucet slow / low output"],
        ["softener", "Softener not softening / salty taste"], ["pump-cycling", "Well pump cycling on/off rapidly"],
        ["septic-backup", "Septic backup / slow drains / gurgling"],
        ["septic-odor", "Septic odor indoors or in yard"],
      ]),
      sel("source", "Water source", "well", [["well", "Private well"], ["city", "City water"]]),
      sel("scope", "Where does it happen?", "whole", [["whole", "Whole house"], ["one", "One fixture only"], ["hot", "Hot water only"], ["cold", "Cold water only"]]),
    ],
    related: ["/troubleshooting", "/professionals"],
  },
  {
    slug: "ro-performance-analyzer", title: "RO System Performance Analyzer", advanced: true,
    short: "TDS rejection percentage from feed and product water readings.",
    category: "Filtration",
    intro: "Measure feed-water TDS and purified-water TDS with a handheld meter to estimate membrane rejection.",
    methodology: "Rejection % = ((Feed TDS − Product TDS) ÷ Feed TDS) × 100. A healthy residential membrane typically rejects roughly 90–98% of TDS under normal pressure and temperature; below about 90% is a prompt to investigate, not proof of membrane failure.",
    limitations: "TDS meters estimate dissolved solids from conductivity and are temperature-sensitive. Low feed pressure, cold water, a full storage tank or exhausted pre-filters all lower apparent rejection. Confirm with the manufacturer's test procedure.",
    diagram: "/diagrams/ro-five-stage-flow.svg",
    diagramCaption: "Where feed, permeate and concentrate streams sit in a 5-stage RO system.",
    fields: [
      n("feedTds", "Feed water TDS", 350, "ppm (mg/L)", { min: 1 }),
      n("productTds", "Purified water TDS", 25, "ppm (mg/L)"),
      n("feedPressure", "Feed pressure (optional)", 0, "psi", { required: false }),
      n("membraneAgeYears", "Membrane age (optional)", 0, "years", { required: false }),
    ],
    related: ["ro-recovery-wastewater-calculator", "/maintenance/ro-membrane-replacement"],
  },
  {
    slug: "well-testing-planner", title: "Private Well Water Testing Planner", advanced: true,
    short: "Which tests to run based on land use, plumbing age and history.",
    category: "Water Quality",
    intro: "Private well owners are responsible for their own testing. Build a test list from your property's risk factors.",
    methodology: "Baseline follows EPA/CDC private-well guidance: total coliform/E. coli and nitrates annually, plus pH/TDS and local contaminants. Added factors (agriculture, nearby septic, mining/industry, older plumbing, previous detections) add targeted tests. Context-based suggestions are labelled separately from official baseline guidance.",
    limitations: "Use a state-certified laboratory and follow its sampling instructions exactly — sampling errors are the most common cause of false results. Your state health department may recommend additional local tests.",
    fields: [
      chk("agriculture", "Farmland / fertiliser / livestock nearby"),
      chk("septicNearby", "Septic system on property or nearby"),
      chk("industry", "Mining, industry, gas station or dry cleaner nearby (now or historically)"),
      chk("oldPlumbing", "Home built before 1986 or lead solder / brass fixtures"),
      chk("previousDetection", "Previous positive bacteria or chemical detection"),
      chk("newBaby", "Infant in the home (formula feeding)"),
      chk("staining", "Staining, odor or taste problems"),
      n("yearsSinceTest", "Years since last full test", 2, "years"),
    ],
    related: ["water-quality-report-analyzer", "/water-quality-testing/private-well-testing"],
  },
  {
    slug: "septic-maintenance-planner", title: "Septic System Maintenance Planner", advanced: true,
    short: "Seasonal inspection checklist and pump-out schedule with calendar download.",
    category: "Septic",
    intro: "Generate a maintenance schedule for your septic system and download it as a calendar file (.ics).",
    methodology: "Combines the pumping interval estimate with seasonal checks: effluent filter cleaning, baffle/riser inspection, drain-field surface check, and record-keeping, following EPA SepticSmart homeowner guidance themes.",
    limitations: "Never enter a septic tank — gases can kill. Surface checks only; internal inspection and pumping belong to a licensed pumper/inspector. Follow stricter local rules where they exist.",
    diagram: "/diagrams/septic-system-cross-section.svg",
    diagramCaption: "Components your seasonal checks cover: risers, baffles, effluent filter, drain field.",
    fields: [
      n("tankGallons", "Tank capacity", 1000, "gallons"),
      n("occupants", "Occupants", 4, "people", { min: 1 }),
      chk("garbageDisposal", "Garbage disposal fitted"),
      chk("effluentFilter", "Effluent filter fitted"),
      n("yearsSincePumped", "Years since last pumping", 2, "years"),
    ],
    related: ["septic-pumping-frequency-calculator", "/septic-systems/septic-maintenance"],
  },
  {
    slug: "side-by-side-comparison", title: "Side-by-Side Product Comparison", advanced: true,
    short: "Compare up to 4 systems on your own prices, capacity and running cost.",
    category: "Comparison",
    intro: "Enter the real figures from quotes or manufacturer spec sheets for up to four systems. We supply the arithmetic — never invented specs or rankings.",
    methodology: "Five-year cost = purchase + installation + 5 × annual running cost. Cost per 1,000 gallons uses the annual volume you enter. Leave a product name blank to compare fewer than four.",
    limitations: "Compare like with like: same treated volume, same contaminant claims, and certification scope (e.g. NSF/ANSI 42 vs 53 vs 58) checked on the manufacturer's own documentation.",
    fields: [
      txt("name1", "Product 1 name", "System A"), n("price1", "Product 1 purchase + install", 900, "USD"), n("annual1", "Product 1 running cost / year", 150, "USD"), n("capacity1", "Product 1 rated capacity", 1000, "gallons"),
      txt("name2", "Product 2 name", "System B"), n("price2", "Product 2 purchase + install", 1400, "USD"), n("annual2", "Product 2 running cost / year", 90, "USD"), n("capacity2", "Product 2 rated capacity", 3000, "gallons"),
      txt("name3", "Product 3 name (optional)"), n("price3", "Product 3 purchase + install", 0, "USD", { required: false }), n("annual3", "Product 3 running cost / year", 0, "USD", { required: false }), n("capacity3", "Product 3 rated capacity", 0, "gallons", { required: false }),
      txt("name4", "Product 4 name (optional)"), n("price4", "Product 4 purchase + install", 0, "USD", { required: false }), n("annual4", "Product 4 running cost / year", 0, "USD", { required: false }), n("capacity4", "Product 4 rated capacity", 0, "gallons", { required: false }),
      n("annualGallons", "Water treated per year", 2000, "gallons/year"),
    ],
    related: ["filter-lifecycle-cost-calculator", "/products"],
  },
  {
    slug: "water-quality-risk-assessment", title: "Home Water Quality Risk Assessment", advanced: true,
    short: "Testing priorities from home age, plumbing materials and source.",
    category: "Water Quality",
    intro: "Answer questions about your home to prioritise what to test first. This is a testing-priority tool, not a health diagnosis.",
    methodology: "Points are assigned for recognised risk factors: pre-1986 plumbing (lead solder era), lead/galvanised pipe, private well without recent testing, nearby land-use risks, and no Consumer Confidence Report review for city water. Higher score = test sooner and more broadly.",
    limitations: "A low score does not mean water is safe, and a high score does not mean it is contaminated. Only a certified lab test answers that.",
    fields: [
      sel("source", "Water source", "well", [["well", "Private well"], ["city", "City water"]]),
      sel("homeAge", "Home built", "pre1986", [["pre1950", "Before 1950"], ["pre1986", "1950–1985"], ["post1986", "1986 or later"], ["unknown", "Don't know"]]),
      sel("pipe", "Main pipe material (if known)", "unknown", [["lead", "Lead"], ["galvanised", "Galvanised steel"], ["copper", "Copper"], ["pex", "PEX / plastic"], ["unknown", "Don't know"]]),
      n("yearsSinceTest", "Years since last water test (99 = never)", 5, "years"),
      chk("landUseRisk", "Agriculture / industry / fuel storage nearby"),
      chk("ccrReviewed", "City water: I have read my Consumer Confidence Report"),
      chk("symptoms", "Staining, odor, taste or particles in water"),
    ],
    related: ["well-testing-planner", "water-quality-report-analyzer"],
  },
  {
    slug: "total-cost-of-ownership-comparison", title: "Total Cost of Ownership Comparison", advanced: true,
    short: "Bottled water vs pitcher vs under-sink RO vs whole-house filtration.",
    category: "Cost",
    intro: "Compare five and ten-year costs of common drinking-water options using your own spending figures.",
    methodology: "Each option totals upfront cost plus annual running cost over 5 and 10 years. Enter what you actually spend — bottled-water delivery, pitcher cartridges, RO filters/membrane, or whole-house media/cartridges.",
    limitations: "Options treat different volumes and contaminants; cheapest is not automatically suitable. Check certified claims for the contaminants you actually need to reduce.",
    fields: [
      n("bottledMonthly", "Bottled water spend per month", 45, "USD/month"),
      n("pitcherUpfront", "Pitcher purchase", 35, "USD"), n("pitcherAnnual", "Pitcher cartridges / year", 90, "USD/year"),
      n("roUpfront", "Under-sink RO purchase + install", 450, "USD"), n("roAnnual", "RO filters + membrane / year", 110, "USD/year"),
      n("wholeUpfront", "Whole-house system purchase + install", 1600, "USD"), n("wholeAnnual", "Whole-house running cost / year", 180, "USD/year"),
    ],
    related: ["filter-lifecycle-cost-calculator", "side-by-side-comparison"],
  },
  {
    slug: "maintenance-planner", title: "Home Water Maintenance Planner", advanced: true,
    short: "One combined calendar for pump, tank, softener, filters, RO and septic.",
    category: "Maintenance",
    intro: "Select the equipment you own and when it was last serviced. Get a combined due-date list and a calendar download (.ics).",
    methodology: "Planning intervals: sediment/carbon cartridges per manufacturer (default 6 months), RO pre/post filters 6–12 months, RO membrane 2–3 years, softener salt check monthly, pressure-tank pre-charge check annually, well water test annually, septic pumping per interval estimate. Manufacturer instructions override defaults.",
    limitations: "Intervals are planning defaults, not guarantees. Water quality, usage and manufacturer schedules govern real replacement timing.",
    fields: [
      chk("sedimentFilter", "Sediment / whole-house cartridge filter"),
      chk("carbonFilter", "Carbon filter (whole-house or under-sink)"),
      chk("roSystem", "Reverse osmosis system"),
      chk("softener", "Water softener"),
      chk("wellSystem", "Private well (pump + pressure tank)"),
      chk("septicSystem", "Septic system"),
      n("monthsSinceService", "Months since last general service", 6, "months"),
    ],
    related: ["filter-replacement-interval-calculator", "home-water-dashboard"],
  },
  {
    slug: "home-water-dashboard", title: "Home Water Management Dashboard", advanced: true,
    short: "Save equipment, tests and maintenance records in your browser. No account.",
    category: "Maintenance",
    intro: "Keep a private record of your equipment, test results, filter changes and septic pumping. Everything is stored only in this browser (localStorage) — nothing is uploaded.",
    methodology: "Records are saved to your browser's local storage on this device. Export a JSON backup before clearing browser data or switching devices.",
    limitations: "Local storage is not backed up by us and disappears if you clear site data. Export regularly. Core tools on this site never require an account.",
    fields: [],
    related: ["maintenance-planner", "/privacy-policy"],
  },
];

export const toolBySlug = (slug: string) => TOOLS.find((t) => t.slug === slug);

/* ---------------- Hubs & guide topics ---------------- */
export interface Topic {
  slug: string; title: string; summary: string;
  keyPoints: string[]; steps?: string[]; warning?: string; tool?: string;
}
export interface Hub {
  slug: string; title: string; nav: string; icon: string; image: string;
  intro: string; topics: Topic[];
}

const T = (slug: string, title: string, summary: string, keyPoints: string[], extra: Partial<Topic> = {}): Topic =>
  ({ slug, title, summary, keyPoints, ...extra });

export const HUBS: Hub[] = [
  {
    slug: "water-filtration", title: "Water Filtration Systems", nav: "Water Filtration", icon: "💧",
    image: "/images/water-filtration/filtration-overview.svg",
    intro: "Whole-house, under-sink, countertop and point-of-use filtration explained by what each system actually treats, how it is sized, and what it costs to maintain. Start from a water test, not a sales claim.",
    topics: [
      T("whole-house-water-filters", "Whole-House Water Filters", "Point-of-entry filtration for every tap: sediment, carbon and specialty media, sized by peak flow rate.", ["Size by peak flow (GPM), not home size alone", "Sediment pre-filtration protects downstream equipment", "Carbon improves taste/odor and reduces chlorine; it does not soften water", "Check pressure drop at your peak flow before buying"], { tool: "peak-flow-pipe-sizing-calculator" }),
      T("water-softeners", "Water Softeners", "Ion-exchange softeners remove calcium and magnesium hardness. Sizing, salt use, regeneration and when you do not need one.", ["Size in grains from people × use × hardness", "Salt-based softening is the proven method for hard water", "Salt-free conditioners do not remove hardness minerals", "Very high iron usually needs treatment before the softener"], { tool: "water-softener-size-calculator", warning: "Softened water adds a small amount of sodium. If you are on a sodium-restricted diet, discuss drinking-water options with your clinician and consider a separate RO tap." }),
      T("reverse-osmosis-systems", "Reverse Osmosis Systems", "Under-sink RO for drinking water: stages, membrane rejection, wastewater ratio, tank vs tankless.", ["RO reduces many dissolved contaminants at one tap", "Recovery ratio decides wastewater per gallon purified", "Pre-filters protect the membrane; replace them on schedule", "Check NSF/ANSI 58 certification scope for specific claims"], { tool: "ro-performance-analyzer" }),
      T("under-sink-water-filters", "Under-Sink Water Filters", "Carbon and specialty under-sink filters compared with RO: flow, capacity, cartridge cost.", ["Higher flow than RO, but no membrane-level reduction", "Cartridge capacity in gallons decides real running cost", "Confirm certified claims (NSF/ANSI 42 vs 53) for your target contaminant"]),
      T("whole-house-reverse-osmosis", "Whole-House Reverse Osmosis: Do You Need It?", "True whole-house RO is rarely the right answer. When it is justified, and the whole-house filter + under-sink RO combination most homes actually need.", ["Whole-house RO wastes large volumes and needs storage + repressurisation", "Most homes: whole-house filtration/softening + RO at the kitchen tap", "Justified mainly for severe, confirmed whole-home contamination"], { warning: "Be skeptical of any seller pushing whole-house RO without a full lab test showing why point-of-use treatment is insufficient." }),
      T("sediment-filters", "Sediment Filters", "Spin-down, pleated and spun sediment filters: micron ratings, pressure drop and replacement.", ["Micron rating is a trade-off: finer = faster clogging and more pressure drop", "Spin-down filters suit heavy sand/grit loads", "Replace on pressure drop or schedule, whichever comes first"]),
      T("carbon-filters", "Carbon & Activated Carbon Filters", "GAC vs carbon block: chlorine, taste, odor, VOCs, contact time and channeling.", ["Contact time decides performance — bigger bed, better reduction", "Carbon does not remove hardness, nitrate or most dissolved salts", "Exhausted carbon can release what it captured; replace on schedule"]),
      T("uv-water-purification", "UV Water Purification", "Ultraviolet disinfection for bacteria and viruses: dose, pre-filtration, lamp replacement.", ["UV inactivates microorganisms but removes nothing", "Water must be clear first — sediment/iron block UV light", "Lamp output falls with age; replace per manufacturer (often yearly)"], { warning: "UV is not a substitute for fixing a contaminated well. Find and fix the source, then disinfect." }),
      T("filter-cartridges-and-replacement", "Filter Cartridges & Replacement Parts", "Standard sizes (10\"×2.5\", 10\"×4.5\" Big Blue, 20\"), OEM vs compatible, and verifying part numbers.", ["Measure length and diameter before ordering", "Similar size does not prove compatibility — check end caps and ratings", "Keep one spare cartridge on hand"], { tool: "filter-compatibility-finder" }),
      T("water-filter-installation", "Water Filter Installation", "Bypass valves, pressure regulation, drain and shutoff planning for a clean install.", ["Always install a bypass and isolation valves", "Regulate pressure if incoming pressure exceeds the housing rating", "Flush new carbon media per instructions before use"]),
    ],
  },
  {
    slug: "well-systems", title: "Private Well Water Systems", nav: "Well Systems", icon: "🕳️",
    image: "/images/well-systems/well-overview.svg",
    intro: "Pumps, pressure tanks, treatment and testing for private wells. Well owners are their own water utility — this section covers the equipment and the responsibilities that come with it.",
    topics: [
      T("well-pumps", "Well Pumps: Submersible vs Jet", "How submersible and jet pumps differ, and how pumps are actually selected from a performance curve.", ["Select from the manufacturer's curve at your total dynamic head and GPM", "Depth alone never decides horsepower", "Jet pumps suit shallow wells; submersibles handle deep wells"], { tool: "well-pump-sizing-calculator" }),
      T("pressure-tanks-and-switches", "Pressure Tanks & Pressure Switches", "Drawdown, pre-charge, cut-in/cut-out settings and diagnosing a waterlogged tank.", ["Usable drawdown is a fraction of label size", "Pre-charge = 2 psi below cut-in, checked drained with pump off", "Rapid pump cycling usually means lost air charge or a failed bladder"], { tool: "pressure-tank-drawdown-calculator" }),
      T("well-water-filtration", "Well Water Filtration", "Treatment trains for sediment, iron, sulfur, hardness and bacteria — in the correct order.", ["Order matters: sediment → iron/sulfur → softener → carbon → UV → RO tap", "Test first; well water chemistry decides the train", "Oxidation + filtration handles most iron/sulfur problems"]),
      T("iron-and-sulfur-removal", "Iron & Sulfur Removal", "Ferrous vs ferric iron, iron bacteria, hydrogen sulfide odor, and oxidation filtration.", ["Clear water that turns orange on standing = dissolved (ferrous) iron", "Rotten-egg odor is usually hydrogen sulfide gas", "Softeners alone struggle with high iron — treat iron first"]),
      T("well-water-testing", "Well Water Testing", "Annual bacteria/nitrate testing, certified labs, sampling technique and reading results.", ["Test coliform/E. coli and nitrates at least annually (EPA/CDC guidance)", "Use a state-certified lab and follow sampling instructions exactly", "Keep a dated record of every result"], { tool: "well-testing-planner" }),
      T("well-storage-and-cisterns", "Well Storage Tanks & Cisterns", "Atmospheric storage and booster pumps for low-yield wells.", ["Storage bridges peak demand when recovery is slow", "Needs sanitary vent, overflow, freeze protection and disinfection plan", "Size from recovery rate and daily demand"], { tool: "well-storage-cistern-calculator" }),
      T("shock-chlorination", "Shock Chlorination of Wells", "When disinfection is appropriate after contamination or well work — and its limits.", ["Appropriate after a positive bacteria test once the source is fixed, or after well repairs", "Follow state health-department procedure and chlorine contact time", "Retest after chlorine clears; repeat positives mean a source problem"], { warning: "Chlorine is hazardous. Follow official state guidance, keep people/pets off treated water until flushed and retested, and consider a licensed well contractor." }),
      T("low-well-water-pressure", "Low Well Water Pressure: Causes", "Pump wear, tank problems, clogged filters, leaks and falling water levels.", ["Check pressure at the tank gauge first — it splits the system in half", "A clogged sediment filter is the most common simple cause", "Falling static level needs a well contractor's assessment"]),
      T("well-drilling-and-installation-cost", "Well Drilling & Installation Cost", "What drives drilling cost and how to compare quotes item by item.", ["Cost is local: geology, depth, casing and permits dominate", "Compare itemised quotes, not headline prices", "Budget for pump, tank, trenching, electrical and treatment separately"], { tool: "well-drilling-cost-calculator" }),
      T("well-inspections", "Well Inspections & Home Sales", "What a well inspection covers and the records buyers and lenders ask for.", ["Flow/yield test, pressure equipment check and water-quality test", "Keep drilling log, pump records and test history together", "Requirements vary by state and lender"]),
    ],
  },
  {
    slug: "septic-systems", title: "Septic Systems", nav: "Septic Systems", icon: "♻️",
    image: "/images/septic-systems/septic-overview.svg",
    intro: "Conventional and alternative septic systems: how they work, pumping and maintenance schedules, warning signs, and protecting your drain field — the expensive part to replace.",
    topics: [
      T("how-septic-systems-work", "How Septic Systems Work", "Tank layers, baffles, effluent filter, distribution box and soil treatment in the drain field.", ["Solids settle, scum floats, clarified effluent flows to the field", "Soil is the real treatment step", "Everything you flush ends up in the system"], { tool: "septic-tank-size-calculator" }),
      T("septic-tank-pumping", "Septic Tank Pumping: Cost & Frequency", "How often to pump, what a pump-out includes, and questions to ask the pumper.", ["Most homes: pump every 3–5 years depending on size and occupants", "Ask for scum/sludge measurements and baffle/filter condition", "Keep the pumping receipt with tank size and condition notes"], { tool: "septic-pumping-frequency-calculator" }),
      T("septic-maintenance", "Septic System Maintenance", "Seasonal checks, effluent filter cleaning, water-use habits and what never to flush.", ["Clean the effluent filter regularly if fitted", "Spread laundry loads; fix leaks promptly", "Never flush wipes, grease, chemicals or cat litter"], { tool: "septic-maintenance-planner", warning: "Never enter a septic tank. Septic gases can kill in minutes. All internal work belongs to licensed professionals." }),
      T("septic-tank-sizing", "Septic Tank Sizing", "Bedroom-based sizing tables, garbage-disposal allowances and local code control.", ["Local code table governs — calculators are planning aids", "More bedrooms and disposals mean a larger tank", "Undersized tanks push solids into the drain field"]),
      T("drain-fields", "Drain Fields (Leach Fields)", "Trench design basics, soil loading, warning signs and protecting the field.", ["Keep vehicles, structures and deep-rooted trees off the field", "Soggy areas, odor or lush stripes over the field are warnings", "Field failure is the most expensive septic repair"], { tool: "septic-drain-field-calculator" }),
      T("septic-failure-signs", "Septic Failure Warning Signs", "Slow drains, gurgling, odors, wet spots and sewage backup — and what to do first.", ["Multiple slow drains + gurgling = system-level problem", "Stop water use and call a licensed pumper/inspector", "Do not add 'miracle' additives as a substitute for pumping"], { warning: "Sewage backup is a health hazard. Keep people and pets away, stop water use, and call a licensed septic professional." }),
      T("septic-vs-sewer", "Septic vs Sewer", "Costs, responsibilities and lifespan compared for buyers and builders.", ["Septic: owner maintains everything; sewer: monthly utility bill", "Connection fees and line repair decide sewer economics", "A well-maintained septic system lasts decades"]),
      T("alternative-septic-systems", "Alternative & Aerobic Septic Systems", "Aerobic treatment units, mound systems and advanced treatment where soil is limiting.", ["Used where soil, water table or lot size rules out conventional", "Aerobic units need power and a maintenance contract", "Local rules decide what is permitted"]),
      T("septic-inspections", "Septic Inspections", "What inspectors check, records to keep, and preparing for a home sale.", ["Pump-and-inspect gives the clearest condition picture", "Baffles, effluent filter, tank integrity and field condition are key", "Keep as-built drawings and service records for buyers"]),
      T("septic-safe-products", "Septic-Safe Products & Habits", "Cleaners, detergents, additives and everyday habits that protect tank biology.", ["Normal household cleaners in normal amounts are fine", "Avoid antibacterial overload, solvents and drain openers", "Additives are not a substitute for pumping"]),
    ],
  },
  {
    slug: "water-quality-testing", title: "Water Quality & Testing", nav: "Water Quality", icon: "🧪",
    image: "/images/water-testing/testing-overview.svg",
    intro: "Hardness, iron, nitrate, lead, bacteria and the rest — what each parameter means, how it is measured, EPA reference levels, and how to test properly with kits or certified labs.",
    topics: [
      T("water-hardness", "Water Hardness Explained", "Grains per gallon, ppm, scale formation and deciding whether to soften.", ["1 gpg = 17.1 mg/L", "Above about 7–10 gpg, scale becomes a real appliance issue", "Test before sizing any softener"], { tool: "water-hardness-converter" }),
      T("water-test-kits-and-labs", "Water Test Kits vs Certified Labs", "Strip kits, digital meters and certified laboratory testing: accuracy and when each is enough.", ["Strips screen; labs decide", "Bacteria, lead, arsenic and nitrate need proper lab methods", "Sampling technique matters as much as the lab"], { tool: "water-quality-report-analyzer" }),
      T("private-well-testing", "Private Well Testing Schedule", "Annual baseline tests and risk-based additions for well owners.", ["Coliform/E. coli + nitrates annually", "Add tests for local geology and land use", "Retest after flooding, repairs or taste/odor change"], { tool: "well-testing-planner" }),
      T("lead-in-drinking-water", "Lead in Drinking Water", "Lead service lines, solder, brass fixtures, first-draw testing and certified filters.", ["Lead usually comes from plumbing, not the source", "First-draw morning samples show worst case", "Use filters certified to NSF/ANSI 53 for lead reduction"], { warning: "There is no safe level of lead exposure, especially for children. If lead is detected, follow your state health department's guidance promptly." }),
      T("nitrates-in-well-water", "Nitrates in Well Water", "Fertiliser and septic sources, the 10 mg/L MCL, infants and treatment options.", ["EPA MCL: 10 mg/L as nitrogen", "Highest risk is for infants under 6 months", "RO and ion exchange reduce nitrate; boiling concentrates it"]),
      T("iron-manganese-sulfur", "Iron, Manganese & Sulfur", "Staining, black particles and rotten-egg odor: identifying which problem you have.", ["Orange staining = iron; black = manganese", "Rotten-egg odor = hydrogen sulfide", "Each needs a different treatment stage"]),
      T("tds-and-ph", "TDS and pH Explained", "What TDS meters really measure and what pH does to plumbing and treatment.", ["TDS is an estimate from conductivity, not a contaminant list", "Low pH water is corrosive to copper and fixtures", "RO lowers TDS; carbon filters barely change it"], { tool: "ro-performance-analyzer" }),
      T("bacteria-coliform-ecoli", "Bacteria: Coliform & E. coli", "Indicator organisms, positive results, disinfection and retesting.", ["E. coli indicates fecal contamination — act immediately", "Total coliform alone signals a pathway for contamination", "Fix the source, disinfect, then retest"], { warning: "If E. coli is detected, do not drink the water until your health department advises it is resolved. Use bottled water meanwhile." }),
      T("consumer-confidence-reports", "Reading Your Consumer Confidence Report", "City water annual reports: violations, averages, ranges and what to test at your own tap.", ["The report describes the system, not your home's plumbing", "Lead/copper results are system-wide samples", "Test at your tap for lead if your home is older"]),
      T("epa-standards-mcl-smcl", "EPA Standards: MCL vs SMCL", "Health-based maximum contaminant levels vs aesthetic secondary standards.", ["MCL = enforceable health-based limit for public systems", "SMCL = aesthetic/operational guidance (taste, staining)", "Private wells use MCLs as benchmarks, not regulations"], { tool: "water-quality-report-analyzer" }),
    ],
  },
  {
    slug: "treatment-technologies", title: "Water Treatment Technologies", nav: "Technologies", icon: "⚙️",
    image: "/images/treatment-technologies/technologies-overview.svg",
    intro: "How each treatment technology works, what it can and cannot remove, and where it belongs in a treatment sequence. No technology does everything.",
    topics: [
      T("reverse-osmosis-technology", "Reverse Osmosis Technology", "Semi-permeable membranes, rejection, recovery and concentrate.", ["Pressure pushes water through a membrane that rejects most dissolved solids", "Rejection and recovery are different numbers", "Needs pre-filtration and adequate feed pressure"], { tool: "ro-recovery-wastewater-calculator" }),
      T("ion-exchange-softening", "Ion Exchange Softening", "Resin beads, sodium exchange, regeneration and brine.", ["Resin swaps calcium/magnesium for sodium", "Regeneration restores capacity with brine", "Efficiency settings trade salt use against capacity"], { tool: "water-softener-salt-calculator" }),
      T("activated-carbon", "Activated Carbon Adsorption", "Adsorption, catalytic carbon for chloramine/sulfur, contact time.", ["Carbon adsorbs chlorine, taste, odor and many organics", "Catalytic carbon handles chloramine better than standard GAC", "Bed size and flow decide contact time"]),
      T("uv-disinfection", "UV Disinfection", "UV dose, wavelength, pre-treatment requirements and lamp ageing.", ["Inactivates bacteria/viruses without chemicals", "Needs clear water and correct flow rating", "No residual protection downstream"]),
      T("oxidation-filtration", "Oxidation & Iron Filtration", "Air injection, chemical oxidation and catalytic media for iron/manganese/sulfur.", ["Convert dissolved iron to particles, then filter them out", "Air-injection systems avoid chemical feed for moderate iron", "pH strongly affects oxidation speed"]),
      T("sediment-filtration", "Sediment Filtration", "Depth vs pleated media, nominal vs absolute micron ratings.", ["Nominal ratings are approximate; absolute ratings are stricter", "Pleated cartridges give more surface area and flow", "First stage in almost every treatment train"]),
      T("distillation", "Water Distillation", "Boiling and condensing: purity, energy cost and output rate.", ["Very high purity, slow output, high energy use", "Suits small drinking-water volumes", "Removes minerals some people prefer to keep"]),
      T("water-conditioning", "Salt-Free Conditioning", "Template-assisted crystallisation and magnetic claims vs proven softening.", ["Conditioners do not remove hardness minerals", "Evidence for scale prevention is mixed and product-specific", "Hardness test results will not change after a conditioner"]),
      T("nsf-ansi-certifications", "NSF/ANSI Certifications Explained", "42 (aesthetic), 53 (health), 58 (RO), 61 (materials) — reading claims correctly.", ["Certification covers specific claims, not the whole product", "Check the exact model on the certifier's listing", "'Tested to' is not the same as certified"]),
    ],
  },
  {
    slug: "maintenance", title: "Maintenance & Replacement", nav: "Maintenance", icon: "🛠️",
    image: "/images/maintenance/maintenance-overview.svg",
    intro: "Filter changes, membrane replacement, salt, septic pumping and seasonal checks — with intervals, records and free calendar reminders. Maintenance is where water systems succeed or fail.",
    topics: [
      T("filter-cartridge-replacement", "Filter Cartridge Replacement", "Knowing when, sanitising housings, O-ring care and avoiding leaks.", ["Replace on gallons, months, or pressure drop — first to arrive", "Clean and sanitise the sump at each change", "Lubricate/replace O-rings; hand-tighten plus a nudge"], { tool: "filter-replacement-interval-calculator" }),
      T("ro-membrane-replacement", "RO Membrane Replacement", "Rejection testing, pre-filter discipline and membrane lifespan.", ["Test rejection before replacing a membrane", "Exhausted carbon pre-filters destroy membranes (chlorine)", "Typical membrane life 2–3 years with maintained pre-filters"], { tool: "ro-performance-analyzer" }),
      T("softener-salt-and-brine-tank", "Softener Salt & Brine Tank Care", "Salt types, bridging, mushing and brine-tank cleaning.", ["Check salt monthly; keep it above water level", "Salt bridging forms a crust — break it up safely", "Clean the brine tank every few years"], { tool: "water-softener-salt-calculator" }),
      T("well-pump-and-tank-maintenance", "Well Pump & Pressure Tank Maintenance", "Annual pre-charge checks, pressure-switch inspection and records.", ["Check tank pre-charge annually (pump off, drained)", "Watch for short-cycling — it kills pumps", "Keep pump model/serial and installation records"]),
      T("septic-pumping-schedule", "Septic Pumping Schedule", "Interval planning, inspection records and protecting the drain field.", ["Pump on schedule, not on symptoms", "Record scum/sludge measurements at each service", "Clean the effluent filter between pump-outs"], { tool: "septic-maintenance-planner" }),
      T("seasonal-water-system-care", "Seasonal Water System Care", "Winterising, vacancy preparation, freeze protection and spring start-up.", ["Drain or heat-trace exposed lines before hard freezes", "Vacation homes: shut off water, drain pressure, plan restart flushing", "Retest well water after flooding or long vacancy"]),
      T("maintenance-records", "Water System Records", "What to record for equipment, tests and service — and why it pays at resale.", ["Model/serial numbers, install dates, manuals", "Dated test results and pumping receipts", "Complete records reassure buyers and inspectors"], { tool: "home-water-dashboard" }),
      T("replacement-planning", "Equipment Replacement Planning", "Expected service lives and budgeting for pumps, tanks, softeners and media.", ["Plan replacement before failure, not after", "Lifecycle cost beats purchase price", "Keep one spare cartridge and critical O-rings"], { tool: "filter-lifecycle-cost-calculator" }),
    ],
  },
  {
    slug: "troubleshooting", title: "Problems & Troubleshooting", nav: "Troubleshooting", icon: "🔍",
    image: "/images/troubleshooting/troubleshooting-overview.svg",
    intro: "Symptom-first diagnosis for pressure, color, odor, taste and equipment problems. Every guide starts with what to do in the first 15 minutes and where DIY stops.",
    topics: [
      T("no-water-well", "No Water From a Well: First Checks", "Power, breaker, pressure switch, frozen lines and pump failure — in safe order.", ["Check breaker and pressure-switch contacts visually (power off first)", "Check for frozen or burst lines", "A silent pump with power present needs a well contractor"], { warning: "Do not work on live electrical equipment. If you are not qualified, stop at visual checks and call a licensed professional." }),
      T("low-water-pressure", "Low Water Pressure Diagnosis", "Whole-house vs one fixture, filter clogging, regulator and supply problems.", ["One fixture = local clog (aerator/cartridge)", "Whole house = filter, regulator, tank or supply", "Measure static and running pressure with a gauge"], { tool: "water-pressure-head-loss-calculator" }),
      T("brown-orange-water", "Brown or Orange Water", "Iron, rusty pipes, water-main disturbance and well sediment.", ["Cold-only brown after plumbing work often clears with flushing", "Persistent orange staining points to iron treatment", "Sudden change on city water: check utility notices"]),
      T("rotten-egg-odor", "Rotten-Egg Odor in Water", "Hydrogen sulfide in well water vs water-heater anode reactions.", ["Both hot and cold = source water sulfur", "Hot only = water heater anode rod reaction", "Treatment: oxidation/carbon; heater anode change for hot-only"]),
      T("cloudy-water", "Cloudy or Milky Water", "Air bubbles vs sediment vs bacterial growth — the glass test.", ["Clears from the bottom up = harmless air", "Particles settling = sediment filtration issue", "Cloudy + odor/slime needs testing"]),
      T("pump-short-cycling", "Well Pump Short-Cycling", "Waterlogged tank, failed bladder, wrong pre-charge and leaks.", ["Rapid on/off cycling destroys pumps and switches", "Check tank pre-charge first", "Fix promptly — do not let it run for weeks"]),
      T("softener-problems", "Softener Not Softening", "Salt bridging, bypass left open, resin fouling, hardness setting errors.", ["Confirm bypass valve position and salt level", "Test hardness before/after the softener", "Iron-fouled resin needs cleaning or replacement"]),
      T("septic-backup", "Septic Backup & Slow Drains", "Tank full, effluent filter clog, drain-field failure or a simple clog.", ["Stop water use immediately", "Check whether one drain or all drains are affected", "Call a licensed pumper — do not open the tank yourself"], { warning: "Sewage contains pathogens. Avoid contact, keep children/pets away, and do not enter any tank or pit." }),
      T("ro-slow-output", "RO Faucet Slow or Low Output", "Tank pressure, membrane fouling, clogged pre-filters, low feed pressure.", ["Check storage-tank air charge (about 6–8 psi empty, per manual)", "Replace pre-filters before condemning the membrane", "Cold feed water slows production noticeably"]),
      T("water-taste-problems", "Bad Taste in Drinking Water", "Chlorine, metallic, salty and musty tastes mapped to causes.", ["Chlorine taste: carbon filtration", "Metallic: iron, copper corrosion or low pH — test", "Salty after softener: regeneration/rinse problem"]),
    ],
  },
  {
    slug: "products", title: "Products & Buying Guides", nav: "Buying Guides", icon: "🛒",
    image: "/images/products/products-overview.svg",
    intro: "How to choose filtration, softening, RO, pumps, tanks and test kits on specifications, certification scope and lifecycle cost. We do not publish fake rankings, invented prices or hands-on test claims we have not performed.",
    topics: [
      T("choosing-whole-house-filter", "Choosing a Whole-House Filter", "Flow rate, media type, pressure drop, cartridge cost and certification checks.", ["Match service flow to your peak GPM", "Compare 5-year cartridge/media cost, not shelf price", "Verify certified claims for your target contaminants"], { tool: "side-by-side-comparison" }),
      T("choosing-water-softener", "Choosing a Water Softener", "Grain capacity, valve quality, efficiency rating and warranty reading.", ["Size from measured hardness and household use", "Demand-initiated regeneration saves salt and water", "Read warranty exclusions (iron, pressure, freezing)"], { tool: "water-softener-size-calculator" }),
      T("choosing-reverse-osmosis", "Choosing a Reverse Osmosis System", "Tank vs tankless, recovery ratio, membrane size and filter costs.", ["Recovery ratio decides wastewater", "Tankless needs higher feed pressure and power", "Annual filter cost varies widely — calculate it"], { tool: "total-cost-of-ownership-comparison" }),
      T("choosing-well-pump", "Choosing a Well Pump", "Pump curves, TDH, materials and contractor installation.", ["Buy from the curve at your TDH/GPM, not horsepower marketing", "Stainless components suit corrosive water", "Professional installation protects warranty and well"], { tool: "well-pump-sizing-calculator" }),
      T("choosing-pressure-tank", "Choosing a Pressure Tank", "Drawdown at your switch setting, bladder vs diaphragm, sizing for pump protection.", ["Compare drawdown gallons, not label gallons", "Bigger drawdown = fewer pump cycles", "Match tank pressure rating to system pressure"], { tool: "pressure-tank-drawdown-calculator" }),
      T("choosing-water-test-kit", "Choosing a Water Test Kit", "Screening kits vs certified lab panels for wells and city water.", ["Strips for hardness/chlorine screening", "Certified lab for bacteria, lead, arsenic, nitrate", "Match the panel to your risk factors"], { tool: "well-testing-planner" }),
      T("choosing-uv-system", "Choosing a UV System", "Dose rating, flow capacity, pre-filtration and lamp replacement cost.", ["Size for peak flow at the required dose", "Pre-filter sediment/iron or UV will underperform", "Budget annual lamp replacement"]),
      T("reading-product-specifications", "Reading Product Specifications", "Capacity, flow, micron rating, certification scope and warranty fine print.", ["'Up to' claims are best-case numbers", "Certification scope lists exact contaminants", "Capacity gallons at stated flow — both numbers matter"]),
    ],
  },
  {
    slug: "brands", title: "Brands & Product Database", nav: "Brands", icon: "🏷️",
    image: "/images/products/brands-overview.svg",
    intro: "Manufacturer directory for filtration, softening, well and septic equipment. Use it to find official documentation, manuals and part numbers. Compatibility is only confirmed by manufacturer documentation — never by look-alike dimensions alone.",
    topics: [],
  },
];

export const hubBySlug = (slug: string) => HUBS.find((h) => h.slug === slug);

/* ---------------- Brands (directory only, no invented specs) ---------------- */
export interface Brand { slug: string; name: string; categories: string[]; note: string }
export const BRANDS: Brand[] = [
  ["pentair", "Pentair", ["Filtration", "Well pumps", "Pressure tanks"]],
  ["culligan", "Culligan", ["Softeners", "Filtration", "RO"]],
  ["springwell", "SpringWell", ["Whole-house filtration", "Softeners"]],
  ["aquasana", "Aquasana", ["Whole-house filtration", "Under-sink"]],
  ["ispring", "iSpring", ["RO", "Whole-house filtration", "UV"]],
  ["apec", "APEC Water", ["RO", "Whole-house filtration"]],
  ["pelican", "Pelican Water (Pentair)", ["Whole-house filtration", "Conditioning"]],
  ["fleck", "Fleck (Pentair)", ["Softener/filter control valves"]],
  ["clack", "Clack", ["Softener/filter control valves"]],
  ["grundfos", "Grundfos", ["Well pumps", "Booster pumps"]],
  ["franklin-electric", "Franklin Electric", ["Well pumps", "Motors"]],
  ["goulds", "Goulds Water Technology", ["Well pumps", "Pressure tanks"]],
  ["amtrol", "Amtrol (Well-X-Trol)", ["Pressure tanks"]],
  ["viqua", "VIQUA", ["UV disinfection"]],
  ["3m-aqua-pure", "3M Aqua-Pure", ["Filtration cartridges"]],
  ["big-blue", "Pentek Big Blue", ["Filter housings", "Cartridges"]],
  ["kenmore", "Kenmore", ["Softeners"]],
  ["whirlpool", "Whirlpool", ["Softeners", "Filtration"]],
  ["ecowater", "EcoWater", ["Softeners", "Filtration"]],
  ["kinetico", "Kinetico", ["Softeners", "Filtration"]],
  ["liberty-pumps", "Liberty Pumps", ["Septic/effluent pumps"]],
  ["zoeller", "Zoeller", ["Septic/effluent pumps"]],
  ["infiltrator", "Infiltrator Water Technologies", ["Septic tanks", "Drain-field chambers"]],
  ["polylok", "Polylok", ["Septic components", "Effluent filters"]],
].map(([slug, name, categories]) => ({
  slug: slug as string, name: name as string, categories: categories as string[],
  note: "Verify model specifications, manuals, cartridge part numbers and certification scope in the manufacturer's own documentation before purchase or replacement.",
}));
export const brandBySlug = (slug: string) => BRANDS.find((b) => b.slug === slug);

/* ---------------- States ---------------- */
export const STATES: { slug: string; name: string; abbr: string }[] = [
  ["alabama","Alabama","AL"],["alaska","Alaska","AK"],["arizona","Arizona","AZ"],["arkansas","Arkansas","AR"],
  ["california","California","CA"],["colorado","Colorado","CO"],["connecticut","Connecticut","CT"],["delaware","Delaware","DE"],
  ["florida","Florida","FL"],["georgia","Georgia","GA"],["hawaii","Hawaii","HI"],["idaho","Idaho","ID"],
  ["illinois","Illinois","IL"],["indiana","Indiana","IN"],["iowa","Iowa","IA"],["kansas","Kansas","KS"],
  ["kentucky","Kentucky","KY"],["louisiana","Louisiana","LA"],["maine","Maine","ME"],["maryland","Maryland","MD"],
  ["massachusetts","Massachusetts","MA"],["michigan","Michigan","MI"],["minnesota","Minnesota","MN"],["mississippi","Mississippi","MS"],
  ["missouri","Missouri","MO"],["montana","Montana","MT"],["nebraska","Nebraska","NE"],["nevada","Nevada","NV"],
  ["new-hampshire","New Hampshire","NH"],["new-jersey","New Jersey","NJ"],["new-mexico","New Mexico","NM"],["new-york","New York","NY"],
  ["north-carolina","North Carolina","NC"],["north-dakota","North Dakota","ND"],["ohio","Ohio","OH"],["oklahoma","Oklahoma","OK"],
  ["oregon","Oregon","OR"],["pennsylvania","Pennsylvania","PA"],["rhode-island","Rhode Island","RI"],["south-carolina","South Carolina","SC"],
  ["south-dakota","South Dakota","SD"],["tennessee","Tennessee","TN"],["texas","Texas","TX"],["utah","Utah","UT"],
  ["vermont","Vermont","VT"],["virginia","Virginia","VA"],["washington","Washington","WA"],["west-virginia","West Virginia","WV"],
  ["wisconsin","Wisconsin","WI"],["wyoming","Wyoming","WY"],
].map(([slug, name, abbr]) => ({ slug, name, abbr }));

/* ---------------- Search index ---------------- */
export interface SearchEntry { title: string; href: string; kind: string; text: string }
export function searchIndex(): SearchEntry[] {
  const entries: SearchEntry[] = [];
  for (const t of TOOLS) entries.push({ title: t.title, href: `/tools/${t.slug}`, kind: "Tool", text: `${t.short} ${t.category}` });
  for (const h of HUBS) {
    entries.push({ title: h.title, href: `/${h.slug}`, kind: "Guide hub", text: h.intro });
    for (const topic of h.topics) entries.push({ title: topic.title, href: `/${h.slug}/${topic.slug}`, kind: h.nav, text: `${topic.summary} ${topic.keyPoints.join(" ")}` });
  }
  for (const b of BRANDS) entries.push({ title: b.name, href: `/brands/${b.slug}`, kind: "Brand", text: b.categories.join(" ") });
  for (const s of STATES) entries.push({ title: `${s.name} water resources`, href: `/states/${s.slug}`, kind: "State", text: `private well septic testing ${s.name}` });
  entries.push(
    { title: "Tools & Calculators", href: "/tools", kind: "Hub", text: "all calculators" },
    { title: "Professional Directory", href: "/professionals", kind: "Directory", text: "labs drillers septic contractors installers" },
    { title: "ZIP Code Water Lookup", href: "/zip-lookup", kind: "Tool", text: "local water quality by zip" },
    { title: "Research & Calculation Methodology", href: "/methodology", kind: "Trust", text: "formulas sources verification" },
  );
  return entries;
}
