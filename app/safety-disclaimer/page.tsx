import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Engineering & Safety Disclaimer",
  description: INFO_PAGES["safety-disclaimer"].intro,
  alternates: { canonical: "/safety-disclaimer" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["safety-disclaimer"]} />;
}
