import type { Metadata } from "next";
import Link from "next/link";
import { searchIndex } from "@/lib/data";
import Breadcrumbs from "@/components/Breadcrumbs";

export const metadata: Metadata = {
  title: "Search",
  description: "Search guides, calculators, brands, contaminants and state resources.",
  alternates: { canonical: "/search" },
  robots: { index: false, follow: true },
};

export default async function SearchPage({ searchParams }: { searchParams: Promise<{ q?: string }> }) {
  const { q = "" } = await searchParams;
  const query = q.trim().toLowerCase();
  const words = query.split(/\s+/).filter(Boolean);
  const results = query
    ? searchIndex()
        .map((e) => {
          const hay = `${e.title} ${e.kind} ${e.text}`.toLowerCase();
          const score = words.reduce((a, w) => a + (e.title.toLowerCase().includes(w) ? 3 : hay.includes(w) ? 1 : 0), 0);
          return { e, score };
        })
        .filter((r) => r.score > 0)
        .sort((a, b) => b.score - a.score)
        .slice(0, 40)
        .map((r) => r.e)
    : [];
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "Search" }]} />
      <div className="page-head">
        <h1>Search</h1>
        <form className="hero-search" action="/search" method="get" role="search" style={{ justifyContent: "center" }}>
          <label htmlFor="search-q" style={{ position: "absolute", left: -9999 }}>Search query</label>
          <input id="search-q" name="q" type="search" defaultValue={q} placeholder="Guides, tools, brands, states…" />
          <button type="submit" className="btn">Search</button>
        </form>
        {query && <p className="muted">{results.length} result{results.length === 1 ? "" : "s"} for “{q}”</p>}
      </div>
      {query && results.length === 0 && (
        <div className="notice notice-warn" style={{ maxWidth: 760, margin: "0 auto" }}>
          <h3>No matches for “{q}”</h3>
          <p>Try a shorter term — e.g. “softener”, “septic”, “iron”, “pressure tank” — or browse the <Link href="/tools">tools hub</Link>.</p>
        </div>
      )}
      <div className="grid grid-3">
        {results.map((r) => (
          <Link key={r.href + r.title} href={r.href} className="card">
            <span className="badge">{r.kind}</span>
            <h3 style={{ marginTop: 10 }}>{r.title}</h3>
            <p>{r.text.slice(0, 140)}{r.text.length > 140 ? "…" : ""}</p>
          </Link>
        ))}
      </div>
    </div>
  );
}
