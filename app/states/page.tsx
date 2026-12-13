import type { Metadata } from "next";
import Link from "next/link";
import { STATES } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";

export const metadata: Metadata = {
  title: "Water Resources by State (50 States)",
  description: "Private well testing, septic rules and official water resources by state — with honest data-quality labeling. No invented state rules, labs or contractors.",
  alternates: { canonical: "/states" },
};

export default function StatesPage() {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Water Resources by State" }]} />
      <div className="page-head">
        <span className="badge badge-amber">50-State Directory</span>
        <h1>Water Resources by State</h1>
        <p>Well and septic rules are set by states and counties, not by websites. Each state page points you to official sources and clearly labels what we have — and have not — verified yet.</p>
      </div>
      <div className="state-grid">
        {STATES.map((s) => (
          <Link key={s.slug} href={`/states/${s.slug}`}>{s.name} <span className="muted">({s.abbr})</span></Link>
        ))}
      </div>
      <div className="notice notice-info" style={{ marginTop: 26 }}>
        <h3>Our data-quality gate</h3>
        <p>State pages stay <strong>noindex</strong> until they contain at least three meaningful verified local data points from official sources. We would rather show an honest placeholder with official links than invent setbacks, fees, labs or regulations.</p>
      </div>
    </div>
  );
}
