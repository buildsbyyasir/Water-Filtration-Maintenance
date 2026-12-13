import type { Metadata } from "next";
import Link from "next/link";
import Breadcrumbs from "@/components/Breadcrumbs";
import { DirectorySearch } from "@/components/ZipTools";

export const metadata: Metadata = {
  title: "Professional & Service Provider Directory",
  description: "Find certified water testing labs, well drillers, septic contractors and treatment installers. Listings only after licence and service-area verification — no fabricated listings.",
  alternates: { canonical: "/professionals" },
};

export default function ProfessionalsPage() {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Professional Directory" }]} />
      <div className="page-head">
        <span className="badge badge-amber">Verified Listings Only</span>
        <h1>Professional &amp; Service Provider Directory</h1>
        <p>Testing laboratories, treatment installers, well drillers, pump specialists, septic contractors and inspectors — listed only after we verify licensing, service area and contact details.</p>
      </div>
      <DirectorySearch />
      <div className="grid grid-3" style={{ marginTop: 28 }}>
        <div className="card"><h3>🧪 Certified labs</h3><p>Use a state-certified laboratory for bacteria, lead, arsenic and nitrate testing. Your state health department publishes the certified list.</p><Link href="/states">State resources →</Link></div>
        <div className="card"><h3>🕳️ Well drillers &amp; pump specialists</h3><p>Most states license well drillers. Verify the licence, ask for the drilling log, and get itemised quotes.</p><Link href="/well-systems/well-drilling-and-installation-cost">Drilling cost guide →</Link></div>
        <div className="card"><h3>♻️ Septic contractors &amp; inspectors</h3><p>Pumping, inspection and installation usually require state/county licensing. Keep every service record.</p><Link href="/septic-systems/septic-inspections">Septic inspections →</Link></div>
      </div>
    </div>
  );
}
