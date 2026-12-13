import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Affiliate & Advertising Disclosure",
  description: INFO_PAGES["affiliate-disclosure"].intro,
  alternates: { canonical: "/affiliate-disclosure" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["affiliate-disclosure"]} />;
}
