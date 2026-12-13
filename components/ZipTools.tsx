"use client";
import { useState } from "react";
import Link from "next/link";

function useZip() {
  const [zip, setZip] = useState("");
  const [error, setError] = useState("");
  const [submitted, setSubmitted] = useState<string | null>(null);
  function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!/^\d{5}$/.test(zip.trim())) { setError("Enter a valid 5-digit US ZIP code."); setSubmitted(null); return; }
    setError(""); setSubmitted(zip.trim());
  }
  return { zip, setZip, error, submitted, submit };
}

export function ZipLookup() {
  const { zip, setZip, error, submitted, submit } = useZip();
  return (
    <div className="calc-panel" style={{ maxWidth: 760, margin: "0 auto" }}>
      <form onSubmit={submit} noValidate>
        <div className="field">
          <label htmlFor="zip-input">Your ZIP code</label>
          <input id="zip-input" type="text" inputMode="numeric" maxLength={5} value={zip}
            onChange={(e) => setZip(e.target.value.replace(/[^\d]/g, ""))} placeholder="e.g. 90210"
            aria-invalid={!!error} />
          {error && <div className="error" role="alert">{error}</div>}
        </div>
        <button type="submit" className="btn btn-block">Look up local water information</button>
      </form>
      {submitted && (
        <div className="notice notice-warn" role="status">
          <h3>No verified local dataset for ZIP {submitted} yet</h3>
          <p>
            We do not invent hardness values, well depths or septic rules for your ZIP code.
            County averages are not household measurements, so until we hold verified,
            sourced local data for {submitted}, this page will say so plainly.
          </p>
          <p><strong>What you can do now:</strong></p>
          <ul className="checks">
            <li>City water: read your utility's Consumer Confidence Report, then test at your tap for lead if your home is older.</li>
            <li>Private well: run the <Link href="/tools/well-testing-planner">well testing planner</Link> and use a state-certified lab.</li>
            <li>Find official state resources on our <Link href="/states">state directory</Link>.</li>
            <li>Analyse any results you already have with the <Link href="/tools/water-quality-report-analyzer">report analyzer</Link>.</li>
          </ul>
        </div>
      )}
    </div>
  );
}

const SERVICES = ["Water testing laboratory", "Water treatment installer", "Well driller / pump specialist", "Septic contractor / pumper", "Septic inspector"];

export function DirectorySearch() {
  const { zip, setZip, error, submitted, submit } = useZip();
  const [service, setService] = useState(SERVICES[0]);
  return (
    <div className="calc-panel" style={{ maxWidth: 760, margin: "0 auto" }}>
      <form onSubmit={submit} noValidate>
        <div className="field">
          <label htmlFor="dir-service">Service needed</label>
          <select id="dir-service" value={service} onChange={(e) => setService(e.target.value)}>
            {SERVICES.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
        </div>
        <div className="field">
          <label htmlFor="dir-zip">Your ZIP code</label>
          <input id="dir-zip" type="text" inputMode="numeric" maxLength={5} value={zip}
            onChange={(e) => setZip(e.target.value.replace(/[^\d]/g, ""))} placeholder="e.g. 90210"
            aria-invalid={!!error} />
          {error && <div className="error" role="alert">{error}</div>}
        </div>
        <button type="submit" className="btn btn-block">Search verified professionals</button>
      </form>
      {submitted && (
        <div className="notice notice-info" role="status">
          <h3>No verified listings for “{service}” near {submitted} yet</h3>
          <p>
            This directory only lists professionals whose licensing, service area and contact
            details we have verified. We will not fill it with scraped or invented listings,
            so for now it is honestly empty in your area.
          </p>
          <p><strong>How to find a qualified professional today:</strong></p>
          <ul className="checks">
            <li>Ask your state health/environment department for licensed well drillers, septic installers and certified labs.</li>
            <li>Verify any licence number with the issuing state board before hiring.</li>
            <li>Get itemised written quotes and check references.</li>
            <li>See official resources by <Link href="/states">state</Link>.</li>
          </ul>
        </div>
      )}
    </div>
  );
}
