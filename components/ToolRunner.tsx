"use client";
import { useMemo, useState } from "react";
import type { Tool } from "@/lib/data";
import { calculate, buildIcs, type Values, type CalcResult } from "@/lib/calc";

export default function ToolRunner({ tool }: { tool: Tool }) {
  const initial: Values = useMemo(() => {
    const v: Values = {};
    for (const f of tool.fields) v[f.name] = f.def ?? (f.type === "checkbox" ? false : f.type === "number" ? 0 : "");
    return v;
  }, [tool]);
  const [values, setValues] = useState<Values>(initial);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [result, setResult] = useState<CalcResult | null>(null);

  function set(name: string, value: number | string | boolean) {
    setValues((prev) => ({ ...prev, [name]: value }));
    setErrors((prev) => ({ ...prev, [name]: "" }));
  }

  function run(e: React.FormEvent) {
    e.preventDefault();
    const errs: Record<string, string> = {};
    for (const f of tool.fields) {
      if (f.type === "number") {
        const raw = values[f.name];
        const num = typeof raw === "number" ? raw : Number(raw);
        if (raw === "" || raw === undefined || Number.isNaN(num)) {
          if (f.required) errs[f.name] = "Please enter a number.";
        } else if (num < 0) errs[f.name] = "Value cannot be negative.";
        else if (f.min !== undefined && num < f.min) errs[f.name] = `Minimum is ${f.min}.`;
        else if (f.max !== undefined && num > f.max) errs[f.name] = `Maximum is ${f.max}.`;
      }
    }
    setErrors(errs);
    if (Object.keys(errs).length > 0) { setResult(null); return; }
    const clean: Values = {};
    for (const f of tool.fields) {
      clean[f.name] = f.type === "number" ? Number(values[f.name] ?? 0) : values[f.name];
    }
    setResult(calculate(tool.slug, clean));
  }

  function downloadIcs() {
    if (!result?.ics?.length) return;
    const blob = new Blob([buildIcs(result.ics)], { type: "text/calendar" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `${tool.slug}-reminder.ics`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="calc-layout">
      <form className="calc-panel" onSubmit={run} noValidate aria-label={`${tool.title} inputs`}>
        <h2>Your inputs</h2>
        {tool.fields.map((f) => {
          const id = `field-${f.name}`;
          if (f.type === "checkbox") {
            return (
              <div className="check-field" key={f.name}>
                <input id={id} type="checkbox" checked={values[f.name] === true}
                  onChange={(e) => set(f.name, e.target.checked)} />
                <label htmlFor={id}>{f.label}</label>
              </div>
            );
          }
          return (
            <div className="field" key={f.name}>
              <label htmlFor={id}>{f.label}{f.unit ? <span className="unit"> ({f.unit})</span> : null}</label>
              {f.type === "select" ? (
                <select id={id} value={String(values[f.name] ?? "")} onChange={(e) => set(f.name, e.target.value)}>
                  {f.options?.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
                </select>
              ) : f.type === "date" ? (
                <input id={id} type="date" value={String(values[f.name] ?? "")} onChange={(e) => set(f.name, e.target.value)} />
              ) : f.type === "text" ? (
                <input id={id} type="text" value={String(values[f.name] ?? "")} onChange={(e) => set(f.name, e.target.value)} />
              ) : (
                <input id={id} type="number" inputMode="decimal" step="any" min={f.min} max={f.max}
                  value={values[f.name] === undefined ? "" : String(values[f.name])}
                  onChange={(e) => set(f.name, e.target.value === "" ? "" : Number(e.target.value))}
                  aria-invalid={!!errors[f.name]} aria-describedby={errors[f.name] ? `${id}-error` : undefined} />
              )}
              {f.help && <div className="help">{f.help}</div>}
              {errors[f.name] && <div className="error" id={`${id}-error`} role="alert">{errors[f.name]}</div>}
            </div>
          );
        })}
        <button type="submit" className="btn btn-block" style={{ fontSize: "1.05rem", padding: "14px 20px" }}>
          Calculate
        </button>
        <p className="small muted" style={{ marginTop: 10 }}>
          Free, no account. Your inputs stay in your browser — nothing is uploaded.
        </p>
      </form>

      <section className="result-panel" aria-live="polite" aria-label="Result">
        <h2>Result</h2>
        {!result ? (
          <div className="result-empty">
            <p style={{ fontSize: "2rem", margin: 0 }} aria-hidden="true">🧮</p>
            <p>Enter your numbers and press <strong>Calculate</strong>.<br />Methodology and limitations are explained below — no hidden formulas.</p>
          </div>
        ) : (
          <>
            <p className="result-headline">{result.headline}</p>
            {result.rows.length > 0 && (
              <table className="result-rows"><tbody>
                {result.rows.map(([k, val], i) => (
                  <tr key={i}><td>{k}</td><td>{val}</td></tr>
                ))}
              </tbody></table>
            )}
            {result.notes.map((note, i) => <p key={i} className="small" style={{ marginTop: 12 }}>{note}</p>)}
            {result.ics && result.ics.length > 0 && (
              <button type="button" className="btn btn-teal btn-block" onClick={downloadIcs} style={{ marginTop: 14 }}>
                📅 Download calendar reminder (.ics)
              </button>
            )}
          </>
        )}
      </section>
    </div>
  );
}
