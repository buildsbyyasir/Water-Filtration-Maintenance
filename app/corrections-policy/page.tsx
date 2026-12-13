import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Corrections Policy",
  description: INFO_PAGES["corrections-policy"].intro,
  alternates: { canonical: "/corrections-policy" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["corrections-policy"]} />;
}
