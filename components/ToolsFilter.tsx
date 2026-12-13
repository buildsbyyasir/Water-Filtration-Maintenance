"use client";
import { useState } from "react";
import Link from "next/link";
import type { Tool } from "@/lib/data";

const CATEGORIES = ["All", "Filtration", "Water Quality", "Well Systems", "Septic", "Maintenance", "Comparison", "Cost"];

export default function ToolsFilter({ tools }: { tools: Tool[] }) {
  const [cat, setCat] = useState("All");
  const shown = cat === "All" ? tools : tools.filter((t) => t.category === cat);
  return (
    <>
      <div className="filter-row" role="group" aria-label="Filter tools by category">
        {CATEGORIES.map((c) => (
          <button key={c} type="button" className="chip" aria-pressed={cat === c} onClick={() => setCat(c)}>
            {c} ({c === "All" ? tools.length : tools.filter((t) => t.category === c).length})
          </button>
        ))}
      </div>
      <div className="grid grid-3">
        {shown.map((t) => (
          <Link key={t.slug} href={`/tools/${t.slug}`} className="card">
            <span className="badge">{t.category}</span>{t.advanced && <> <span className="badge badge-amber">Advanced</span></>}
            <h3 style={{ marginTop: 10 }}>{t.title}</h3>
            <p>{t.short}</p>
            <strong>Open tool →</strong>
          </Link>
        ))}
      </div>
      {shown.length === 0 && <p className="muted">No tools in this category yet.</p>}
    </>
  );
}
