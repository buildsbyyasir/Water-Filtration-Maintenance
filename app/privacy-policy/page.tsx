import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Privacy Policy",
  description: INFO_PAGES["privacy-policy"].intro,
  alternates: { canonical: "/privacy-policy" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["privacy-policy"]} />;
}
