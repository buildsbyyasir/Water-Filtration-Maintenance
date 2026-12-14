import { NextResponse } from 'next/server';
import { lookupZip } from '@/lib/lookup';

export const runtime = 'nodejs';
export const maxDuration = 30;

const NEEDS = new Set(['water', 'well', 'septic', 'treatment', 'lab']);

export async function GET(req: Request, { params }: { params: Promise<{ zip: string }> }) {
  const { zip } = await params;
  if (!/^\d{5}$/.test(zip)) return NextResponse.json({ error: 'Enter a 5-digit US ZIP code.' }, { status: 400 });
  const needParam = new URL(req.url).searchParams.get('need') || 'water';
  const need = NEEDS.has(needParam) ? needParam : 'water';
  const data = await lookupZip(zip, need);
  return NextResponse.json(data, {
    headers: { 'Cache-Control': 'public, s-maxage=86400, stale-while-revalidate=604800' },
  });
}
