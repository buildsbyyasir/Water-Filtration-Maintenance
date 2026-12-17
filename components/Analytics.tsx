'use client';

import { useEffect } from 'react';
import Script from 'next/script';
import { CLARITY_PROJECT_ID, GTM_ID } from '@/lib/analytics-config';

declare global {
  interface Window {
    dataLayer?: Record<string, unknown>[];
  }
}

function push(event: string, params: Record<string, unknown> = {}) {
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({ event, ...params });
}

/**
 * Loads GTM (which carries the GA4 tag) and Microsoft Clarity when IDs are
 * configured, and reports site interactions to the data layer:
 * calculator_interaction, outbound_click, file_download, cta_click.
 * GA4 enhanced measurement covers page_view, session_start, first_visit, scroll.
 */
export default function Analytics() {
  useEffect(() => {
    let calcTimer: ReturnType<typeof setTimeout> | undefined;
    const onChange = (e: Event) => {
      const el = e.target as HTMLElement;
      if (!el.closest('input, select, textarea')) return;
      if (!window.location.pathname.startsWith('/tools/')) return;
      clearTimeout(calcTimer);
      calcTimer = setTimeout(() => push('calculator_interaction', { page_path: window.location.pathname }), 800);
    };
    const onClick = (e: MouseEvent) => {
      const a = (e.target as HTMLElement).closest('a') as HTMLAnchorElement | null;
      if (!a || !a.href) return;
      const url = new URL(a.href, window.location.href);
      if (/\.(pdf|csv|xlsx?|zip|docx?)$/i.test(url.pathname)) {
        push('file_download', { file_name: url.pathname.split('/').pop(), link_url: a.href });
      } else if (url.origin !== window.location.origin) {
        push('outbound_click', { link_url: a.href, link_text: (a.textContent || '').trim().slice(0, 80) });
      }
      if (a.dataset.cta || a.className.includes('cta')) {
        push('cta_click', { link_url: a.href, link_text: (a.textContent || '').trim().slice(0, 80) });
      }
    };
    document.addEventListener('change', onChange);
    document.addEventListener('input', onChange);
    document.addEventListener('click', onClick);
    return () => {
      document.removeEventListener('change', onChange);
      document.removeEventListener('input', onChange);
      document.removeEventListener('click', onClick);
    };
  }, []);

  return (
    <>
      {GTM_ID ? (
        <>
          <Script id="gtm" strategy="afterInteractive">
            {`(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','${GTM_ID}');`}
          </Script>
          <noscript>
            <iframe src={`https://www.googletagmanager.com/ns.html?id=${GTM_ID}`} height="0" width="0" style={{ display: 'none', visibility: 'hidden' }} title="gtm" />
          </noscript>
        </>
      ) : null}
      {CLARITY_PROJECT_ID ? (
        <Script id="clarity" strategy="afterInteractive">
          {`(function(c,l,a,r,i,t,y){c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);})(window,document,"clarity","script","${CLARITY_PROJECT_ID}");`}
        </Script>
      ) : null}
    </>
  );
}
