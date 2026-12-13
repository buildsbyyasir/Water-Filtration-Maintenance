import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { STATES } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";
import ConversionActionBox from "@/components/ConversionActionBox";

export function generateStaticParams() {
  return STATES.map((s) => ({ state: s.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ state: string }> }): Promise<Metadata> {
  const { state } = await params;
  const s = STATES.find((x) => x.slug === state);
  if (!s) return {};
  return {
    title: `${s.name} Well, Septic & Water Testing Resources`,
    description: `Official-source starting points for private well testing, septic rules and certified labs in ${s.name}. Verified local data is added only from official sources.`,
    alternates: { canonical: `/states/${s.slug}` },
    // Data-quality gate: noindex until >=3 verified local data points are added.
    robots: { index: false, follow: true },
  };
}

export default async function StatePage({ params }: { params: Promise<{ state: string }> }) {
  const { state } = await params;
  const s = STATES.find((x) => x.slug === state);
  if (!s) notFound();

  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Water Resources by State", href: "/states" }, { label: s.name }]} />
      <div className="page-head">
        <span className="badge badge-amber">{s.abbr} · Official Sources</span>
        <h1 style={{ marginTop: 10 }}>{s.name} Water Resources</h1>
        <p>Private well testing, septic regulations and certified laboratories in {s.name} — starting from official sources, with honest labeling of what is verified.</p>
      </div>

      <div className="notice notice-warn">
        <h3>Verification status: official links stage</h3>
        <p>
          We have not yet verified {s.name}-specific setbacks, permit fees, pumping rules or laboratory
          lists from primary sources, so we do not publish numbers for them. This page stays{" "}
          <strong>noindex</strong> until at least three meaningful local data points are verified from
          official {s.name} sources. Federal guidance below applies in every state; {s.name} and your
          county may be stricter.
        </p>
      </div>

      <div className="grid grid-2">
        <section className="card">
          <h2>Private wells in {s.name}</h2>
          <ul className="checks">
            <li>Test total coliform/E. coli and nitrates at least annually (EPA/CDC guidance).</li>
            <li>Use a laboratory certified by {s.name} — your state health/environment department publishes the list.</li>
            <li>Well construction, driller licensing and permits are regulated by {s.name} and often your county.</li>
            <li>Keep drilling logs, pump records and dated test results together.</li>
          </ul>
          <p>
            <a href="https://www.epa.gov/privatewells" target="_blank" rel="noopener noreferrer">EPA Private Wells ↗</a>{" · "}
            <a href="https://www.cdc.gov/drinking-water/" target="_blank" rel="noopener noreferrer">CDC Drinking Water ↗</a>
          </p>
          <Link href="/tools/well-testing-planner" className="btn btn-teal">Plan my well test</Link>
        </section>

        <section className="card">
          <h2>Septic systems in {s.name}</h2>
          <ul className="checks">
            <li>Septic design, setbacks, inspection and pumping rules are set by {s.name} and your county health department.</li>
            <li>Typical homeowner guidance: pump every 3–5 years depending on tank size and occupants — local rules may require more.</li>
            <li>Use licensed pumpers/inspectors and keep scum/sludge measurements on record.</li>
            <li>Never enter a septic tank.</li>
          </ul>
          <p>
            <a href="https://www.epa.gov/septic" target="_blank" rel="noopener noreferrer">EPA Septic Systems ↗</a>
          </p>
          <Link href="/tools/septic-pumping-frequency-calculator" className="btn btn-teal">Pumping frequency calculator</Link>
        </section>

        <section className="card">
          <h2>City water in {s.name}</h2>
          <ul className="checks">
            <li>Read your utility's annual Consumer Confidence Report.</li>
            <li>Test at your own tap for lead if your home predates 1986 plumbing rules.</li>
            <li>Report taste, odor or color changes to your utility first.</li>
          </ul>
          <Link href="/water-quality-testing/consumer-confidence-reports" className="btn btn-outline">Reading your report</Link>
        </section>

        <section className="card">
          <h2>Finding official {s.name} resources</h2>
          <ul className="checks">
            <li>{s.name} Department of Health / Environmental Quality — drinking water and onsite wastewater programs.</li>
            <li>County health department — septic permits, inspections and well records.</li>
            <li>State-certified laboratory list for drinking-water testing.</li>
            <li>Licensing boards for well drillers and septic installers.</li>
          </ul>
          <p className="small muted">Official agency links for {s.name} are added here only after verification against the agency's own website.</p>
        </section>
      </div>

      <ConversionActionBox
        title={`Next steps in ${s.name}`}
        internalLinks={[
          { label: "Well testing planner", href: "/tools/well-testing-planner" },
          { label: "Septic maintenance planner", href: "/tools/septic-maintenance-planner" },
          { label: "All state resources", href: "/states" },
        ]}
      />
    </div>
  );
}
