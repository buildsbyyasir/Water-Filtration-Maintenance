import fs from 'node:fs';
import Link from 'next/link';
import path from 'node:path';

function part(name: string): string {
  return fs.readFileSync(path.join(process.cwd(), 'content', 'pages', name + '.html'), 'utf8');
}

export default function NotFound() {
  return (
    <>
      <div dangerouslySetInnerHTML={{ __html: part('_header-notfound') }} />
      <main id="main" style={{ fontFamily: 'Inter, system-ui, sans-serif', color: '#1E293B', maxWidth: 880, margin: '0 auto', padding: '56px 20px 80px' }}>
        <h1 style={{ margin: '0 0 12px', fontSize: 36, fontWeight: 800, color: '#0F172A' }}>Page not found</h1>
        <p style={{ fontSize: 17, lineHeight: 1.6, color: '#475569' }}>
          The page you asked for does not exist or has moved. Try the <Link href="/search">search page</Link>, browse{' '}
          <Link href="/learn">all guides</Link>, use the <Link href="/tools">calculators and tools</Link>, or go back to
          the <Link href="/">home page</Link>.
        </p>
      </main>
      <div dangerouslySetInnerHTML={{ __html: part('_footer') }} />
    </>
  );
}
