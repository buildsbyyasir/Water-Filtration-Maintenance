import fs from 'node:fs';
import path from 'node:path';
import type { Metadata, Viewport } from 'next';
import Script from 'next/script';
import './globals.css';
import { SITE_NAME, SITE_URL } from '@/lib/pages';
import Analytics from '@/components/Analytics';

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  applicationName: SITE_NAME,
  icons: { icon: '/icon.svg' },
  verification: { other: { 'msvalidate.01': '9D6FDFF74AB52DA74309962E6E861542', 'p:domain_verify': 'edcfeab35f1c0cd0b4b27c4aa5a6d2c2' } },
};

export const viewport: Viewport = { width: 'device-width', initialScale: 1, themeColor: '#1F4E5F' };

const FONT_FACES = fs.readFileSync(path.join(process.cwd(), 'public', 'fonts', 'fonts.css'), 'utf8');

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        {/* Same Inter, Poppins and JetBrains Mono files as Google Fonts, served from this site (no third-party request). */}
        <link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossOrigin="" />
        <link rel="preload" href="/fonts/poppins-latin-600-normal.woff2" as="font" type="font/woff2" crossOrigin="" />
        {/* @font-face rules inlined so they do not block rendering with an extra request */}
        <style dangerouslySetInnerHTML={{ __html: FONT_FACES }} />
      </head>
      <body>
        <Analytics />
        {children}
        <Script src="/_dc/site.js" strategy="afterInteractive" />
      </body>
    </html>
  );
}
