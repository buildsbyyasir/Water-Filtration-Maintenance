import type { Metadata } from "next";
import Link from "next/link";
import Breadcrumbs from "@/components/Breadcrumbs";

export const metadata: Metadata = {
  title: "Water Data & Research Center",
  description: "Authoritative sources we rely on: EPA, CDC, USGS, NSF/ANSI, state health departments, certified labs and manufacturer documentation.",
  alternates: { canonical: "/research" },
};

const SOURCES: [string, string, string][] = [
  ["US EPA — Private Wells", "Well-owner testing guidance, MCL/SMCL reference levels, SepticSmart homeowner program.", "https://www.epa.gov/privatewells"],
  ["US EPA — Septic Systems", "How septic systems work, maintenance and pumping guidance.", "https://www.epa.gov/septic"],
  ["CDC — Drinking Water", "Private well safety, bacteria and health guidance.", "https://www.cdc.gov/drinking-water/"],
  ["USGS — Water Science", "Groundwater, hardness and water-quality data.", "https://www.usgs.gov/mission-areas/water-resources"],
  ["NSF — Product Certification", "Verify NSF/ANSI 42/53/58 claims for exact models.", "https://www.nsf.org/"],
  ["Water Systems Council", "Well-owner resources and wellcare guidance.", "https://www.watersystemscouncil.org/"],
  ["NGWA", "National Ground Water Association — well owner and contractor resources.", "https://www.ngwa.org/"],
  ["NOWRA", "National Onsite Wastewater Recycling Association — septic professional resources.", "https://www.nowra.org/"],
];

export default function ResearchPage() {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Water Data & Research Center" }]} />
      <div className="page-head">
        <span className="badge badge-amber">Primary Sources</span>
        <h1>Water Data &amp; Research Center</h1>
        <p>Every technical claim on this site should trace back to a primary source. These are the authorities we build on — check them directly.</p>
      </div>
      <div className="grid grid-2">
        {SOURCES.map(([name, desc, url]) => (
          <div key={name} className="card">
            <h3>{name}</h3>
            <p>{desc}</p>
            <a href={url} target="_blank" rel="noopener noreferrer">Visit official source ↗</a>
          </div>
        ))}
      </div>
      <div className="notice notice-info" style={{ marginTop: 26 }}>
        <h3>How we use sources</h3>
        <p>Regulations and health guidance come from EPA/CDC/state agencies. Product claims come from manufacturer documentation and certifier listings. Calculator formulas and assumptions are documented on each tool page and in our <Link href="/methodology">methodology</Link>. If a claim cannot be sourced, we label it an estimate or leave it out.</p>
      </div>
    </div>
  );
}
