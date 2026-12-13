"use client";
import { useState } from "react";
import Link from "next/link";
import type { Brand } from "@/lib/data";

export default function BrandSearch({ brands }: { brands: Brand[] }) {
  const [q, setQ] = useState("");
  const shown = brands.filter((b) =>
    (b.name + " " + b.categories.join(" ")).toLowerCase().includes(q.trim().toLowerCase()));
  return (
    <>
      <div className="field" style={{ maxWidth: 520 }}>
        <label htmlFor="brand-search">Search brands, equipment types…</label>
        <input id="brand-search" type="text" value={q} onChange={(e) => setQ(e.target.value)}
          placeholder="e.g. Pentair, softener, UV, pressure tank" />
      </div>
      <div className="grid grid-3">
        {shown.map((b) => (
          <Link key={b.slug} href={`/brands/${b.slug}`} className="card">
            <h3>{b.name}</h3>
            <p>{b.categories.join(" · ")}</p>
            <strong>Documentation & part-number guidance →</strong>
          </Link>
        ))}
      </div>
      {shown.length === 0 && <p className="muted">No brand matches “{q}”. Try a manufacturer name or equipment type.</p>}
    </>
  );
}
