import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Research & Calculation Methodology",
  description: INFO_PAGES["methodology"].intro,
  alternates: { canonical: "/methodology" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["methodology"]} />;
}
