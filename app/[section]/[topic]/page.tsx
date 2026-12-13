import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { HUBS, BRANDS, hubBySlug, brandBySlug, toolBySlug } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";
import ConversionActionBox from "@/components/ConversionActionBox";

export function generateStaticParams() {
  const params: { section: string; topic: string }[] = [];
  for (const hub of HUBS) for (const topic of hub.topics) params.push({ section: hub.slug, topic: topic.slug });
  for (const brand of BRANDS) params.push({ section: "brands", topic: brand.slug });
  return params;
}

export async function generateMetadata({ params }: { params: Promise<{ section: string; topic: string }> }): Promise<Metadata> {
  const { section, topic } = await params;
  if (section === "brands") {
    const brand = brandBySlug(topic);
    if (!brand) return {};
    return {
      title: `${brand.name} — Documentation, Parts & Compatibility Guidance`,
      description: `${brand.name} ${brand.categories.join(", ")}: how to verify manuals, cartridge part numbers and certification scope from manufacturer documentation.`,
      alternates: { canonical: `/brands/${brand.slug}` },
    };
  }
  const hub = hubBySlug(section);
  const t = hub?.topics.find((x) => x.slug === topic);
  if (!hub || !t) return {};
  return { title: t.title, description: t.summary, alternates: { canonical: `/${hub.slug}/${t.slug}` } };
}

