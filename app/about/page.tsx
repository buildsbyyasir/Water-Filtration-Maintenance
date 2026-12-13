import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "About Us",
  description: INFO_PAGES["about"].intro,
  alternates: { canonical: "/about" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["about"]} />;
}
