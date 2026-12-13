import type { Metadata } from "next";
import { TOOLS } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";
import ToolsFilter from "@/components/ToolsFilter";

export const metadata: Metadata = {
  title: "All 28 Water Tools & Calculators",
  description: "Free calculators for water softeners, well pumps, pressure tanks, septic systems, RO performance, filter replacement and lifecycle cost — with transparent methodology.",
  alternates: { canonical: "/tools" },
};

export default function ToolsPage() {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Tools & Calculators" }]} />
      <div className="page-head">
        <span className="badge badge-amber">28 Working Tools</span>
        <h1>Tools &amp; Calculators</h1>
        <p>Every tool shows its formula, assumptions and limitations. Inputs stay in your browser — no account, no uploads, no hidden lead forms.</p>
      </div>
      <ToolsFilter tools={TOOLS} />
      <div className="notice notice-info" style={{ marginTop: 28 }}>
        <h3>How to trust a calculator</h3>
        <p>Each tool page explains its methodology, the standards or planning assumptions behind it, and where the estimate stops being reliable. Read our <a href="/methodology">research &amp; calculation methodology</a> for source priority and validation.</p>
      </div>
    </div>
  );
}
