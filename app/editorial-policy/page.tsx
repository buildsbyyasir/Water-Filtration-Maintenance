import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Editorial Policy",
  description: INFO_PAGES["editorial-policy"].intro,
  alternates: { canonical: "/editorial-policy" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["editorial-policy"]} />;
}
