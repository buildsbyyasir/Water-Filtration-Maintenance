# Shared block helpers for the deep-content batches (zdeep_b*.py). Not a page module itself.
CHECKED = 'checked Dec 14, 2026'


def H(t): return {"t": "h2", "text": t}
def P(t): return {"t": "p", "text": t}
def UL(*items): return {"t": "ul", "items": list(items)}
def OL(*items): return {"t": "ol", "items": list(items)}
def TB(head, rows): return {"t": "table", "head": list(head), "rows": [list(r) for r in rows]}
def CO(tone, title, text): return {"t": "callout", "tone": tone, "title": title, "text": text}
def CARDS(*pairs): return {"t": "cards", "items": [{"h": h, "t": t} for h, t in pairs]}
def DIY(*rows): return {"t": "diy", "rows": [list(r) for r in rows]}
def CTA(title, text, *links): return {"t": "cta", "title": title, "text": text, "links": [{"label": a, "href": b} for a, b in links]}
def M(i): return {"t": "media", "i": i}
def SLOT(kind, name, alt, brief): return {"t": "slot", "kind": kind, "name": name, "alt": alt, "brief": brief}
def Q(q, a): return {"q": q, "a": a}
def L(label, href): return {"label": label, "href": href}


NO_RANK = CO("info", "How this guide works:", "no “top 10” lists, star ratings or paid placement. You get the specifications that decide fit, the certifications to verify and tools to size your own system. Product claims appear only when the manufacturer or certifier documents them.")
PRICE_NOTE = CO("info", "About the prices:", "ranges are national figures published by the cost-data sites named in each row (" + CHECKED + "), not quotes we collected. Use them to sanity-check two or three itemized local quotes.")
SEPTIC_SAFETY = CO("danger", "Safety:", "never open, enter or lean into a septic tank or pump chamber. Septic gases can kill within minutes and lids can collapse. Inspections, pumping and repairs are licensed-professional work.")
CERT_STEPS = OL("Find the exact model number on the unit or in the manual.",
                "Look it up on the certifier’s own listing — NSF, WQA or IAPMO R&T.",
                "Check which contaminants are listed: “tested to” a standard is not the same as “certified to” it.",
                "Compare the certified capacity and flow rate with the marketing claims.")

def ORIG(): return {"t": "orig_all"}
