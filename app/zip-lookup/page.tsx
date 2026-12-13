import type { Metadata } from "next";
import Breadcrumbs from "@/components/Breadcrumbs";
import { ZipLookup } from "@/components/ZipTools";

export const metadata: Metadata = {
  title: "ZIP Code Water Lookup",
  description: "Local water information by ZIP code — honestly labeled. We never invent hardness values or present county averages as household measurements.",
  alternates: { canonical: "/zip-lookup" },
};

export default function ZipPage() {
  return (
    <div className="container">
      <Breadcrumbs items={[{ label: "ZIP Code Lookup" }]} />
      <div className="page-head">
        <span className="badge badge-amber">Honest Local Data</span>
        <h1>ZIP Code Water Lookup</h1>
        <p>Hardness, groundwater and septic rules vary by street, aquifer and county. Until verified local data exists for your ZIP, we say so — and show you how to get real numbers for your home.</p>
      </div>
      <ZipLookup />
    </div>
  );
}
