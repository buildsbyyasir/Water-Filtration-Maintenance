import { NextResponse } from 'next/server';
import nodemailer from 'nodemailer';

export const runtime = 'nodejs';

// Contact and correction forms post here. Mail goes out through the site's own mailbox over SMTP.
// Configure in Vercel → Settings → Environment Variables (never in code):
//   SMTP_HOST (e.g. smtp.hostinger.com), SMTP_PORT (465), SMTP_USER (contact@waterfiltrationmaintenance.com),
//   SMTP_PASS (mailbox password), CONTACT_TO (inbox that should receive requests; defaults to SMTP_USER).

const MAX = 5000;
const recent = new Map<string, number[]>();

function clean(v: unknown, n = 300): string {
  return typeof v === 'string' ? v.replace(/\r/g, '').slice(0, n).trim() : '';
}

export async function POST(req: Request) {
  let body: Record<string, unknown>;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ ok: false, error: 'bad_request' }, { status: 400 });
  }
  // Honeypot: real visitors never fill the hidden "website" field.
  if (clean(body.website)) return NextResponse.json({ ok: true });

  const ip = (req.headers.get('x-forwarded-for') || '').split(',')[0].trim() || 'unknown';
  const now = Date.now();
  const hits = (recent.get(ip) || []).filter(t => now - t < 10 * 60 * 1000);
  if (hits.length >= 5) return NextResponse.json({ ok: false, error: 'rate_limited' }, { status: 429 });
  recent.set(ip, [...hits, now]);

  const email = clean(body.email, 200);
  const message = clean(body.message, MAX);
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || message.length < 2) {
    return NextResponse.json({ ok: false, error: 'invalid' }, { status: 422 });
  }
  const name = clean(body.name, 120);
  const topic = clean(body.topic, 120) || clean(body._form, 120) || 'Website message';
  const page = clean(body.page, 500) || clean(body._url, 500);

  const { SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, CONTACT_TO } = process.env;
  if (!SMTP_HOST || !SMTP_USER || !SMTP_PASS) {
    console.error('contact: SMTP is not configured');
    return NextResponse.json({ ok: false, error: 'unavailable' }, { status: 503 });
  }
  const port = Number(SMTP_PORT || 465);
  const transport = nodemailer.createTransport({ host: SMTP_HOST, port, secure: port === 465, auth: { user: SMTP_USER, pass: SMTP_PASS } });
  const extra = Object.entries(body)
    .filter(([k]) => !['name', 'email', 'message', 'topic', 'page', 'website', '_form', '_url'].includes(k))
    .map(([k, v]) => `${k}: ${clean(v, 500)}`).join('\n');
  try {
    await transport.sendMail({
      from: `"WaterFiltrationMaintenance.com" <${SMTP_USER}>`,
      to: CONTACT_TO || SMTP_USER,
      replyTo: name ? `"${name.replace(/"/g, '')}" <${email}>` : email,
      subject: `[Website] ${topic}${name ? ' — ' + name : ''}`,
      text: `Name: ${name || '—'}\nEmail: ${email}\nTopic: ${topic}\nPage: ${page || '—'}\n${extra ? extra + '\n' : ''}\n${message}\n`,
    });
  } catch (e) {
    console.error('contact: send failed', e);
    return NextResponse.json({ ok: false, error: 'send_failed' }, { status: 502 });
  }
  return NextResponse.json({ ok: true });
}
