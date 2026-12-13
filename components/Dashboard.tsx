"use client";
import { useEffect, useState } from "react";

interface RecordItem { id: string; kind: string; title: string; date: string; detail: string }
const KEY = "wfm-dashboard-records-v1";
const KINDS = ["Equipment", "Water test", "Filter change", "Septic pumping", "Well service", "Inspection", "Other"];

export default function Dashboard() {
  const [records, setRecords] = useState<RecordItem[]>([]);
  const [kind, setKind] = useState(KINDS[0]);
  const [title, setTitle] = useState("");
  const [date, setDate] = useState(() => new Date().toISOString().slice(0, 10));
  const [detail, setDetail] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    try {
      const raw = localStorage.getItem(KEY);
      if (raw) setRecords(JSON.parse(raw));
    } catch { /* corrupted storage: start fresh */ }
  }, []);

  function save(next: RecordItem[]) {
    setRecords(next);
    try { localStorage.setItem(KEY, JSON.stringify(next)); } catch { setError("Browser storage is full or blocked."); }
  }
  function add(e: React.FormEvent) {
    e.preventDefault();
    if (!title.trim()) { setError("Give the record a title, e.g. 'Sediment filter 10x4.5 replaced'."); return; }
    setError("");
    save([{ id: String(Date.now()), kind, title: title.trim(), date, detail: detail.trim() }, ...records]);
    setTitle(""); setDetail("");
  }
  function remove(id: string) { save(records.filter((r) => r.id !== id)); }
  function exportJson() {
    const blob = new Blob([JSON.stringify(records, null, 2)], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = "home-water-records.json"; a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="calc-layout">
      <form className="calc-panel" onSubmit={add} aria-label="Add a record">
        <h2>Add a record</h2>
        <div className="field">
          <label htmlFor="dash-kind">Record type</label>
          <select id="dash-kind" value={kind} onChange={(e) => setKind(e.target.value)}>
            {KINDS.map((k) => <option key={k} value={k}>{k}</option>)}
          </select>
        </div>
        <div className="field">
          <label htmlFor="dash-title">Title</label>
          <input id="dash-title" type="text" value={title} onChange={(e) => setTitle(e.target.value)}
            placeholder="e.g. Water softener installed — 32,000 grain" />
        </div>
        <div className="field">
          <label htmlFor="dash-date">Date</label>
          <input id="dash-date" type="date" value={date} onChange={(e) => setDate(e.target.value)} />
        </div>
        <div className="field">
          <label htmlFor="dash-detail">Details (model, results, contractor…)</label>
          <input id="dash-detail" type="text" value={detail} onChange={(e) => setDetail(e.target.value)} />
        </div>
        {error && <p className="error" role="alert" style={{ color: "var(--danger)", fontWeight: 600 }}>{error}</p>}
        <button type="submit" className="btn btn-block">Save record</button>
        <p className="small muted" style={{ marginTop: 10 }}>
          Stored only in this browser (localStorage). Nothing is uploaded. Export a backup before clearing browser data.
        </p>
      </form>
      <section className="calc-panel" aria-label="Your records">
        <h2>Your records ({records.length})</h2>
        {records.length === 0 ? (
          <div className="result-empty"><p>No records yet.<br />Add your equipment, last test, filter changes and septic pumping to build your home water history.</p></div>
        ) : (
          <>
            {records.map((r) => (
              <div className="record-row" key={r.id}>
                <div>
                  <span className="badge">{r.kind}</span>{" "}
                  <strong>{r.title}</strong>
                  <div className="small muted">{r.date}{r.detail ? ` — ${r.detail}` : ""}</div>
                </div>
                <button type="button" className="btn btn-outline" onClick={() => remove(r.id)} aria-label={`Delete ${r.title}`}>Delete</button>
              </div>
            ))}
            <button type="button" className="btn btn-teal btn-block" onClick={exportJson}>⬇ Export records (JSON backup)</button>
          </>
        )}
      </section>
    </div>
  );
}
