import type { Metadata } from "next";
import InfoPage from "@/components/InfoPage";
import { INFO_PAGES } from "@/lib/info-pages";

export const metadata: Metadata = {
  title: "Accessibility Statement",
  description: INFO_PAGES["accessibility"].intro,
  alternates: { canonical: "/accessibility" },
};

export default function Page() {
  return <InfoPage data={INFO_PAGES["accessibility"]} />;
}
