import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Terms of Use",
  description: INFO_PAGES["terms"].intro,
  alternates: { canonical: "/terms" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["terms"]} />;
}
