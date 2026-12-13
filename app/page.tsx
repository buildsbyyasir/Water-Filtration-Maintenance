import type { Metadata } from "next";
import Link from "next/link";
import { HUBS, TOOLS } from "@/lib/data";
import ConversionActionBox from "@/components/ConversionActionBox";

export const metadata: Metadata = {
  title: "Home Water, Well & Septic Systems — Calculators & Guides",
  description:
    "Test your water, size a softener or well pump, plan septic pumping and maintain your system with 28 free calculators and source-backed guides for US homeowners.",
  alternates: { canonical: "/" },
};

const TASKS: [string, string, string, string][] = [
  ["01", "Test My Water", "Which tests, which lab, how to sample correctly", "/tools/well-testing-planner"],
  ["02", "Understand My Results", "Compare lab values with EPA reference levels", "/tools/water-quality-report-analyzer"],
  ["03", "Choose a Water Filter", "Whole-house, under-sink and RO, sized by flow", "/water-filtration"],
  ["04", "Size My System", "Softener grains, pump HP, tank drawdown, septic gallons", "/tools"],
  ["05", "Troubleshoot a Problem", "Symptom-first checks with clear DIY limits", "/troubleshooting"],
  ["06", "Maintain My System", "Filter intervals, salt, pumping, calendar reminders", "/maintenance"],
  ["07", "Understand My Septic", "Pumping schedule, warning signs, drain field care", "/septic-systems"],
  ["08", "Find Local Resources", "State rules, directories and professional help", "/professionals"],
];

const SCHEDULE: [string, string, string][] = [
  ["Sediment pre-filter", "3–6 months", "Pressure drop across the filter, or visible loading"],
  ["Carbon filter (whole-house)", "6–12 months", "Chlorine breakthrough, taste or odor returning"],
  ["Water softener salt", "Check monthly", "Keep brine tank at least 1/3 full; never let it run empty"],
  ["RO membrane", "2–3 years", "Rejection rate falling — measure with the RO analyzer"],
  ["Well water test (bacteria + nitrate)", "Every year", "EPA guidance for private wells; test sooner after flooding"],
  ["Septic tank pumping", "Every 3–5 years", "Depends on tank size and household — calculate your interval"],
  ["Pressure tank air charge", "Every year", "Check with pump off and system drained; set 2 PSI below cut-in"],
  ["UV lamp", "Every year", "Output falls with age even if the lamp still lights"],
];

const DIAGRAMS: [string, string, string][] = [
  ["/diagrams/whole-house-well-treatment-train.svg", "Whole-house well treatment train", "Correct stage order: pump → pressure tank → sediment → iron → softener → UV → RO"],
  ["/diagrams/ro-five-stage-flow.svg", "Five-stage reverse osmosis flow", "Sediment, carbon, membrane, storage tank and polishing stage"],
  ["/diagrams/pressure-tank-cutaway.svg", "Pressure tank & switch cutaway", "Bladder, air charge, cut-in / cut-out pressures explained"],
  ["/diagrams/septic-system-cross-section.svg", "Conventional septic cross-section", "Tank, baffles, distribution box and drain field"],
  ["/diagrams/softener-regeneration.svg", "Softener regeneration cycle", "Service, backwash, brine draw, rinse and refill"],
];

