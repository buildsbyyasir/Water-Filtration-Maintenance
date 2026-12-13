import Link from "next/link";
import { getPartner } from "@/config/affiliates";

/**
 * Contextual next-step box. While a partner is disabled in
 * config/affiliates.ts it shows honest internal links only — no fake
 * affiliate buttons, no fabricated urgency.
 */
export default function ConversionActionBox({
  title = "Your next step",
  partnerId,
  internalLinks,
}: {
  title?: string;
  partnerId?: string;
  internalLinks: { label: string; href: string }[];
}) {
  const partner = partnerId ? getPartner(partnerId) : undefined;
  const live = partner?.enabled && partner.url;
  return (
    <aside className="conversion-box" aria-label={title}>
      <h3>{title}</h3>
      <div style={{ display: "flex", gap: 10, flexWrap: "wrap" }}>
        {live && (
          <a className="btn" href={partner!.url!} rel="sponsored nofollow noopener" target="_blank">
            Visit {partner!.name}
          </a>
        )}
        {internalLinks.map((l, i) => (
          <Link key={l.href} className={i === 0 && !live ? "btn" : "btn btn-outline"} href={l.href}>
            {l.label}
          </Link>
        ))}
      </div>
      <p className="disclosure">
        {live
          ? partner!.disclosure
          : "No paid placement here yet. These are our own guides and tools. See our Affiliate & Advertising Disclosure for how this site earns revenue."}{" "}
        <Link href="/affiliate-disclosure">Disclosure</Link>
      </p>
    </aside>
  );
}
