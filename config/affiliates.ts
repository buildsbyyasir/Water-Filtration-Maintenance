/**
 * Central affiliate / partner configuration.
 * All partners are DISABLED placeholders until a real program approval and
 * tracking URL exist. ConversionActionBox falls back to internal links
 * while `enabled` is false. Never paste a tracking URL here without approval.
 */
export interface AffiliatePartner {
  id: string;
  name: string;
  category: "filtration" | "testing" | "local-services";
  enabled: boolean;
  url: string | null; // tracking URL once approved
  disclosure: string;
}

export const affiliatePartners: AffiliatePartner[] = [
  { id: "springwell", name: "SpringWell", category: "filtration", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "pelican-pentair", name: "Pelican / Pentair", category: "filtration", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "ispring", name: "iSpring", category: "filtration", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "apec", name: "APEC Water", category: "filtration", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "aquasana", name: "Aquasana", category: "filtration", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "amazon-associates", name: "Amazon Associates", category: "filtration", enabled: false, url: null, disclosure: "As an Amazon Associate we earn from qualifying purchases." },
  { id: "tap-score", name: "Tap Score / SimpleLab", category: "testing", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "watercheck", name: "National Testing Laboratories / WaterCheck", category: "testing", enabled: false, url: null, disclosure: "Affiliate link — we may earn a commission at no extra cost to you." },
  { id: "angi", name: "Angi", category: "local-services", enabled: false, url: null, disclosure: "Partner link — we may be compensated for qualified referrals." },
  { id: "thumbtack", name: "Thumbtack", category: "local-services", enabled: false, url: null, disclosure: "Partner link — we may be compensated for qualified referrals." },
  { id: "networx", name: "Networx", category: "local-services", enabled: false, url: null, disclosure: "Partner link — we may be compensated for qualified referrals." },
];

export function getPartner(id: string): AffiliatePartner | undefined {
  return affiliatePartners.find((p) => p.id === id);
}
