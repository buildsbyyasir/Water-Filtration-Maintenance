import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";
import { SITE, HUBS } from "@/lib/data";

export const metadata: Metadata = {
  metadataBase: new URL(SITE.url),
  title: {
    default: `${SITE.name} | Home Water, Well & Septic Systems`,
    template: `%s | ${SITE.name}`,
  },
  description:
    "Free calculators, guides and maintenance tools for home water filtration, private wells and septic systems for US homeowners. Transparent formulas, no fake reviews.",
  alternates: { canonical: "/" },
  openGraph: { siteName: SITE.name, type: "website", locale: "en_US" },
  robots: { index: true, follow: true },
};

const NAV: [string, string][] = [
  ["Calculators & Tools", "/tools"],
  ["Water Filtration", "/water-filtration"],
  ["Well Systems", "/well-systems"],
  ["Septic Care", "/septic-systems"],
  ["Water Quality", "/water-quality-testing"],
  ["Technologies", "/treatment-technologies"],
  ["Maintenance", "/maintenance"],
  ["Troubleshooting", "/troubleshooting"],
  ["Buying Guides", "/products"],
  ["Brands", "/brands"],
  ["50-State Directory", "/states"],
];

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="topbar">
          <div className="container">
            <span>Free tools · No account · Formulas shown, nothing invented</span>
            <span>
              <Link href="/methodology">Methodology</Link> · <Link href="/zip-lookup">ZIP Lookup</Link> ·{" "}
              <Link href="/professionals">Find Professionals</Link>
            </span>
          </div>
        </div>
        <header className="site-header">
          <div className="container">
            <div className="header-main">
              <Link href="/" className="logo" aria-label={`${SITE.name} home`}>
                <img src="/logo.svg" alt="" width={48} height={48} className="logo-img" />
                <span>
                  WATER FILTRATION
                  <small>&amp; MAINTENANCE</small>
                </span>
              </Link>
              <form className="header-search" action="/search" method="get" role="search">
                <label htmlFor="site-search" className="small muted" style={{ position: "absolute", left: -9999 }}>
                  Search guides, tools, brands
                </label>
                <input id="site-search" name="q" type="search" placeholder="Search guides, calculators, brands, states…" />
                <button type="submit" className="btn">Search</button>
              </form>
              <Link href="/tools/smart-treatment-builder" className="btn btn-teal">Build My System</Link>
            </div>
          </div>
          <nav className="main-nav" aria-label="Main navigation">
            <div className="container">
              <ul>
                {NAV.map(([label, href]) => (
                  <li key={href}><Link href={href}>{label}</Link></li>
                ))}
              </ul>
            </div>
          </nav>
        </header>

        <main>{children}</main>

        <footer className="site-footer">
          <div className="container">
            <div className="footer-grid">
              <div>
                <div className="footer-logo"><img src="/logo.svg" alt="" width={44} height={44} /><h3>Water Filtration<br/>&amp; Maintenance</h3></div>
                <p className="small">
                  Home water, private well and septic systems for US homeowners.
                  Transparent calculators, source-backed guides, and maintenance
                  tools — with no invented prices, rankings or test claims.
                </p>
                <p className="small"><Link href="/about">About us</Link> · <Link href="/contact">Contact</Link></p>
              </div>
              <div>
                <h3>Water Filtration</h3>
                <ul>
                  <li><Link href="/water-filtration/whole-house-water-filters">Whole-House Filters</Link></li>
                  <li><Link href="/water-filtration/water-softeners">Water Softeners</Link></li>
                  <li><Link href="/water-filtration/reverse-osmosis-systems">Reverse Osmosis</Link></li>
                  <li><Link href="/tools/water-softener-size-calculator">Softener Size Calculator</Link></li>
                  <li><Link href="/products">Buying Guides</Link></li>
                </ul>
              </div>
              <div>
                <h3>Well Systems</h3>
                <ul>
                  <li><Link href="/well-systems/well-pumps">Well Pumps</Link></li>
                  <li><Link href="/well-systems/pressure-tanks-and-switches">Pressure Tanks</Link></li>
                  <li><Link href="/well-systems/well-water-testing">Well Water Testing</Link></li>
                  <li><Link href="/tools/well-pump-sizing-calculator">Pump Sizing Calculator</Link></li>
                  <li><Link href="/tools/well-testing-planner">Testing Planner</Link></li>
                </ul>
              </div>
              <div>
                <h3>Septic Systems</h3>
                <ul>
                  <li><Link href="/septic-systems/septic-tank-pumping">Pumping &amp; Frequency</Link></li>
                  <li><Link href="/septic-systems/septic-maintenance">Maintenance</Link></li>
                  <li><Link href="/septic-systems/septic-failure-signs">Failure Warning Signs</Link></li>
                  <li><Link href="/tools/septic-pumping-frequency-calculator">Pumping Calculator</Link></li>
                  <li><Link href="/tools/septic-maintenance-planner">Maintenance Planner</Link></li>
                </ul>
              </div>
              <div>
                <h3>Tools &amp; Legal</h3>
                <ul>
                  <li><Link href="/tools">All 28 Tools &amp; Calculators</Link></li>
                  <li><Link href="/methodology">Research &amp; Methodology</Link></li>
                  <li><Link href="/editorial-policy">Editorial Policy</Link></li>
                  <li><Link href="/affiliate-disclosure">Affiliate Disclosure</Link></li>
                  <li><Link href="/privacy-policy">Privacy Policy</Link></li>
                  <li><Link href="/terms">Terms of Use</Link></li>
                  <li><Link href="/safety-disclaimer">Safety Disclaimer</Link></li>
                  <li><Link href="/accessibility">Accessibility</Link></li>
                </ul>
              </div>
            </div>
            <div className="footer-bottom">
              <span>© {new Date().getFullYear()} {SITE.domain}. Educational information only — not engineering, medical or legal advice.</span>
              <span>{HUBS.length} guide hubs · 28 working tools · 50 state resource pages</span>
            </div>
          </div>
        </footer>
      </body>
    </html>
  );
}
