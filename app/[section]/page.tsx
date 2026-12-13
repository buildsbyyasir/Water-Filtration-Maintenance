import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { HUBS, BRANDS, TOOLS, hubBySlug } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";
import BrandSearch from "@/components/BrandSearch";
import ConversionActionBox from "@/components/ConversionActionBox";

export function generateStaticParams() {
  return HUBS.map((h) => ({ section: h.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ section: string }> }): Promise<Metadata> {
  const { section } = await params;
  const hub = hubBySlug(section);
  if (!hub) return {};
  return { title: hub.title, description: hub.intro, alternates: { canonical: `/${hub.slug}` } };
}

const HUB_DIAGRAMS: Record<string, { src: string; caption: string }> = {
  "water-filtration": { src: "/diagrams/ro-five-stage-flow.svg", caption: "Five-stage reverse osmosis flow — sediment, carbon, membrane, storage tank and polishing filter." },
  "well-systems": { src: "/diagrams/whole-house-well-treatment-train.svg", caption: "Whole-house well treatment train in correct stage order." },
  "septic-systems": { src: "/diagrams/septic-system-cross-section.svg", caption: "Conventional septic system cross-section: tank layers, baffles, distribution box and drain field." },
  "treatment-technologies": { src: "/diagrams/softener-regeneration.svg", caption: "Ion-exchange softener regeneration cycle." },
  maintenance: { src: "/diagrams/pressure-tank-cutaway.svg", caption: "Pressure tank cutaway — bladder, pre-charge valve, switch and gauge." },
};

export default async function SectionPage({ params }: { params: Promise<{ section: string }> }) {
  const { section } = await params;
  const hub = hubBySlug(section);
  if (!hub) notFound();
  const diagram = HUB_DIAGRAMS[hub.slug];
  const relatedTools = TOOLS.filter((t) =>
    (hub.slug === "septic-systems" && t.category === "Septic") ||
    (hub.slug === "well-systems" && t.category === "Well Systems") ||
    (hub.slug === "water-filtration" && t.category === "Filtration") ||
    (hub.slug === "water-quality-testing" && t.category === "Water Quality") ||
    (hub.slug === "maintenance" && t.category === "Maintenance") ||
    (hub.slug === "products" && (t.category === "Comparison" || t.category === "Cost")) ||
    (hub.slug === "troubleshooting" && t.slug === "troubleshooting-assistant") ||
    (hub.slug === "treatment-technologies" && t.slug === "smart-treatment-builder")
  ).slice(0, 6);

  return (
    <div className="container">
      <Breadcrumbs items={[{ label: hub.title }]} />
      <div className="page-head">
        <span style={{ fontSize: "2.2rem" }} aria-hidden="true">{hub.icon}</span>
        <h1>{hub.title}</h1>
        <p>{hub.intro}</p>
      </div>
      <img src={hub.image} alt={`${hub.title} overview illustration`} width={800} height={500} loading="lazy"
        style={{ borderRadius: 12, border: "1px solid var(--border)", margin: "0 auto 26px", maxWidth: 760 }} />

      {hub.slug === "troubleshooting" && (
        <div className="notice notice-danger">
          <h2>What to Do in the First 15 Minutes</h2>
          <ul className="checks">
            <li><strong>Stop the damage:</strong> shut off water at the main if there is flooding or a burst pipe.</li>
            <li><strong>Sewage backup:</strong> stop all water use, keep people/pets away, call a licensed septic pumper. Never open or enter a tank.</li>
            <li><strong>No water (well):</strong> visual breaker check only, look for frozen/burst lines — no live electrical work.</li>
            <li><strong>Bacteria/E. coli result:</strong> do not drink; bottled water until your health department clears it.</li>
            <li><strong>Gas odor:</strong> leave and call the gas utility/emergency line.</li>
          </ul>
          <Link href="/tools/troubleshooting-assistant" className="btn">Run the Troubleshooting Assistant</Link>
        </div>
      )}

      {hub.slug === "brands" ? (
        <>
          <BrandSearch brands={BRANDS} />
          <div className="notice notice-warn" style={{ marginTop: 24 }}>
            <h3>Compatibility warning</h3>
            <p>Similar dimensions do not prove a cartridge fits your system. Confirm the OEM part number or a manufacturer cross-reference, end-cap style, micron/flow rating and certification scope before buying. Use the <Link href="/tools/filter-compatibility-finder">Filter Compatibility Finder</Link> to identify the standard family first.</p>
          </div>
        </>
      ) : (
        <div className="grid grid-3">
          {hub.topics.map((topic) => (
            <Link key={topic.slug} href={`/${hub.slug}/${topic.slug}`} className="card">
              <h3>{topic.title}</h3>
              <p>{topic.summary}</p>
              <strong>Read guide →</strong>
            </Link>
          ))}
        </div>
      )}

      {diagram && (
        <figure className="diagram">
          <img src={diagram.src} loading="lazy" alt={diagram.caption} />
          <figcaption>{diagram.caption}</figcaption>
        </figure>
      )}

      {relatedTools.length > 0 && (
        <section style={{ marginTop: 30 }}>
          <h2>Related calculators &amp; tools</h2>
          <div className="grid grid-3">
            {relatedTools.map((t) => (
              <Link key={t.slug} href={`/tools/${t.slug}`} className="card">
                <span className="badge">{t.category}</span>
                <h3 style={{ marginTop: 10 }}>{t.title}</h3>
                <p>{t.short}</p>
              </Link>
            ))}
          </div>
        </section>
      )}

      <ConversionActionBox
        title="Not sure where to start?"
        internalLinks={[
          { label: "Plan a water test", href: "/tools/well-testing-planner" },
          { label: "Build my treatment sequence", href: "/tools/smart-treatment-builder" },
          { label: "All 28 tools", href: "/tools" },
        ]}
      />
    </div>
  );
}
