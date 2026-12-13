import type { InfoPageData } from "@/components/InfoPage";

export const INFO_PAGES: Record<string, InfoPageData> = {
  about: {
    title: "About Us",
    intro: "WaterFiltrationMaintenance.com helps US homeowners understand, size and maintain home water filtration, private well and septic systems — with transparent tools and no invented claims.",
    sections: [
      { heading: "What this site is", body: ["A utility-first resource: 28 working calculators and planning tools, guide hubs for filtration, wells, septic systems, water quality, technologies, maintenance and troubleshooting, a brands database, and state resource pages.", "Every tool shows its methodology and limitations. Every guide distinguishes verified standards from planning estimates."] },
      { heading: "What we do not do", body: ["We do not publish fake reviews, invented prices, fabricated local data, or hands-on test claims we have not performed. We do not invent authors, engineer credentials or reviewer identities. Where a page has not been reviewed by a named specialist, its editorial status says so.", "We are not a contractor, laboratory, or engineering firm, and nothing here replaces a licensed professional, a certified lab test, or your state/county code."] },
      { heading: "How the site earns revenue", body: ["Through display advertising and, where programs are approved, clearly disclosed affiliate or partner links placed after useful information. See the Affiliate & Advertising Disclosure."] },
    ],
  },
  contact: {
    title: "Contact Us",
    intro: "Corrections, source suggestions and partnership enquiries are welcome. We read everything; safety-related corrections are prioritised.",
    sections: [
      { heading: "Corrections", body: ["Found a wrong formula, standard or claim? Send the page URL, the statement, and a primary source (EPA/CDC/state agency, certifier listing, or manufacturer documentation). Verified corrections are made promptly and noted under our Corrections Policy."] },
      { heading: "Professional listings", body: ["Licensed labs, drillers, septic contractors and installers may request directory verification. Listings require licence, service-area and contact verification — we do not sell unverified placements."] },
      { heading: "What we cannot do", body: ["We cannot diagnose your water from a description, design a permitted septic/well system, or provide medical advice. For contamination concerns, contact your state/local health department and a certified laboratory."] },
    ],
  },
  "editorial-policy": {
    title: "Editorial Policy",
    intro: "How content is researched, written, reviewed and updated — and the claims we refuse to make.",
    sections: [
      { heading: "Source priority", body: ["Regulations and health guidance: EPA, CDC, USGS and state/county agencies. Product claims: manufacturer documentation and certifier (NSF/ANSI) listings for the exact model. Standards vs regulations are labelled separately; recommendations are distinguished from mandatory rules."] },
      { heading: "No fabricated authority", body: ["No invented authors, credentials, reviewers, field tests, product tests, homeowner stories, prices, rankings or local data. Comparisons use specifications, certification scope and lifecycle arithmetic with reader-entered prices.", "Where no named specialist has reviewed a page, the page shows a transparent editorial status instead of a fake byline."] },
      { heading: "Updates", body: ["Pages are updated when standards, manufacturer documentation or verified corrections change the guidance. Cost content always carries its assumptions and scope; old prices are never presented as current national averages."] },
    ],
  },
  methodology: {
    title: "Research & Calculation Methodology",
    intro: "The formulas, reference levels and validation approach behind our 28 tools — so you can check our work.",
    sections: [
      { heading: "Calculator principles", body: ["Each tool documents its formula on its own page. Examples: softener sizing from people × use × compensated hardness (iron/manganese allowances stated); static pressure loss at 0.433 psi per foot of elevation; Hazen–Williams friction loss; pressure-tank drawdown from Boyle's law on the air charge; RO rejection = ((Feed TDS − Product TDS) ÷ Feed TDS) × 100.", "Planning assumptions (e.g. 75 gallons per person per day) are adjustable inputs, labelled as assumptions — never presented as measurements of your home."] },
      { heading: "Reference levels", body: ["Water-quality comparisons use EPA maximum contaminant levels (MCLs, health-based) and secondary MCLs (SMCLs, aesthetic/operational), labelled as such. Private wells are not regulated by MCLs; they are used as health benchmarks. Hardness conversion uses 1 gpg = 17.1 mg/L with the USGS-style classification scale."] },
      { heading: "Validation & limits", body: ["Formulas are checked against worked examples and manufacturer sizing methods. Every tool states its limitations: preliminary sizing is not permit-ready design, horsepower bands do not replace pump curves, and soil planning bands do not replace a perc test and local code table.", "Regional costs are never invented: cost tools do arithmetic on prices and rates you enter from your own quotes."] },
      { heading: "Corrections", body: ["Verified errors are corrected promptly under the Corrections Policy, with the source that prompted the change."] },
    ],
  },
  "corrections-policy": {
    title: "Corrections Policy",
    intro: "How we handle errors — openly and quickly.",
    sections: [
      { heading: "Reporting an error", body: ["Send the page URL, the incorrect statement, and a primary source. Safety-related corrections (contamination, septic, electrical, pressure) are prioritised."] },
      { heading: "What happens next", body: ["We verify against the primary source, correct the page and any affected calculator, and note material changes. If a claim cannot be verified, it is labelled an estimate or removed."] },
      { heading: "No silent rewrites of record", body: ["Material corrections to standards, formulas or safety guidance are acknowledged rather than quietly overwritten."] },
    ],
  },
  "privacy-policy": {
    title: "Privacy Policy & Local Browser Storage",
    intro: "Zero-login calculators, local-storage records, and exactly what data this site does and does not collect.",
    sections: [
      { heading: "Zero-login calculator privacy", body: ["All 28 calculators run in your browser. Inputs are not uploaded, stored on our servers, or tied to an identity. No account or email is required to use any core tool."] },
      { heading: "LocalStorage & browser storage", body: ["The Home Water Management Dashboard saves equipment, test and maintenance records only in your browser's local storage on your device. We cannot see, back up or recover them. Export a JSON backup before clearing browser data. Calendar (.ics) reminders are generated locally as file downloads."] },
      { heading: "Analytics & cookies", body: ["If analytics or advertising cookies are enabled, they are used to understand aggregate usage and serve ads, subject to applicable consent requirements. We do not sell personal information."] },
      { heading: "Partner referrals", body: ["If you follow a disclosed affiliate/partner link or request a quote from a third party, that company's privacy policy governs data you give them. We do not send your calculator inputs to partners."] },
      { heading: "Your rights", body: ["Depending on your state (e.g. CCPA/CPRA, VCDPA), you may have rights to access, correct or delete personal information we hold. Since core tools hold none, most requests resolve to browser storage you control."] },
    ],
  },
  terms: {
    title: "Terms of Use",
    intro: "The terms that govern use of WaterFiltrationMaintenance.com and its tools.",
    sections: [
      { heading: "Educational information only", body: ["Content and calculators are educational estimates, not engineering design, medical advice, legal advice, or a substitute for licensed professionals, certified laboratory testing, manufacturer instructions, or state/county code."] },
      { heading: "Your responsibilities", body: ["Verify sizing, compatibility, permits and safety requirements for your exact equipment and jurisdiction before purchase, installation or repair. Follow manufacturer instructions, which override generic guidance."] },
      { heading: "Intellectual property", body: ["Site content, diagrams and tools are provided for personal, non-commercial use. Manufacturer names belong to their owners; directory listings do not imply endorsement."] },
      { heading: "Liability", body: ["To the fullest extent permitted by law, we are not liable for decisions made from estimates without professional verification. If you do not agree, do not use the site."] },
    ],
  },
  "affiliate-disclosure": {
    title: "Affiliate & Advertising Disclosure",
    intro: "How this site earns revenue, and how that does — and does not — influence guidance.",
    sections: [
      { heading: "Revenue sources", body: ["Display advertising and, where programs are approved, affiliate commissions and qualified-referral partnerships. Affiliate links are disclosed near the module and use sponsored/nofollow attributes.", "Partner configuration is centralised; until a program is approved and a tracking URL exists, conversion boxes show only our own internal guides and tools — never placeholder affiliate buttons."] },
      { heading: "Editorial independence", body: ["Commissions never decide sizing formulas, reference levels, or whether a technology is recommended for a confirmed problem. We publish no fake rankings and no prices we have not sourced; cost tools use your numbers."] },
      { heading: "Your cost", body: ["Affiliate commissions do not increase your price. Always compare specifications, certification scope and lifecycle cost before buying."] },
    ],
  },
  "safety-disclaimer": {
    title: "Engineering & Safety Disclaimer",
    intro: "Read this before acting on any guide or calculator result.",
    sections: [
      { heading: "Not engineering design", body: ["Calculators provide preliminary planning estimates. Well construction, pump selection, septic design, drain-field sizing and plumbing design require site evaluation, local code compliance, permits where applicable, and licensed professionals."] },
      { heading: "Hard safety rules", body: ["Never enter a septic tank or confined space — gases can kill. Do not work on live electrical circuits or pressurised equipment unless qualified. Do not bypass safety controls. Boiling does not remove chemical contaminants and is not universal treatment; follow public-health guidance for your specific result.", "Sewage backup, E. coli detection, strong gas odor, or flooding: stop, keep people/pets clear, and contact licensed professionals, your health department, utility or emergency services as appropriate."] },
      { heading: "Health", body: ["Water-quality comparisons against EPA reference levels do not diagnose health risk and cannot declare water safe. Discuss exceedances with your state drinking-water program or a certified laboratory."] },
    ],
  },
  accessibility: {
    title: "Accessibility Statement",
    intro: "Our commitment to a site everyone can use, and how to report barriers.",
    sections: [
      { heading: "What we do", body: ["Semantic headings and landmarks, labelled form controls, keyboard-operable navigation and filters, visible focus states, descriptive alt text for diagrams and images, and layouts that work from small phones to large desktops without horizontal scrolling."] },
      { heading: "Known limits", body: ["Technical diagrams are images with captions and alt text; the same information is summarised in surrounding text and calculator methodology. If any content is inaccessible to you, contact us and we will provide it in an accessible format."] },
      { heading: "Feedback", body: ["Accessibility feedback is treated as a defect report and prioritised alongside corrections."] },
    ],
  },
};
