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
  ["🧪", "Test My Water", "Which tests, which lab, how to read results", "/tools/well-testing-planner"],
  ["📊", "Understand My Water Quality", "Compare results with EPA reference levels", "/tools/water-quality-report-analyzer"],
  ["💧", "Choose a Water Filter", "Whole-house, under-sink and RO guidance", "/water-filtration"],
  ["🧮", "Calculate Water Requirements", "Softener, pump, tank and septic sizing", "/tools"],
  ["🔍", "Troubleshoot a Water Problem", "Symptom-first safe checks", "/troubleshooting"],
  ["🛠️", "Maintain My Water System", "Intervals, reminders and records", "/maintenance"],
  ["♻️", "Understand My Septic System", "Pumping, maintenance and warning signs", "/septic-systems"],
  ["📍", "Find Local Water Professionals", "Verified directory and state resources", "/professionals"],
];

export default function HomePage() {
  const featured = TOOLS.filter((t) =>
    ["water-softener-size-calculator", "septic-pumping-frequency-calculator", "well-pump-sizing-calculator",
     "water-quality-report-analyzer", "pressure-tank-drawdown-calculator", "filter-replacement-interval-calculator"].includes(t.slug));
  return (
    <>
      <section className="hero">
        <div className="container hero-grid">
          <div>
            <span className="badge badge-amber">Home Water · Private Well · Septic</span>
            <h1 style={{ marginTop: 12 }}>Understand, size and maintain your home water system</h1>
            <p style={{ fontSize: "1.08rem", color: "var(--slate)" }}>
              Free calculators with transparent formulas, guides that show their sources,
              and maintenance tools that keep records in your browser. No invented prices,
              no fake reviews, no account required.
            </p>
            <form className="hero-search" action="/search" method="get" role="search">
              <label htmlFor="hero-search" style={{ position: "absolute", left: -9999 }}>Search the site</label>
              <input id="hero-search" name="q" type="search" placeholder="Try: softener size, septic pumping, iron filter, pressure tank…" />
              <button type="submit" className="btn">Search</button>
            </form>
            <p className="small muted">
              Popular: <Link href="/tools/water-softener-size-calculator">Softener size</Link> ·{" "}
              <Link href="/tools/septic-tank-size-calculator">Septic tank size</Link> ·{" "}
              <Link href="/tools/water-hardness-converter">Hardness converter</Link> ·{" "}
              <Link href="/zip-lookup">ZIP lookup</Link>
            </p>
          </div>
          <div>
            {/* Separate image asset, referenced by path (never embedded) */}
            <img src="/images/homepage/hero-home-water.svg" alt="Home water, private well and septic systems overview illustration"
              width={800} height={500} loading="eager" style={{ borderRadius: 12, border: "1px solid var(--border)" }} />
          </div>
        </div>
      </section>

      <section className="section">
        <div className="container">
          <div className="section-head"><h2>What do you need to do?</h2></div>
          <div className="task-grid">
            {TASKS.map(([icon, title, text, href]) => (
              <Link key={title} href={href} className="task-card">
                <span style={{ fontSize: "1.6rem" }} aria-hidden="true">{icon}</span>
                <strong>{title}</strong><span>{text}</span>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 0 }}>
        <div className="container">
          <div className="notice notice-danger" role="note">
            <h3>🚨 Emergency? What to do in the first 15 minutes</h3>
            <ul className="checks">
              <li><strong>Sewage backup:</strong> stop water use, keep people/pets away, call a licensed septic pumper. Never open or enter a tank.</li>
              <li><strong>No water (well):</strong> check breaker visually, look for burst/frozen pipes, shut off main if flooding.</li>
              <li><strong>E. coli detected:</strong> do not drink the water; use bottled water and contact your health department.</li>
              <li><strong>Strong gas odor:</strong> leave the building and call the gas utility/emergency line — do not assume it is the water.</li>
            </ul>
            <Link href="/troubleshooting" className="btn btn-teal">Open troubleshooting guides</Link>
          </div>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 0 }}>
        <div className="container">
          <div className="section-head">
            <h2>Guide hubs</h2>
            <Link href="/tools">All 28 tools & calculators →</Link>
          </div>
          <div className="grid grid-3">
            {HUBS.map((h) => (
              <Link key={h.slug} href={`/${h.slug}`} className="card">
                <div className="card-icon" aria-hidden="true">{h.icon}</div>
                <h3>{h.title}</h3>
                <p>{h.intro}</p>
                <strong>{h.topics.length > 0 ? `${h.topics.length} guides` : "Brand directory"} →</strong>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="section" style={{ paddingTop: 0 }}>
        <div className="container">
          <div className="section-head"><h2>Most-used calculators</h2><Link href="/tools">Browse all tools →</Link></div>
          <div className="grid grid-3">
            {featured.map((t) => (
              <Link key={t.slug} href={`/tools/${t.slug}`} className="card">
                <span className="badge">{t.category}</span>
                <h3 style={{ marginTop: 10 }}>{t.title}</h3>
                <p>{t.short}</p>
                <strong>Calculate →</strong>
              </Link>
            ))}
          </div>
          <figure className="diagram">
            <img src="/diagrams/whole-house-well-treatment-train.svg" loading="lazy"
              alt="Diagram of a whole-house well water treatment train: pump, pressure tank, sediment filter, iron filter, softener, UV and RO faucet" />
            <figcaption>Whole-house well water treatment train — correct stage order. Only install stages your test results justify.</figcaption>
          </figure>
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