export default async function TopicPage({ params }: { params: Promise<{ section: string; topic: string }> }) {
  const { section, topic } = await params;

  /* Brand profile */
  if (section === "brands") {
    const brand = brandBySlug(topic);
    if (!brand) notFound();
    return (
      <div className="container">
        <Breadcrumbs items={[{ label: "Brands & Product Database", href: "/brands" }, { label: brand.name }]} />
        <div className="page-head">
          <span className="badge">{brand.categories.join(" · ")}</span>
          <h1 style={{ marginTop: 10 }}>{brand.name}</h1>
          <p>Manufacturer directory entry. We do not publish invented specifications, prices or rankings for {brand.name} products.</p>
        </div>
        <div className="sidebar-layout">
          <aside className="sidebar">
            <h3>Before you buy or replace</h3>
            <ul>
              <li><Link href="/tools/filter-compatibility-finder">Filter Compatibility Finder</Link></li>
              <li><Link href="/tools/filter-replacement-interval-calculator">Replacement Interval Calculator</Link></li>
              <li><Link href="/treatment-technologies/nsf-ansi-certifications">NSF/ANSI Certifications Explained</Link></li>
              <li><Link href="/products/reading-product-specifications">Reading Product Specifications</Link></li>
            </ul>
          </aside>
          <article className="prose">
            <h2>Verify from manufacturer documentation</h2>
            <p>{brand.note}</p>
            <ul className="checks">
              <li>Find the exact model number on the equipment label, then the official manual for that model.</li>
              <li>Cartridges: confirm OEM part number, dimensions, end-cap style, micron and flow rating.</li>
              <li>Certification: check the exact model and claims (NSF/ANSI 42, 53, 58) on the certifier's listing — “tested to” is not certified.</li>
              <li>Warranty: read exclusions for iron, pressure, freezing and installation requirements.</li>
              <li>Replacement intervals: the manufacturer's schedule overrides any generic calculator.</li>
            </ul>
            <div className="notice notice-warn">
              <strong>Compatibility warning:</strong> similar dimensions alone do not prove a part fits.
              Always confirm an OEM part number or manufacturer cross-reference.
            </div>
            <ConversionActionBox
              title="Check compatibility and running cost"
              internalLinks={[
                { label: "Compatibility Finder", href: "/tools/filter-compatibility-finder" },
                { label: "Lifecycle Cost Calculator", href: "/tools/filter-lifecycle-cost-calculator" },
                { label: "All brands", href: "/brands" },
              ]}
            />
          </article>
        </div>
      </div>
    );
  }

  const hub = hubBySlug(section);
  const t = hub?.topics.find((x) => x.slug === topic);
  if (!hub || !t) notFound();
  const tool = t.tool ? toolBySlug(t.tool) : undefined;
  const siblings = hub.topics.filter((x) => x.slug !== t.slug).slice(0, 6);
  const isTroubleshooting = hub.slug === "troubleshooting";

  return (
    <div className="container">
      <Breadcrumbs items={[{ label: hub.title, href: `/${hub.slug}` }, { label: t.title }]} />
      <div className="page-head">
        <span className="badge">{hub.nav}</span>
        <h1 style={{ marginTop: 10 }}>{t.title}</h1>
        <p>{t.summary}</p>
        <p className="small muted">Editorial status: researched guide, not field-tested by us. Sources and method: <Link href="/methodology">methodology</Link> · <Link href="/editorial-policy">editorial policy</Link></p>
      </div>

      <div className="sidebar-layout">
        <aside className="sidebar">
          <h3>More in {hub.nav}</h3>
          <ul>
            {siblings.map((s) => (
              <li key={s.slug}><Link href={`/${hub.slug}/${s.slug}`}>{s.title}</Link></li>
            ))}
            <li><Link href={`/${hub.slug}`}>← All {hub.title}</Link></li>
          </ul>
          {tool && (
            <>
              <h3 style={{ marginTop: 20 }}>Related tool</h3>
              <Link href={`/tools/${tool.slug}`} className="btn btn-block">{tool.title}</Link>
            </>
          )}
        </aside>

        <article className="prose">
          {isTroubleshooting && (
            <div className="notice notice-danger">
              <h2 style={{ marginTop: 0 }}>What to Do in the First 15 Minutes</h2>
              <ul className="checks">
                <li>Stop damage first: main shutoff if flooding or a burst pipe.</li>
                <li>Sewage or E. coli: stop use/drinking, keep people and pets clear.</li>
                <li>Visual checks only — no live electrical, pressurised or in-tank work.</li>
                <li>Gas odor: leave and call the gas utility/emergency line.</li>
              </ul>
            </div>
          )}

          <h2>Key points</h2>
          <ul className="checks">
            {t.keyPoints.map((k) => <li key={k}>{k}</li>)}
          </ul>

          <h2>How to approach it</h2>
          <p>
            Start from evidence: a water test for quality questions, measured pressure/flow for
            equipment questions, and service records for maintenance questions. Match the solution
            to the confirmed problem, size it for your household's real demand, and check the
            manufacturer's documentation for the exact model before spending money.
          </p>
          {t.steps && (
            <ol>
              {t.steps.map((s) => <li key={s}>{s}</li>)}
            </ol>
          )}

          <h2>DIY vs professional</h2>
          <p>
            Homeowners can safely handle testing, cartridge changes, salt top-ups, surface
            inspections and record-keeping. Licensed professionals should handle well drilling and
            pump work, septic tank entry/pumping and system design, electrical work, and anything
            requiring a permit in your state or county. When in doubt, stop and call one — see the{" "}
            <Link href="/professionals">professional directory</Link> and{" "}
            <Link href="/states">state resources</Link>.
          </p>

          {t.warning && (
            <div className="notice notice-warn" role="note">
              <strong>⚠ Safety note:</strong> {t.warning}
            </div>
          )}

          <h2>Reference levels &amp; standards</h2>
          <div className="table-wrap">
            <table>
              <thead><tr><th>Reference</th><th>What it means</th><th>Source type</th></tr></thead>
              <tbody>
                <tr><td>EPA MCL</td><td>Health-based maximum contaminant level for public water systems; benchmark for private wells</td><td>Federal regulation</td></tr>
                <tr><td>EPA SMCL</td><td>Aesthetic/operational guidance (taste, odor, staining)</td><td>Federal guidance</td></tr>
                <tr><td>NSF/ANSI 42 / 53 / 58</td><td>Aesthetic / health / RO product certification claims — scope is claim-specific</td><td>Product standard</td></tr>
                <tr><td>State &amp; county code</td><td>Well construction, septic design, setbacks and permits — overrides general guidance</td><td>Local regulation</td></tr>
              </tbody>
            </table>
          </div>

          <ConversionActionBox
            title="Your next step"
            internalLinks={[
              ...(tool ? [{ label: tool.title, href: `/tools/${tool.slug}` }] : []),
              { label: `All ${hub.title}`, href: `/${hub.slug}` },
              { label: "All 28 tools", href: "/tools" },
            ]}
          />
        </article>
      </div>
    </div>
  );
}
