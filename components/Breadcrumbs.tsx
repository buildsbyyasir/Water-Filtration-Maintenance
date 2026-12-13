import Link from "next/link";
import { SITE } from "@/lib/data";

export default function Breadcrumbs({ items }: { items: { label: string; href?: string }[] }) {
  const all = [{ label: "Home", href: "/" }, ...items];
  const jsonLd = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: all.map((item, i) => ({
      "@type": "ListItem", position: i + 1, name: item.label,
      ...(item.href ? { item: SITE.url + item.href } : {}),
    })),
  };
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
      <nav className="breadcrumbs" aria-label="Breadcrumb">
        {all.map((item, i) => (
          <span key={i}>
            {item.href && i < all.length - 1 ? <Link href={item.href}>{item.label}</Link> : <span aria-current="page">{item.label}</span>}
            {i < all.length - 1 && <span aria-hidden="true"> › </span>}
          </span>
        ))}
      </nav>
    </>
  );
}
