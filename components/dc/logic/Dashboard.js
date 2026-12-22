// @generated from source/canvas/Dashboard.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

// General intervals named on this site: CDC (yearly well test), EPA (septic inspection about every 3 years). The rest start from "check your manual".
const TYPES = {
  'Well water test': ['Test for coliform, nitrate, TDS and pH', '12', 'CDC recommends testing a private well at least once a year.'],
  'Well pump': ['Yearly well checkup', '12', 'NGWA recommends a yearly well checkup by a qualified contractor.'],
  'Pressure tank': ['Check the pre-charge (tank drained, power off)', '12', 'Follow the tank manual for the pre-charge check.'],
  'Sediment or carbon filter': ['Replace the cartridge', '6', 'Use the months or gallons printed on your cartridge, whichever comes first.'],
  'Water softener': ['Check the salt level and look for a salt bridge', '1', 'Your valve manual gives the exact service schedule.'],
  'Reverse osmosis system': ['Change the pre- and post-filters', '6', 'Use the schedule in your RO manual; the membrane has its own, longer one.'],
  'UV system': ['Replace the lamp and clean the sleeve', '12', 'Most maker manuals call for a new lamp every year, even if it still lights.'],
  'Water heater': ['Flush the tank and check the anode', '12', 'Your heater manual gives the interval. Anode work is often a job for a plumber.'],
  'Septic tank': ['Professional inspection', '36', 'EPA: inspect about every 3 years, or yearly for systems with pumps or mechanical parts.'],
  'Sump pump': ['Test the pump and float', '3', 'Use the test interval in your pump manual.'],
  'Other': ['', '12', 'Use the interval in the maker’s manual.']
};
const KEY = 'wfm-records-v1';
const iso = (d) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const isDate = (t) => /^\d{4}-\d{2}-\d{2}$/.test(t || '') && !isNaN(new Date(t + 'T12:00:00'));
// Adds months and keeps the end of the month (31 Aug + 6 months = 28 Feb).
const plus = (t, m) => { const d = new Date(t + 'T12:00:00'), day = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + Number(m)); d.setDate(Math.min(day, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); return iso(d); };
const nice = (t) => new Date(t + 'T12:00:00').toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
const esc = (t) => String(t).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, ' ');
const uid = (t) => Math.abs(t.split('').reduce((a, c) => (a * 31 + c.charCodeAt(0)) | 0, 7));
const cal = (events) => {
  const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//WaterFiltrationMaintenance.com//Maintenance Reminder//EN', 'CALSCALE:GREGORIAN'];
  events.forEach(e => { const d = e.date.replace(/-/g, ''); L.push('BEGIN:VEVENT', 'UID:' + d + '-' + uid(e.title + e.id) + '@waterfiltrationmaintenance.com', 'DTSTAMP:' + stamp, 'DTSTART;VALUE=DATE:' + d, 'RRULE:FREQ=MONTHLY;INTERVAL=' + e.months, 'SUMMARY:' + esc(e.title), 'DESCRIPTION:' + esc('Check the manufacturer manual for the exact interval.'), 'BEGIN:VALARM', 'TRIGGER:-P3D', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(e.title + ' in 3 days'), 'END:VALARM', 'END:VEVENT'); });
  L.push('END:VCALENDAR');
  return 'data:text/calendar;charset=utf-8,' + encodeURIComponent(L.join('\r\n'));
};
const blank = () => ({ type: 'Sediment or carbon filter', model: '', done: iso(new Date()), task: 'Replace the cartridge', every: '6' });
class Component extends DCLogic {
  constructor(p) {
    super(p);
    let items = [], warn = '';
    try { const t = window.localStorage.getItem(KEY); const a = t ? JSON.parse(t) : []; if (Array.isArray(a)) items = a.filter(x => x && x.type && isDate(x.done) && Number(x.every) > 0); }
    catch (e) { if (typeof window !== 'undefined') warn = 'This browser is blocking storage, so records will disappear when you close the page. Export a CSV copy to keep them.'; }
    this.state = { items, warn, open: false, err: '', f: blank(), name: '', date: plus(iso(new Date()), 6), months: '6' };
  }
  keep(items, more) {
    let warn = this.state.warn;
    try { window.localStorage.setItem(KEY, JSON.stringify(items)); warn = ''; }
    catch (e) { warn = 'This browser could not save your records. Export a CSV copy to keep them.'; }
    this.setState(Object.assign({ items, warn }, more || {}));
  }
  renderVals() {
    const s = this.state, today = iso(new Date());
    const on = {}; ['name', 'date', 'months'].forEach(k => on[k] = (e) => this.setState({ [k]: e.target.value }));
    const setF = (o) => this.setState({ f: Object.assign({}, this.state.f, o), err: '' });
    const onF = {}; ['model', 'done', 'task', 'every'].forEach(k => onF[k] = (e) => setF({ [k]: e.target.value }));
    onF.type = (e) => { const t = e.target.value, d = TYPES[t] || TYPES.Other; setF({ type: t, task: d[0], every: d[1] }); };
    const list = s.items.map(x => Object.assign({}, x, { due: plus(x.done, x.every) })).sort((a, b) => a.due < b.due ? -1 : 1);
    const days = (t) => Math.round((new Date(t + 'T12:00:00') - new Date(today + 'T12:00:00')) / 864e5);
    const say = (n) => n < 0 ? 'overdue by ' + (-n) + (n === -1 ? ' day' : ' days') : n === 0 ? 'due today' : 'in ' + n + (n === 1 ? ' day' : ' days');
    const rows = list.map(x => { const n = days(x.due); return { type: x.type, model: x.model || '—', doneText: nice(x.done), task: x.task || 'Check the manual', dueText: nice(x.due) + ' · ' + say(n),
      bg: n < 0 ? '#FEF2F2' : n <= 30 ? '#FFFBEB' : '#ECFDF5', fg: n < 0 ? '#991B1B' : n <= 30 ? '#92400E' : '#065F46',
      markDone: () => this.keep(this.state.items.map(y => y.id === x.id ? Object.assign({}, y, { done: iso(new Date()) }) : y)),
      remove: () => this.keep(this.state.items.filter(y => y.id !== x.id)) }; });
    const q = (t) => { let v = String(t == null ? '' : t); if (/^[=+\-@]/.test(v)) v = "'" + v; return '"' + v.replace(/"/g, '""') + '"'; };
    const csv = 'data:text/csv;charset=utf-8,' + encodeURIComponent('\ufeff' + [['Item', 'Model or part', 'Last done', 'Next job', 'Repeat (months)', 'Next due']].concat(list.map(x => [x.type, x.model, x.done, x.task, x.every, x.due])).map(r => r.map(q).join(',')).join('\r\n'));
    const valid = !!(s.name && s.name.trim() && isDate(s.date));
    const full = list.length > 0;
    return { s, on, f: s.f, onF, rows, full, empty: !full && !s.open, hasDated: full, warn: s.warn, formOpen: s.open, formErr: s.err, types: Object.keys(TYPES), hint: (TYPES[s.f.type] || TYPES.Other)[2],
      openForm: () => this.setState({ open: true, err: '', f: blank() }), closeForm: () => this.setState({ open: false, err: '' }),
      save: () => { const f = this.state.f; if (!isDate(f.done)) return this.setState({ err: 'Enter the date it was installed or last done.' }); if (!f.task.trim()) return this.setState({ err: 'Write what needs doing next.' });
        this.keep(this.state.items.concat([{ id: Date.now() + '-' + this.state.items.length, type: f.type, model: f.model.trim().slice(0, 120), done: f.done, task: f.task.trim().slice(0, 160), every: f.every }]), { open: false, err: '' }); },
      count: String(list.length), overdue: String(list.filter(x => days(x.due) < 0).length), soon: String(list.filter(x => days(x.due) >= 0 && days(x.due) <= 30).length),
      nextDue: full ? list[0].type + ' · ' + say(days(list[0].due)) : '', csv,
      icsAll: full ? cal(list.map(x => ({ id: x.id, date: x.due < today ? today : x.due, months: x.every, title: x.type + ': ' + (x.task || 'check the manual') }))) : '#',
      valid, invalid: !valid, ics: valid ? cal([{ id: '', date: s.date, months: s.months, title: 'Replace: ' + s.name }]) : '#', fileName: 'filter-replacement-reminder.ics' };
  }
}

export default Component;
