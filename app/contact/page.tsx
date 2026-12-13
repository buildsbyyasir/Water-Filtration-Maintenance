import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Contact Us",
  description: INFO_PAGES["contact"].intro,
  alternates: { canonical: "/contact" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["contact"]} />;
}
