/* Calculation logic for all tools. Inputs are validated by the runner. */
export type Values = Record<string, number | string | boolean>;
export interface CalcResult {
  headline: string;
  rows: [string, string][];
  notes: string[];
  ics?: { title: string; dateISO: string; description: string }[];
}
const num = (v: Values, k: string) => (typeof v[k] === "number" ? (v[k] as number) : 0);
const bool = (v: Values, k: string) => v[k] === true;
const str = (v: Values, k: string) => String(v[k] ?? "");
const fmt = (x: number, d = 0) => x.toLocaleString("en-US", { maximumFractionDigits: d, minimumFractionDigits: d });
const money = (x: number) => "$" + fmt(x, x < 100 ? 2 : 0);

function septicIntervalYears(tank: number, occupants: number, disposal: boolean): number {
  // Planning interpolation in the spirit of EPA homeowner guidance tables.
  const base = tank / Math.max(occupants, 1); // gallons per person
  let years = base / 90; // ~1000 gal / 4 people -> ~2.8y ; 1000/2 -> 5.5y capped below
  years = Math.min(Math.max(years, 1), 7);
  if (disposal) years *= 0.75;
  return Math.round(years * 2) / 2;
}

export function calculate(slug: string, v: Values): CalcResult {
  switch (slug) {
    case "water-softener-size-calculator": {
      const people = num(v, "people"), gpp = num(v, "gallonsPerPerson");
      const comp = num(v, "hardnessGpg") + num(v, "ironMgL") * 4 + num(v, "manganeseMgL") * 2;
      const dailyGallons = people * gpp;
      const dailyGrains = dailyGallons * comp;
      const weekly = dailyGrains * 7;
      const sizes = [16000, 24000, 32000, 40000, 48000, 64000, 80000, 96000, 120000];
      const rec = sizes.find((s) => s >= weekly) ?? 120000;
      const regenDays = dailyGrains > 0 ? rec / dailyGrains : 0;
      return {
        headline: comp === 0 ? "No hardness entered — test your water first" : `Recommended size: ${fmt(rec)}-grain softener`,
        rows: [
          ["Compensated hardness", `${fmt(comp, 1)} gpg`],
          ["Daily water use (assumed)", `${fmt(dailyGallons)} gal/day`],
          ["Daily grain load", `${fmt(dailyGrains)} grains/day`],
          ["7-day grain load", `${fmt(weekly)} grains`],
          ["Regeneration interval at recommended size", dailyGrains > 0 ? `about every ${fmt(regenDays, 1)} days` : "—"],
        ],
        notes: [
          "Check the softener's service flow rate against your peak demand — grain capacity alone does not guarantee pressure.",
          num(v, "ironMgL") > 1 ? "Iron above ~1 mg/L usually needs dedicated iron treatment before a softener." : "Confirm hardness (and iron) with a test before buying.",
        ],
      };
    }
    case "water-softener-salt-calculator": {
      const capacity = num(v, "capacityGrains"), hardness = num(v, "hardnessGpg");
      const dailyGrains = num(v, "people") * num(v, "gallonsPerPerson") * hardness;
      const usable = capacity * 0.85; // reserve allowance
      const regensPerYear = usable > 0 ? (dailyGrains * 365) / usable : 0;
      const dosePer20k = str(v, "efficiency") === "efficient" ? 6 : str(v, "efficiency") === "max" ? 15 : 9;
      const saltPerRegen = (capacity / 20000) * dosePer20k;
      const saltYear = regensPerYear * saltPerRegen;
      const bags = saltYear / 40;
      const cost = bags * num(v, "bagPrice");
      return {
        headline: `About ${fmt(saltYear)} lb of salt per year (${fmt(bags, 1)} × 40-lb bags)`,
        rows: [
          ["Regenerations per year", fmt(regensPerYear, 1)],
          ["Salt per regeneration (estimated dose)", `${fmt(saltPerRegen, 1)} lb`],
          ["Salt per month", `${fmt(saltYear / 12, 1)} lb`],
          ["40-lb bags per year", fmt(bags, 1)],
          ["Annual salt cost at your price", num(v, "bagPrice") > 0 ? money(cost) : "enter a bag price"],
        ],
        notes: ["Your control valve's programmed dose is the real figure — check the manual/settings.", "Check salt level monthly regardless of estimates."],
      };
    }
    case "water-hardness-converter": {
      const value = num(v, "value"), from = str(v, "from");
      const mgL = from === "gpg" ? value * 17.1 : value;
      const gpg = mgL / 17.1;
      const cls = mgL <= 60 ? "Soft" : mgL <= 120 ? "Moderately hard" : mgL <= 180 ? "Hard" : "Very hard";
      return {
        headline: `${fmt(gpg, 2)} gpg = ${fmt(mgL, 0)} mg/L (ppm) — ${cls}`,
        rows: [["Grains per gallon", `${fmt(gpg, 2)} gpg`], ["Milligrams per litre", `${fmt(mgL, 1)} mg/L`], ["Parts per million", `${fmt(mgL, 1)} ppm`], ["USGS-style classification", cls]],
        notes: [gpg >= 7 ? "At this level many homeowners consider softening to protect water heaters and fixtures." : "At this level a softener is usually optional; decide based on scale you actually see."],
      };
    }
    case "household-water-usage-calculator": {
      const people = num(v, "people");
      const showers = num(v, "showersPerDay") * num(v, "showerMinutes") * 2.0;
      const toilets = people * num(v, "flushesPerPerson") * 1.6;
      const kitchenLaundry = (num(v, "dishwasherLoads") * 6 + num(v, "laundryLoads") * 20) / 7;
      const other = people * 12; // faucets, cooking, drinking allowance
      const outdoor = num(v, "irrigationGallons") / 7;
      const daily = showers + toilets + kitchenLaundry + other + outdoor;
      return {
        headline: `Estimated use: ${fmt(daily)} gallons per day`,
        rows: [
          ["Showers", `${fmt(showers)} gal/day`], ["Toilets", `${fmt(toilets)} gal/day`],
          ["Dishwasher + laundry (averaged)", `${fmt(kitchenLaundry)} gal/day`],
          ["Faucets, cooking, drinking (allowance)", `${fmt(other)} gal/day`],
          ["Outdoor (averaged)", `${fmt(outdoor)} gal/day`],
          ["Per person per day", `${fmt(daily / Math.max(people, 1))} gal`],
          ["Monthly / annual", `${fmt(daily * 30.4)} / ${fmt(daily * 365)} gal`],
        ],
        notes: ["Compare with your water bill or meter — measured use beats estimates for sizing decisions."],
      };
    }
    case "peak-flow-pipe-sizing-calculator": {
      const peak = num(v, "showers") * 2 + num(v, "bathFaucets") * 2.5 + num(v, "kitchenFaucets") * 2.2 +
        num(v, "toilets") * 2.5 + num(v, "washingMachines") * 3.5 + num(v, "dishwashers") * 2.5 + num(v, "hoseBibs") * 5;
      const pipe = peak <= 8 ? '3/4"' : peak <= 14 ? '1"' : peak <= 22 ? '1-1/4"' : '1-1/2" or larger — get a professional design';
      return {
        headline: `Peak demand about ${fmt(peak, 1)} GPM — main line ${pipe}`,
        rows: [["Peak simultaneous flow", `${fmt(peak, 1)} gpm`], ["Suggested main pipe size (planning)", pipe], ["Filter/softener service flow to look for", `at least ${fmt(peak, 1)} gpm at acceptable pressure drop`]],
        notes: ["Size whole-house equipment for this peak flow, not average daily use.", "Preliminary only — local plumbing code and fixture-unit design govern final sizing."],
      };
    }
    case "water-pressure-head-loss-calculator": {
      const pipes: Record<string, { d: number; c: number; label: string }> = {
        pex075: { d: 0.671, c: 150, label: '3/4" PEX' }, pex1: { d: 0.863, c: 150, label: '1" PEX' },
        pex125: { d: 1.053, c: 150, label: '1-1/4" PEX' }, copper075: { d: 0.785, c: 140, label: '3/4" copper' },
        copper1: { d: 1.025, c: 140, label: '1" copper' }, pvc1: { d: 1.049, c: 150, label: '1" PVC' },
        pvc125: { d: 1.38, c: 150, label: '1-1/4" PVC' },
      };
      const p = pipes[str(v, "pipe")] ?? pipes.pex1;
      const staticLoss = num(v, "elevationRise") * 0.433;
      const effLength = num(v, "pipeLength") + num(v, "fittings") * 2.5; // fitting equivalent-length allowance
      const flow = num(v, "flowGpm");
      // Hazen-Williams: psi per 100 ft
      const psiPer100 = flow > 0 ? 4.52 * Math.pow(flow, 1.85) / (Math.pow(p.c, 1.85) * Math.pow(p.d, 4.87)) * 100 : 0;
      const friction = (psiPer100 * effLength) / 100;
      const end = num(v, "startPressure") - staticLoss - friction;
      return {
        headline: `Pressure at fixture: about ${fmt(end, 1)} psi while flowing`,
        rows: [
          ["Static (elevation) loss @ 0.433 psi/ft", `${fmt(staticLoss, 1)} psi`],
          [`Friction loss (${p.label}, incl. fitting allowance)`, `${fmt(friction, 1)} psi`],
          ["Total loss", `${fmt(staticLoss + friction, 1)} psi`],
          ["Resulting pressure", `${fmt(end, 1)} psi`],
        ],
        notes: [end < 30 ? "Below ~30 psi while flowing usually feels weak — consider larger pipe or a booster pump, professionally sized." : "Resulting pressure is in a workable residential range while flowing."],
      };
    }
    case "well-pump-sizing-calculator": {
      const pressureHead = num(v, "desiredPressure") * 2.31;
      const tdh = num(v, "pumpingLevel") + num(v, "elevation") + pressureHead + num(v, "frictionAllowance");
      const gpm = num(v, "peakGpm");
      // Rough hydraulic hp band only; selection is from curve.
      const waterHp = (gpm * tdh) / 3960;
      const band = waterHp < 0.35 ? "1/2 HP class" : waterHp < 0.55 ? "3/4 HP class" : waterHp < 0.8 ? "1 HP class" : waterHp < 1.2 ? "1.5 HP class" : "2 HP+ class";
      const jetWarn = str(v, "pumpType") === "jet" && num(v, "pumpingLevel") > 25;
      return {
        headline: `Total dynamic head ≈ ${fmt(tdh)} ft at ${fmt(gpm, 1)} GPM`,
        rows: [
          ["Pumping level", `${fmt(num(v, "pumpingLevel"))} ft`],
          ["Elevation to tank", `${fmt(num(v, "elevation"))} ft`],
          [`Pressure head (${fmt(num(v, "desiredPressure"))} psi × 2.31)`, `${fmt(pressureHead)} ft`],
          ["Friction allowance", `${fmt(num(v, "frictionAllowance"))} ft`],
          ["Total dynamic head (TDH)", `${fmt(tdh)} ft`],
          ["Required delivery", `${fmt(gpm, 1)} gpm at ${fmt(tdh)} ft TDH`],
          ["Rough horsepower band (curve decides)", band],
        ],
        notes: [
          "Select the pump from the manufacturer's curve: it must deliver your GPM at this TDH. Horsepower alone does not select a pump.",
          ...(jetWarn ? ["A standard shallow-well jet pump cannot lift from a pumping level deeper than about 25 ft — a convertible deep-well jet or submersible is normally required."] : []),
        ],
      };
    }
    case "pressure-tank-drawdown-calculator": {
      const [cutIn, cutOut] = str(v, "switchSetting").split("-").map(Number);
      const preCharge = cutIn - 2;
      const atm = 14.7;
      const fraction = (preCharge + atm) * (1 / (cutIn + atm) - 1 / (cutOut + atm));
      const drawdown = num(v, "tankGallons") * fraction;
      const runMin = num(v, "pumpGpm") > 0 ? drawdown / num(v, "pumpGpm") : 0;
      return {
        headline: `Usable drawdown: about ${fmt(drawdown, 1)} gallons per cycle`,
        rows: [
          ["Tank label size", `${fmt(num(v, "tankGallons"))} gal`],
          ["Switch setting", `${cutIn}/${cutOut} psi (pre-charge ${preCharge} psi)`],
          ["Drawdown fraction", `${fmt(fraction * 100, 1)}% of label size`],
          ["Usable drawdown", `${fmt(drawdown, 1)} gal`],
          ["Minimum pump run time (no household draw)", `${fmt(runMin, 1)} minutes`],
        ],
        notes: [runMin < 1 ? "Run time under about a minute means short-cycling risk — a larger tank or CSV/VFD control is worth discussing with a well contractor." : "Run time looks reasonable; most pump manufacturers want at least ~1 minute per cycle."],
      };
    }
    case "well-storage-cistern-calculator": {
      const recovery = num(v, "recoveryGpm"), daily = num(v, "dailyDemand");
      const sustainableDaily = recovery * 60 * 12; // 12 h/day pumping duty planning assumption
      const deficit = Math.max(0, daily - sustainableDaily);
      const peakBuffer = Math.max(0, (num(v, "peakGpm") - recovery) * 60 * num(v, "peakHours"));
      const reserve = daily * num(v, "reserveDays");
      const rec = Math.max(peakBuffer, deficit + reserve * 0.5, reserve);
      const rounded = Math.ceil(rec / 100) * 100;
      return {
        headline: `Plan on roughly ${fmt(rounded)} gallons of storage`,
        rows: [
          ["Sustainable daily yield (12 h pumping assumption)", `${fmt(sustainableDaily)} gal/day`],
          ["Daily deficit vs demand", `${fmt(deficit)} gal/day`],
          ["Peak-period buffer needed", `${fmt(peakBuffer)} gal`],
          ["Reserve requested", `${fmt(reserve)} gal`],
          ["Recommended storage (rounded)", `${fmt(rounded)} gal`],
        ],
        notes: [
          deficit > 0 ? "Demand exceeds sustainable yield at a 12-hour duty assumption — storage helps peaks but cannot fix a chronic deficit. Discuss yield testing and demand reduction with a well contractor." : "Recovery covers daily demand; storage is mainly for peak buffering and reserve.",
          "Storage needs sanitary vent/overflow, freeze protection, disinfection planning and a booster pump.",
        ],
      };
    }
    case "well-drilling-cost-calculator": {
      const drilling = num(v, "depthFeet") * num(v, "ratePerFoot");
      const items: [string, number][] = [
        [`Drilling ${fmt(num(v, "depthFeet"))} ft @ ${money(num(v, "ratePerFoot"))}/ft`, drilling],
        ["Casing, screen & grout", num(v, "casingCost")], ["Pump, drop pipe & wire", num(v, "pumpCost")],
        ["Pressure tank & controls", num(v, "tankCost")], ["Trenching, plumbing & electrical", num(v, "trenchingCost")],
        ["Permits & fees", num(v, "permitCost")],
      ];
      const total = items.reduce((a, [, x]) => a + x, 0);
      return {
        headline: `Estimated total: ${money(total)} (your rates)`,
        rows: [...items.map(([k, x]): [string, string] => [k, money(x)]), ["Total", money(total)], ["Cost per foot all-in", money(total / Math.max(num(v, "depthFeet"), 1))]],
        notes: ["Every rate here is yours — get at least two itemised written quotes from licensed drillers.", "Water treatment, if needed, is not included."],
      };
    }
    case "septic-tank-size-calculator": {
      const br = Math.max(1, Math.round(num(v, "bedrooms")));
      const table: Record<number, number> = { 1: 750, 2: 750, 3: 1000, 4: 1250, 5: 1500, 6: 1750 };
      let size = table[br] ?? 1750 + (br - 6) * 250;
      if (bool(v, "garbageDisposal")) size = Math.round(size * 1.25 / 250) * 250;
      if (bool(v, "highWaterUse")) size += 250;
      const occupantCheck = num(v, "occupants") * 75 * 2;
      return {
        headline: `Preliminary tank size: about ${fmt(size)} gallons`,
        rows: [
          ["Bedroom-based planning size", `${fmt(size)} gal`],
          ["Occupant cross-check (75 gal/person/day × ~2 days)", `${fmt(occupantCheck)} gal`],
          ["Garbage disposal allowance", bool(v, "garbageDisposal") ? "included (+25%)" : "not included"],
        ],
        notes: ["Your state/county code table overrides this planning estimate.", "Final design needs a site/soil evaluation and permit — never build from a calculator."],
      };
    }
    case "septic-pumping-frequency-calculator": {
      const interval = septicIntervalYears(num(v, "tankGallons"), num(v, "occupants"), bool(v, "garbageDisposal"));
      const dueIn = interval - num(v, "yearsSincePumped");
      return {
        headline: dueIn <= 0 ? "Pumping is due now on this estimate" : `Pump about every ${fmt(interval, 1)} years — next in ~${fmt(dueIn, 1)} years`,
        rows: [
          ["Estimated pumping interval", `${fmt(interval, 1)} years`],
          ["Years since last pumping", fmt(num(v, "yearsSincePumped"), 1)],
          ["Status", dueIn <= 0 ? "Due / overdue — book a licensed pumper" : `Next pump-out in about ${fmt(dueIn, 1)} years`],
        ],
        notes: ["Only measured scum/sludge layers at inspection give the true condition.", "Keep the pumper's measurements and condition notes with your home records."],
      };
    }
    case "septic-drain-field-calculator": {
      const rates: Record<string, number> = { sand: 1.0, sandyloam: 0.8, loam: 0.6, clayloam: 0.4, clay: 0.2 };
      const rate = rates[str(v, "soil")] ?? 0.6;
      const flow = num(v, "bedrooms") * num(v, "flowPerBedroom");
      const area = flow / rate;
      const trenchLength = area / Math.max(num(v, "trenchWidth"), 0.5);
      return {
        headline: `Preliminary absorption area: about ${fmt(area)} sq ft`,
        rows: [
          ["Design daily flow", `${fmt(flow)} gal/day`],
          ["Soil application rate used (planning band)", `${rate} gal/day/sq ft`],
          ["Absorption area", `${fmt(area)} sq ft`],
          [`Trench length at ${fmt(num(v, "trenchWidth"), 1)} ft width`, `${fmt(trenchLength)} linear ft`],
        ],
        notes: [
          str(v, "soil") === "clay" ? "Heavy clay is often unsuitable for a conventional field — alternative systems are usually required. A soil evaluation decides." : "Planning bands only — perc test results and your local code table govern the permitted design.",
          "Reserve area for a future replacement field is normally required as well.",
        ],
      };
    }
    case "ro-recovery-wastewater-calculator": {
      let ratio = num(v, "ratioReject");
      if (bool(v, "permeatePump")) ratio = Math.max(0.5, ratio * 0.6);
      const permeate = num(v, "permeateGpd");
      const reject = permeate * ratio;
      const recovery = (permeate / Math.max(permeate + reject, 0.0001)) * 100;
      const annualReject = reject * 365;
      const cost = (annualReject / 1000) * num(v, "waterCostPer1000");
      return {
        headline: `Recovery about ${fmt(recovery, 0)}% — ${fmt(reject, 1)} gal/day to drain`,
        rows: [
          ["Purified water used", `${fmt(permeate, 1)} gal/day`],
          ["Reject (concentrate) to drain", `${fmt(reject, 1)} gal/day`],
          ["Recovery ratio", `${fmt(recovery, 1)}%`],
          ["Annual reject volume", `${fmt(annualReject)} gal/year`],
          ["Annual cost of reject water", num(v, "waterCostPer1000") > 0 ? money(cost) : "enter your water cost"],
        ],
        notes: ["Measure your real drain flow with a jug and timer — ratings are at stated test conditions.", "On septic, RO reject adds hydraulic load; efficient systems help."],
      };
    }
    case "filter-replacement-interval-calculator": {
      const daysByGallons = num(v, "dailyUse") > 0 ? num(v, "ratedGallons") / num(v, "dailyUse") : 0;
      const daysByMonths = num(v, "maxMonths") * 30.4;
      const days = Math.min(daysByGallons || daysByMonths, daysByMonths);
      const start = str(v, "installDate") ? new Date(str(v, "installDate") + "T12:00:00") : new Date();
      const due = new Date(start.getTime() + days * 86400000);
      const dueISO = due.toISOString().slice(0, 10);
      return {
        headline: `Replace by ${due.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" })}`,
        rows: [
          ["Life by rated gallons", `${fmt(daysByGallons)} days`],
          ["Life by manufacturer max months", `${fmt(daysByMonths)} days`],
          ["Governing limit", daysByGallons <= daysByMonths ? "Rated gallons" : "Maximum time in service"],
          ["Replacement date", dueISO],
        ],
        notes: ["Download the calendar reminder below (.ics) for Google/Apple Calendar.", "Pressure drop or taste change before the date also means replace. Manufacturer instructions take priority."],
        ics: [{ title: "Replace water filter cartridge", dateISO: dueISO, description: "Water filter cartridge replacement due (WaterFiltrationMaintenance.com estimate). Follow manufacturer instructions for your exact cartridge." }],
      };
    }
    case "filter-lifecycle-cost-calculator": {
      const annual = num(v, "annualCartridges") + num(v, "annualService");
      const upfront = num(v, "purchase") + num(v, "installation");
      const t = (y: number) => upfront + annual * y;
      const perGallon5 = num(v, "annualGallons") > 0 ? t(5) / (num(v, "annualGallons") * 5) : 0;
      return {
        headline: `5-year total cost: ${money(t(5))}`,
        rows: [
          ["Upfront (purchase + install)", money(upfront)], ["Annual running cost", money(annual)],
          ["1-year total", money(t(1))], ["5-year total", money(t(5))], ["10-year total", money(t(10))],
          ["Cost per gallon (5-year)", `$${perGallon5.toFixed(3)}`],
          ["Cost per 1,000 gallons (5-year)", money(perGallon5 * 1000)],
        ],
        notes: ["Compare competing systems on the same 5-year basis with the side-by-side tool."],
      };
    }
    case "water-quality-report-analyzer": {
      const checks: { label: string; value: number; unit: string; limit: number; kind: string; advice: string }[] = [
        { label: "Lead", value: num(v, "leadPpb"), unit: "ppb", limit: 15, kind: "EPA action level", advice: "Use NSF/ANSI 53 lead-certified filtration, flush stagnant lines, and follow state health guidance." },
        { label: "Nitrate (as N)", value: num(v, "nitrateMgL"), unit: "mg/L", limit: 10, kind: "EPA MCL", advice: "Do not give to infants; RO or ion exchange reduces nitrate. Boiling concentrates it." },
        { label: "Arsenic", value: num(v, "arsenicPpb"), unit: "ppb", limit: 10, kind: "EPA MCL", advice: "RO or specialty adsorptive media; confirm with a certified lab." },
        { label: "Copper", value: num(v, "copperMgL"), unit: "mg/L", limit: 1.3, kind: "EPA action level", advice: "Often corrosion-related; check pH and plumbing materials." },
        { label: "Fluoride", value: num(v, "fluorideMgL"), unit: "mg/L", limit: 4, kind: "EPA MCL", advice: "RO or activated alumina reduces fluoride." },
        { label: "TDS", value: num(v, "tdsMgL"), unit: "mg/L", limit: 500, kind: "EPA SMCL (aesthetic)", advice: "High TDS affects taste/scale; RO reduces TDS at one tap." },
        { label: "Iron", value: num(v, "ironMgL"), unit: "mg/L", limit: 0.3, kind: "EPA SMCL (aesthetic)", advice: "Oxidation filtration or softener (low levels) for staining." },
        { label: "Manganese", value: num(v, "manganeseMgL"), unit: "mg/L", limit: 0.05, kind: "EPA SMCL (aesthetic)", advice: "Oxidation filtration; black staining above this level." },
      ];
      const entered = checks.filter((c) => c.value > 0);
      const rows: [string, string][] = entered.map((c) => [
        `${c.label}: ${fmt(c.value, 2)} ${c.unit} vs ${c.limit} ${c.unit} (${c.kind})`,
        c.value > c.limit ? "⚠ Above reference" : "✓ Within reference",
      ]);
      if (num(v, "hardnessGpg") > 0) rows.push([`Hardness: ${fmt(num(v, "hardnessGpg"), 1)} gpg (${fmt(num(v, "hardnessGpg") * 17.1)} mg/L)`, num(v, "hardnessGpg") >= 7 ? "Hard — softening worth considering" : "Soft/moderate"]);
      if (num(v, "ph") > 0) rows.push([`pH: ${fmt(num(v, "ph"), 1)} vs SMCL range 6.5–8.5`, num(v, "ph") < 6.5 || num(v, "ph") > 8.5 ? "⚠ Outside range" : "✓ Within range"]);
      if (bool(v, "ecoliPresent")) rows.push(["E. coli detected", "⚠ URGENT — do not drink; contact health dept"]);
      else if (bool(v, "coliformPresent")) rows.push(["Total coliform detected", "⚠ Investigate source, disinfect, retest"]);
      const above = entered.filter((c) => c.value > c.limit);
      const notes = above.map((c) => `${c.label}: ${c.advice}`);
      if (bool(v, "ecoliPresent")) notes.unshift("E. coli indicates fecal contamination. Use bottled water and contact your state/local health department now.");
      if (rows.length === 0) notes.push("Enter at least one result from your lab report or Consumer Confidence Report.");
      notes.push("Reference comparison only — this tool cannot declare water safe. Private wells are not regulated by EPA MCLs; they are health benchmarks here.");
      return {
        headline: rows.length === 0 ? "Enter your results to compare" : above.length || bool(v, "ecoliPresent") ? `${above.length + (bool(v, "ecoliPresent") ? 1 : 0)} parameter(s) above reference levels` : "All entered parameters within reference levels",
        rows, notes,
      };
    }
    case "smart-treatment-builder": {
      const stages: [string, string][] = [];
      if (bool(v, "sediment")) stages.push(["1. Sediment pre-filter", "Removes grit/sand; protects everything downstream. Cannot remove dissolved contaminants."]);
      if (bool(v, "iron") || bool(v, "sulfur")) stages.push(["2. Iron / sulfur oxidation filter", "Oxidises and filters iron, manganese and hydrogen sulfide. Needs correct pH and backwash drain."]);
      if (bool(v, "hardness")) stages.push(["3. Ion-exchange water softener", "Removes hardness minerals. Size with the softener calculator; needs salt and a drain."]);
      if (bool(v, "chlorine")) stages.push(["4. Whole-house carbon filter", "Reduces chlorine, taste and odor. Does not soften or disinfect."]);
      if (bool(v, "bacteria")) stages.push(["5. UV disinfection", "Inactivates bacteria/viruses in clear water. Fix the contamination source first; lamp replaced per manufacturer."]);
      if (bool(v, "drinking")) stages.push(["6. Under-sink RO (kitchen tap)", "Purified drinking/cooking water; reduces many dissolved contaminants including lead/nitrate when certified."]);
      if (stages.length === 0) stages.push(["No stages selected", "Tick the problems confirmed by a water test — do not buy treatment for unconfirmed problems."]);
      const peak = Math.max(6, num(v, "people") * 2.5);
      return {
        headline: stages.length > 1 || bool(v, "sediment") ? `Proposed sequence: ${stages.length} stage(s) in order` : "Confirm problems with a test first",
        rows: [...stages, ["Planning peak flow for sizing", `about ${fmt(peak, 1)} gpm (verify with peak-flow tool)`], ["Source", str(v, "source") === "well" ? "Private well — annual bacteria/nitrate testing applies" : "City water — review your Consumer Confidence Report"]],
        notes: [
          str(v, "maintenance") === "low" ? "Low-maintenance preference: favour backwashing media systems over frequent cartridge changes where suitable." : "Keep spare cartridges/salt on hand and set calendar reminders.",
          "This is a sequence framework, not a design. Size each stage for flow and contaminant load from a real test.",
        ],
      };
    }
    case "filter-compatibility-finder": {
      const housing = str(v, "housing");
      const families: Record<string, { family: string; dims: string }> = {
        slim10: { family: '10" × 2.5" slim cartridge', dims: 'about 9.75–10" long × 2.5" diameter' },
        bigblue10: { family: '10" × 4.5" Big Blue cartridge', dims: 'about 9.75–10" long × 4.5" diameter' },
        slim20: { family: '20" × 2.5" slim cartridge', dims: 'about 20" long × 2.5" diameter' },
        bigblue20: { family: '20" × 4.5" Big Blue cartridge', dims: 'about 20" long × 4.5" diameter' },
        inline: { family: "Inline cartridge (1/4\" or 3/8\" push-fit / threaded)", dims: "varies — match connection type and length" },
        ro: { family: "RO membrane (commonly 1812 / 2012 size)", dims: "match membrane size code and GPD rating" },
        fridge: { family: "Refrigerator filter (model-specific)", dims: "match the exact OEM part number — look-alikes vary" },
      };
      const f = families[housing] ?? families.bigblue10;
      const mediaNames: Record<string, string> = { sediment: "Sediment", "carbon-block": "Carbon block", gac: "Granular activated carbon", iron: "Iron reduction", softening: "Softening/scale" };
      const dimsMatch = Math.abs(num(v, "lengthIn") - (housing.includes("20") ? 20 : 10)) <= 1 || housing === "inline" || housing === "ro" || housing === "fridge";
      return {
        headline: `Cartridge family: ${f.family}`,
        rows: [
          ["Standard family", f.family], ["Typical dimensions", f.dims],
          ["Your measured size", `${fmt(num(v, "lengthIn"), 2)}" × ${fmt(num(v, "diameterIn"), 2)}"`],
          ["Media requested", mediaNames[str(v, "media")] ?? str(v, "media")],
          ["Dimension check", dimsMatch ? "Consistent with family" : "⚠ Measurements differ from family — re-measure"],
        ],
        notes: ["Similar dimensions alone do NOT prove compatibility. Confirm OEM part number or manufacturer cross-reference, end-cap style, micron/flow rating and certification scope before buying."],
      };
    }
    case "troubleshooting-assistant": {
      const symptom = str(v, "symptom"), source = str(v, "source"), scope = str(v, "scope");
      const paths: Record<string, { title: string; steps: string[]; stop: string }> = {
        "low-pressure": { title: "Low pressure", steps: ["Note scope: one fixture (clean aerator/cartridge) vs whole house (system).", "Check/replace clogged sediment or whole-house filter cartridges.", source === "well" ? "Read the pressure-tank gauge: normal cut-in/cut-out cycling?" : "Check the pressure-reducing valve and main shutoff are fully open.", "Measure static vs running pressure with a hose-bib gauge."], stop: "Pressure falling over days, or pump running continuously — call a well contractor/plumber." },
        "no-water": { title: "No water", steps: ["Check other fixtures and neighbours (city outage?).", source === "well" ? "Check breaker (visual only), pressure switch, and for frozen/burst lines." : "Check main shutoff and meter; look for a burst pipe.", "Look/listen for leaks — shut off main if flooding."], stop: "No power fault found and pump silent, or any flooding — licensed professional now." },
        "brown-water": { title: "Brown/orange water", steps: ["Run cold water 5–10 minutes: clearing suggests disturbance/sediment.", "Check if hot-only (water heater sediment/anode) or cold too (source/iron).", "Inspect/replace sediment filter; note staining pattern.", "Test for iron and manganese before buying treatment."], stop: "Sudden change with odor or illness in the home — test and contact health department/utility." },
        "rotten-egg": { title: "Rotten-egg odor", steps: ["Hot only → water-heater anode reaction; cold too → hydrogen sulfide in source.", "Check a freshly drawn cold glass away from the sink drain (drain odor mimics it).", "Test for sulfur/iron/bacteria on well water."], stop: "Strong gas odor indoors could be a gas leak, not water — leave and call the gas utility/emergency line." },
        "cloudy": { title: "Cloudy water", steps: ["Glass test: clears bottom-up = air bubbles (harmless).", "Particles settling = sediment; check filters.", "Cloudy + slime/odor = test for bacteria."], stop: "Cloudiness after flooding or with illness — test before drinking." },
        "slow-ro": { title: "Slow RO output", steps: ["Check storage-tank air charge per manual (empty tank).", "Replace pre/post filters if overdue.", "Measure feed pressure; cold water slows production.", "Run the RO performance analyzer before replacing the membrane."], stop: "Leaks under the sink or tank waterlogged and heavy — shut off RO feed and service it." },
        "softener": { title: "Softener problems", steps: ["Confirm bypass valve is in service position.", "Check salt level and break up any salt bridge.", "Test hardness at a tap before/after softener.", "Verify hardness setting and regeneration time in the controller."], stop: "Salty taste persisting, brine overflow, or resin in fixtures — service call." },
        "pump-cycling": { title: "Pump short-cycling", steps: ["Time the cycle: seconds = tank air-charge problem.", "Power off, drain system, check tank pre-charge = cut-in − 2 psi.", "Check for running toilets/leaks causing demand.", "Inspect pressure-switch contacts (power off)."], stop: "Do not let it cycle rapidly for days — it destroys pumps. Well contractor if pre-charge will not hold." },
        "septic-backup": { title: "Septic backup", steps: ["STOP water use now. Keep people/pets away from sewage.", "One drain slow = local clog; all drains/gurgling = system.", "Check effluent filter if you have surface access and know how.", "Call a licensed pumper/inspector; do not open the tank."], stop: "Sewage in the home or yard is a health hazard — professional help immediately." },
        "septic-odor": { title: "Septic odor", steps: ["Check dry floor drains/traps (pour in water).", "Check vent stack for blockage (visual from ground).", "Wet/soggy area over tank or field = possible failure.", "Review pumping history — overdue tanks vent odor."], stop: "Strong indoor sewer-gas odor with headaches/nausea — ventilate, leave, call professionals." },
      };
      const p = paths[symptom] ?? paths["low-pressure"];
      return {
        headline: `${p.title}: safe first checks`,
        rows: p.steps.map((s, i): [string, string] => [`Step ${i + 1}`, s]),
        notes: [`Stop and call a professional: ${p.stop}`, scope === "one" ? "One-fixture scope usually means a local clog, not a system failure." : "Whole-house scope points to system-level causes."],
      };
    }
    case "ro-performance-analyzer": {
      const feed = num(v, "feedTds"), product = num(v, "productTds");
      const rejection = feed > 0 ? ((feed - product) / feed) * 100 : 0;
      const verdict = rejection >= 95 ? "Excellent rejection" : rejection >= 90 ? "Acceptable — monitor trend" : rejection >= 80 ? "Below par — investigate pre-filters, pressure, membrane age" : "Poor — membrane or system fault likely";
      return {
        headline: `TDS rejection: ${fmt(rejection, 1)}% — ${verdict}`,
        rows: [["Feed TDS", `${fmt(feed)} ppm`], ["Product TDS", `${fmt(product)} ppm`], ["Rejection ((Feed−Product)/Feed×100)", `${fmt(rejection, 1)}%`], ["Verdict", verdict]],
        notes: [
          num(v, "feedPressure") > 0 && num(v, "feedPressure") < 40 ? "Feed pressure under ~40 psi depresses rejection — a booster pump may be needed (check manual)." : "Measure at the RO faucet after running 30 seconds, with a calibrated meter.",
          "Below ~90% is a prompt to investigate, not proof of membrane failure.",
        ],
      };
    }
    case "well-testing-planner": {
      const tests: [string, string][] = [
        ["Total coliform & E. coli (annual baseline)", "EPA/CDC private-well guidance"],
        ["Nitrate (annual baseline)", "EPA/CDC private-well guidance"],
        ["pH, TDS, hardness (baseline chemistry)", "Treatment sizing + corrosion check"],
      ];
      if (bool(v, "agriculture")) tests.push(["Nitrate + pesticides/herbicides panel", "Context: nearby agriculture"]);
      if (bool(v, "septicNearby")) tests.push(["Nitrate, coliform, chloride", "Context: septic influence"]);
      if (bool(v, "industry")) tests.push(["VOCs, metals, petroleum compounds panel", "Context: industry/mining/fuel history"]);
      if (bool(v, "oldPlumbing")) tests.push(["Lead & copper (first-draw)", "Context: pre-1986 plumbing"]);
      if (bool(v, "previousDetection")) tests.push(["Repeat of previously detected parameter + bacteria", "Context: previous detection"]);
      if (bool(v, "newBaby")) tests.push(["Nitrate before formula use (urgent)", "Context: infant in home"]);
      if (bool(v, "staining")) tests.push(["Iron, manganese, sulfur, tannins as indicated", "Context: staining/odor"]);
      return {
        headline: num(v, "yearsSinceTest") >= 1 ? "Testing is due — recommended panel below" : "Recommended test panel",
        rows: tests,
        notes: ["Use a state-certified laboratory; follow sampling instructions exactly.", "Ask your state health department about locally important contaminants (e.g. arsenic, radon, PFAS) — geology varies."],
      };
    }
    case "septic-maintenance-planner": {
      const interval = septicIntervalYears(num(v, "tankGallons"), num(v, "occupants"), bool(v, "garbageDisposal"));
      const dueInYears = interval - num(v, "yearsSincePumped");
      const pumpDate = new Date(Date.now() + Math.max(dueInYears, 0) * 365.25 * 86400000);
      const pumpISO = pumpDate.toISOString().slice(0, 10);
      const rows: [string, string][] = [
        ["Pumping interval estimate", `every ${fmt(interval, 1)} years`],
        ["Next pump-out", dueInYears <= 0 ? "Due now" : pumpISO],
        ["Every 6 months", bool(v, "effluentFilter") ? "Clean effluent filter; check risers/lids secure" : "Check risers/lids secure; walk drain field for wet spots/odor"],
        ["Annually", "Review water use, fix leaks, check baffles at next service, update records"],
        ["Ongoing", "No wipes/grease/chemicals; spread laundry; keep vehicles off field"],
      ];
      return {
        headline: dueInYears <= 0 ? "Septic pumping due now — schedule below" : `Next pumping around ${pumpISO}`,
        rows,
        notes: ["Never enter a septic tank. Surface checks only.", "Download the calendar reminder (.ics) below."],
        ics: [{ title: "Septic tank pumping due", dateISO: pumpISO, description: "Septic pumping due (estimate). Book a licensed pumper and record scum/sludge measurements." }],
      };
    }
    case "side-by-side-comparison": {
      const products = [1, 2, 3, 4].map((i) => ({
        name: str(v, `name${i}`).trim(), price: num(v, `price${i}`), annual: num(v, `annual${i}`), capacity: num(v, `capacity${i}`),
      })).filter((p) => p.name !== "");
      const rows: [string, string][] = products.map((p) => {
        const five = p.price + p.annual * 5;
        const per1k = num(v, "annualGallons") > 0 ? (five / (num(v, "annualGallons") * 5)) * 1000 : 0;
        return [p.name, `5-yr ${money(five)} · ${money(per1k)}/1,000 gal · capacity ${p.capacity ? fmt(p.capacity) + " gal" : "—"}`];
      });
      const cheapest = products.length ? products.reduce((a, b) => (a.price + a.annual * 5 <= b.price + b.annual * 5 ? a : b)) : null;
      return {
        headline: cheapest ? `Lowest 5-year cost: ${cheapest.name} (${money(cheapest.price + cheapest.annual * 5)})` : "Enter at least one product",
        rows,
        notes: ["Cheapest is not automatically suitable — compare certified contaminant claims and flow/capacity on equal terms."],
      };
    }
    case "water-quality-risk-assessment": {
      let score = 0; const factors: [string, string][] = [];
      const add = (pts: number, label: string) => { score += pts; factors.push([label, `+${pts}`]); };
      if (str(v, "source") === "well") add(2, "Private well (owner-responsible testing)");
      if (str(v, "homeAge") === "pre1950") add(3, "Home built before 1950");
      else if (str(v, "homeAge") === "pre1986") add(2, "Home built 1950–1985 (lead solder era)");
      else if (str(v, "homeAge") === "unknown") add(1, "Home age unknown");
      if (str(v, "pipe") === "lead") add(4, "Lead pipe material");
      else if (str(v, "pipe") === "galvanised") add(2, "Galvanised pipe");
      else if (str(v, "pipe") === "unknown") add(1, "Pipe material unknown");
      if (num(v, "yearsSinceTest") >= 5) add(3, "No water test in 5+ years");
      else if (num(v, "yearsSinceTest") >= 1) add(1, "No water test in past year");
      if (bool(v, "landUseRisk")) add(2, "Agriculture/industry/fuel nearby");
      if (str(v, "source") === "city" && !bool(v, "ccrReviewed")) add(1, "Consumer Confidence Report not reviewed");
      if (bool(v, "symptoms")) add(2, "Staining/odor/taste/particles present");
      const level = score >= 9 ? "High priority — test soon and broadly" : score >= 5 ? "Moderate — schedule testing" : "Lower — keep routine testing";
      return {
        headline: `Risk score ${score} — ${level}`,
        rows: [...factors, ["Total score", String(score)], ["Priority", level]],
        notes: ["Testing priorities only — not a health diagnosis. A low score does not prove water is safe; only a certified lab test does."],
      };
    }
    case "total-cost-of-ownership-comparison": {
      const opts: [string, number, number][] = [
        ["Bottled water", 0, num(v, "bottledMonthly") * 12],
        ["Pitcher filter", num(v, "pitcherUpfront"), num(v, "pitcherAnnual")],
        ["Under-sink RO", num(v, "roUpfront"), num(v, "roAnnual")],
        ["Whole-house filtration", num(v, "wholeUpfront"), num(v, "wholeAnnual")],
      ];
      const rows: [string, string][] = opts.map(([name, up, annual]) => [name, `5-yr ${money(up + annual * 5)} · 10-yr ${money(up + annual * 10)}`]);
      const cheapest5 = opts.reduce((a, b) => (a[1] + a[2] * 5 <= b[1] + b[2] * 5 ? a : b));
      return {
        headline: `Lowest 5-year cost: ${cheapest5[0]} (${money(cheapest5[1] + cheapest5[2] * 5)})`,
        rows,
        notes: ["Options treat different volumes/contaminants — whole-house also protects plumbing/fixtures, bottled/pitcher only drinking water."],
      };
    }
    case "maintenance-planner": {
      const months = num(v, "monthsSinceService");
      const items: { label: string; intervalMonths: number }[] = [];
      if (bool(v, "sedimentFilter")) items.push({ label: "Sediment cartridge replacement", intervalMonths: 6 });
      if (bool(v, "carbonFilter")) items.push({ label: "Carbon filter replacement", intervalMonths: 6 });
      if (bool(v, "roSystem")) { items.push({ label: "RO pre/post filters", intervalMonths: 12 }); items.push({ label: "RO membrane check (rejection test)", intervalMonths: 24 }); }
      if (bool(v, "softener")) items.push({ label: "Softener salt check / top-up", intervalMonths: 1 });
      if (bool(v, "wellSystem")) { items.push({ label: "Well water test (bacteria + nitrate)", intervalMonths: 12 }); items.push({ label: "Pressure tank pre-charge check", intervalMonths: 12 }); }
      if (bool(v, "septicSystem")) items.push({ label: "Septic effluent filter / surface check", intervalMonths: 6 });
      const rows: [string, string][] = items.map((it) => {
        const dueIn = it.intervalMonths - (months % it.intervalMonths || 0);
        const due = new Date(Date.now() + Math.max(dueIn, 0) * 30.4 * 86400000);
        return [it.label, months >= it.intervalMonths ? `Due now / overdue (every ${it.intervalMonths} mo)` : `Next ~${due.toISOString().slice(0, 10)} (every ${it.intervalMonths} mo)`];
      });
      const ics = items.map((it) => {
        const dueIn = Math.max(it.intervalMonths - (months % it.intervalMonths || 0), 0);
        const due = new Date(Date.now() + dueIn * 30.4 * 86400000);
        return { title: it.label, dateISO: due.toISOString().slice(0, 10), description: "Home water maintenance reminder (WaterFiltrationMaintenance.com). Follow manufacturer instructions." };
      });
      return {
        headline: items.length ? `${items.length} maintenance item(s) scheduled` : "Select your equipment",
        rows: rows.length ? rows : [["No equipment selected", "Tick what you own"]],
        notes: ["Download the combined calendar (.ics) below.", "Manufacturer intervals override these planning defaults."],
        ics: ics.length ? ics : undefined,
      };
    }
    default:
      return { headline: "Tool not found", rows: [], notes: [] };
  }
}

export function buildIcs(events: { title: string; dateISO: string; description: string }[]): string {
  const stamp = new Date().toISOString().replace(/[-:]/g, "").split(".")[0] + "Z";
  const lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//WaterFiltrationMaintenance.com//EN"];
  events.forEach((e, i) => {
    const d = e.dateISO.replace(/-/g, "");
    lines.push("BEGIN:VEVENT", `UID:${Date.now()}-${i}@waterfiltrationmaintenance.com`, `DTSTAMP:${stamp}`,
      `DTSTART;VALUE=DATE:${d}`, `SUMMARY:${e.title}`, `DESCRIPTION:${e.description}`, "END:VEVENT");
  });
  lines.push("END:VCALENDAR");
  return lines.join("\r\n");
}
