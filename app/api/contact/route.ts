import { NextResponse } from 'next/server';
import nodemailer from 'nodemailer';

export const runtime = 'nodejs';

// Contact and correction forms post here. Mail goes out through the site's own mailbox.
// Configure in Vercel → Settings → Environment Variables (never in code), one of:
//   MAIL_API_TOKEN + MAIL_API_MAILBOX (Hostinger Mail API token limited to one mailbox, and that mailbox's resource ID), or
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

  const extra = Object.entries(body)
    .filter(([k]) => !['name', 'email', 'message', 'topic', 'page', 'website', '_form', '_url'].includes(k))
    .map(([k, v]) => `${k}: ${clean(v, 500)}`).join('\n');
  const subject = `[Website] ${topic}${name ? ' — ' + name : ''}`.replace(/\s+/g, ' ');
  const text = `Name: ${name || '—'}\nEmail: ${email}\nTopic: ${topic}\nPage: ${page || '—'}\n${extra ? extra + '\n' : ''}\n${message}\n`;

  const { MAIL_API_TOKEN, MAIL_API_MAILBOX, SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, CONTACT_TO } = process.env;
  if (MAIL_API_TOKEN && MAIL_API_MAILBOX) {
    try {
      const r = await fetch(`https://api.mail.hostinger.com/api/v1/mailboxes/${encodeURIComponent(MAIL_API_MAILBOX)}/send`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${MAIL_API_TOKEN}`, 'Content-Type': 'application/json', Accept: 'application/json' },
        // The API has no Reply-To field, so the visitor's address is the first thing in the message.
        body: JSON.stringify({ to: [CONTACT_TO || 'contact@waterfiltrationmaintenance.com'], displayName: 'WaterFiltrationMaintenance.com', subject, text: `Reply to: ${email}\n\n${text}` }),
        signal: AbortSignal.timeout(15000),
      });
      if (r.ok) return NextResponse.json({ ok: true });
      console.error('contact: mail API answered', r.status);
    } catch (e) {
      console.error('contact: mail API failed', e instanceof Error ? e.name : 'error');
    }
    return NextResponse.json({ ok: false, error: 'send_failed' }, { status: 502 });
  }
  if (!SMTP_HOST || !SMTP_USER || !SMTP_PASS) {
    console.error('contact: mail is not configured');
    return NextResponse.json({ ok: false, error: 'unavailable' }, { status: 503 });
  }
  const port = Number(SMTP_PORT || 465);
  const transport = nodemailer.createTransport({ host: SMTP_HOST, port, secure: port === 465, auth: { user: SMTP_USER, pass: SMTP_PASS } });
  try {
    await transport.sendMail({
      from: `"WaterFiltrationMaintenance.com" <${SMTP_USER}>`,
      to: CONTACT_TO || SMTP_USER,
      replyTo: name ? `"${name.replace(/"/g, '')}" <${email}>` : email,
      subject,
      text,
    });
  } catch (e) {
    console.error('contact: send failed', e);
    return NextResponse.json({ ok: false, error: 'send_failed' }, { status: 502 });
  }
  return NextResponse.json({ ok: true });
}