export default function HomePage() {
  const featured = TOOLS.filter((t) =>
    ["water-softener-size-calculator", "septic-pumping-frequency-calculator", "well-pump-sizing-calculator",
     "water-quality-report-analyzer", "pressure-tank-drawdown-calculator", "filter-replacement-interval-calculator"].includes(t.slug));
  return (
    <>
      {/* Dark teal hero band — matches reference hub design */}
      <section className="home-hero">
        <div className="container">
          <span className="home-eyebrow">Water Filtration &amp; Maintenance · Home Water · Private Well · Septic</span>
          <h1>Understand, Size &amp; Maintain Your Home Water System</h1>
          <p className="home-hero-sub">
            28 free calculators with transparent formulas, source-backed guides and maintenance
            tools for US homeowners. No invented prices. No fake reviews. No account required.
          </p>
          <form className="home-search" action="/search" method="get" role="search">
            <label htmlFor="hero-search" style={{ position: "absolute", left: -9999 }}>Search the site</label>
            <input id="hero-search" name="q" type="search" placeholder="Search: softener size, septic pumping, iron filter, pressure tank…" />
            <button type="submit" className="btn">Search</button>
          </form>
          <div className="home-hero-links">
            <Link href="/tools/water-softener-size-calculator">Softener Size Calculator</Link>
            <Link href="/tools/septic-tank-size-calculator">Septic Tank Size</Link>
            <Link href="/tools/water-hardness-converter">Hardness Converter</Link>
            <Link href="/zip-lookup">ZIP Lookup</Link>
          </div>
          <div className="home-stats">
            <div><strong>28</strong><span>Interactive tools</span></div>
            <div><strong>75</strong><span>Guides</span></div>
            <div><strong>24</strong><span>Brand profiles</span></div>
            <div><strong>50</strong><span>State resources</span></div>
            <div><strong>5</strong><span>Technical diagrams</span></div>
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div><span className="badge badge-amber">Start here</span><h2 style={{ marginTop: 8 }}>What Do You Need to Do?</h2></div>
            <Link href="/tools">All 28 tools &amp; calculators →</Link>
          </div>
          <div className="task-grid">
            {TASKS.map(([num, title, text, href]) => (
              <Link key={title} href={href} className="task-card task-card-num">
                <span className="task-num">{num}</span>
                <strong>{title}</strong><span>{text}</span>
                <span className="task-go">Open →</span>
              </Link>
            ))}
          </div>

          <div className="notice notice-danger" role="note" style={{ marginTop: 26 }}>
            <h3>Emergency? What to Do in the First 15 Minutes</h3>
            <div className="grid grid-2">
              <ul className="checks">
                <li><strong>Sewage backup:</strong> stop water use, keep people/pets away, call a licensed septic pumper. Never open or enter a tank.</li>
                <li><strong>No water (well):</strong> check breaker visually, look for burst/frozen pipes, shut off main if flooding.</li>
              </ul>
              <ul className="checks">
                <li><strong>E. coli detected:</strong> do not drink the water; use bottled water and contact your health department.</li>
                <li><strong>Strong gas odor:</strong> leave the building and call the gas utility/emergency line — do not assume it is the water.</li>
              </ul>
            </div>
            <Link href="/troubleshooting" className="btn btn-teal">Open Troubleshooting Guides</Link>
          </div>
        </div>
      </section>

      <section className="section home-band">
        <div className="container">
          <div className="section-head">
            <div><span className="badge">Guide hubs</span><h2 style={{ marginTop: 8 }}>Home Water, Well &amp; Septic — Complete Coverage</h2></div>
          </div>
          <div className="grid grid-3">
            {HUBS.map((h) => (
              <Link key={h.slug} href={`/${h.slug}`} className="card hub-card">
                <img src={h.image} alt="" width={800} height={450} loading="lazy" />
                <div className="hub-card-body">
                  <h3>{h.title}</h3>
                  <p>{h.intro}</p>
                  <strong>{h.topics.length > 0 ? `${h.topics.length} guides` : "Brand directory"} →</strong>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div><span className="badge badge-amber">Calculators</span><h2 style={{ marginTop: 8 }}>Most-Used Sizing &amp; Diagnostic Tools</h2></div>
            <Link href="/tools">Browse all 28 tools →</Link>
          </div>
          <div className="grid grid-3">
            {featured.map((t) => (
              <Link key={t.slug} href={`/tools/${t.slug}`} className="card calc-card">
                <span className="badge">{t.category}</span>
                <h3 style={{ marginTop: 10 }}>{t.title}</h3>
                <p>{t.short}</p>
                <span className="btn btn-block">Calculate</span>
              </Link>
            ))}
          </div>

          <figure className="diagram">
            <img src="/diagrams/whole-house-well-treatment-train.svg" loading="lazy"
              alt="Diagram of a whole-house well water treatment train: pump, pressure tank, sediment filter, iron filter, softener, UV and RO faucet" />
            <figcaption>Whole-house well water treatment train — correct stage order. Only install stages your test results justify.</figcaption>
          </figure>
          <div className="grid grid-3">
            {DIAGRAMS.slice(1).map(([src, title, text]) => (
              <figure key={src} className="diagram" style={{ margin: 0 }}>
                <img src={src} alt={title} loading="lazy" />
                <figcaption><strong>{title}.</strong> {text}</figcaption>
              </figure>
            ))}
          </div>
        </div>
      </section>

      <section className="section home-band">
        <div className="container">
          <div className="section-head">
            <div><span className="badge">Maintenance</span><h2 style={{ marginTop: 8 }}>Standard Home Water Maintenance Schedule</h2></div>
            <Link href="/tools/maintenance-planner">Build my reminder plan →</Link>
          </div>
          <div className="table-wrap">
            <table>
              <thead><tr><th>Item</th><th>Typical interval</th><th>What actually decides it</th></tr></thead>
              <tbody>
                {SCHEDULE.map(([item, interval, note]) => (
                  <tr key={item}><td><strong>{item}</strong></td><td>{interval}</td><td>{note}</td></tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="small muted" style={{ marginTop: 10 }}>
            Intervals are starting points, not rules. Your water chemistry, usage and manufacturer
            documentation decide the real schedule — the planner turns these into calendar reminders.
          </p>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head">
            <div><span className="badge badge-amber">How this site works</span><h2 style={{ marginTop: 8 }}>Test First. Size Second. Buy Last.</h2></div>
          </div>
          <div className="grid grid-4">
            {[
              ["1 · Test", "Start from a real water test — hardness, iron, pH, bacteria, nitrate — not a sales claim."],
              ["2 · Understand", "Compare results with EPA reference levels and learn what each parameter means."],
              ["3 · Size", "Calculate grains, GPM, pump horsepower, tank drawdown and septic capacity with shown formulas."],
              ["4 · Maintain", "Track filter changes, salt, pumping and retests with free calendar reminders."],
            ].map(([title, text]) => (
              <div key={title} className="card"><h3>{title}</h3><p>{text}</p></div>
            ))}
          </div>
          <ConversionActionBox
            title="Start with a test, not a purchase"
            partnerId="tap-score"
            internalLinks={[
              { label: "Plan my water test", href: "/tools/well-testing-planner" },
              { label: "Analyse my results", href: "/tools/water-quality-report-analyzer" },
              { label: "Build my treatment sequence", href: "/tools/smart-treatment-builder" },
            ]}
          />
        </div>
      </section>
    </>
  );
}
