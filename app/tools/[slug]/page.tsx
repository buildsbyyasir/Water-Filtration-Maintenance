import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { TOOLS, SITE, toolBySlug } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";
import ToolRunner from "@/components/ToolRunner";
import Dashboard from "@/components/Dashboard";
import ConversionActionBox from "@/components/ConversionActionBox";

export function generateStaticParams() {
  return TOOLS.map((t) => ({ slug: t.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  const tool = toolBySlug(slug);
  if (!tool) return {};
  return {
    title: tool.title,
    description: tool.short,
    alternates: { canonical: `/tools/${tool.slug}` },
  };
}

export default async function ToolPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const tool = toolBySlug(slug);
  if (!tool) notFound();

  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "WebApplication",
    name: tool.title,
    url: `${SITE.url}/tools/${tool.slug}`,
    applicationCategory: "UtilitiesApplication",
    operatingSystem: "Any (web browser)",
    offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
    description: tool.short,
  };

  const relatedLinks = tool.related.map((r) => {
    if (r.startsWith("/")) return { label: "Related guide", href: r };
    const t = toolBySlug(r);
    return { label: t ? t.title : r, href: `/tools/${r}` };
  });

  return (
    <div className="container">
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <Breadcrumbs items={[{ label: "Tools & Calculators", href: "/tools" }, { label: tool.title }]} />
      <div className="page-head">
        <span className="badge">{tool.category}</span>{" "}
        {tool.advanced && <span className="badge badge-amber">Advanced Tool</span>}{" "}
        <span className="badge badge-green">Free · No account</span>
        <h1 style={{ marginTop: 10 }}>{tool.title}</h1>
        <p>{tool.intro}</p>
      </div>

      {tool.slug === "home-water-dashboard" ? <Dashboard /> : <ToolRunner tool={tool} />}

      {tool.diagram && (
        <figure className="diagram">
          <img src={tool.diagram} loading="lazy" alt={tool.diagramCaption ?? tool.title} />
          <figcaption>{tool.diagramCaption}</figcaption>
        </figure>
      )}

      <div className="grid grid-2" style={{ marginTop: 26 }}>
        <section className="card" aria-label="Methodology">
          <h2>Methodology</h2>
          <p>{tool.methodology}</p>
          <p className="small muted">
            Full source priority and validation approach: <Link href="/methodology">Research &amp; Calculation Methodology</Link>.
          </p>
        </section>
        <section className="card" aria-label="Limitations">
          <h2>Limitations</h2>
          <p>{tool.limitations}</p>
          <p className="small muted">
            Educational estimate only — not engineering design. See <Link href="/safety-disclaimer">Safety Disclaimer</Link>.
          </p>
        </section>
      </div>

      <ConversionActionBox title="Next steps" internalLinks={relatedLinks.slice(0, 3)} />

      <section style={{ marginBottom: 10 }}>
        <h2>Related tools</h2>
        <div className="grid grid-3">
          {TOOLS.filter((t) => t.category === tool.category && t.slug !== tool.slug).slice(0, 3).map((t) => (
            <Link key={t.slug} href={`/tools/${t.slug}`} className="card">
              <span className="badge">{t.category}</span>
              <h3 style={{ marginTop: 10 }}>{t.title}</h3>
              <p>{t.short}</p>
            </Link>
          ))}
        </div>
      </section>
    </div>
  );
}
