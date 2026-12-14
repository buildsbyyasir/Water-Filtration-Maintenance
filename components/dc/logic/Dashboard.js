// @generated from source/canvas/Dashboard.dc.html — the template's logic class, unchanged.
import { DCLogic } from '@/lib/dc-runtime';

class Component extends DCLogic {
  constructor(p) { super(p); this.state = { empty: false, name: 'Sediment cartridge — kitchen whole-house filter', date: '2026-12-26', months: '6' }; }
  renderVals() {
    const s = this.state;
    const on = {}; ['name','date','months'].forEach(k => on[k] = (e) => this.setState({ [k]: e.target.value }));
    const valid = !!(s.name && s.name.trim() && /^\d{4}-\d{2}-\d{2}$/.test(s.date));
    let ics = '#';
    if (valid) {
      const d = s.date.replace(/-/g, '');
      const esc = (t) => t.replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,');
      const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
      const lines = ['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//WaterFiltrationMaintenance.com//Filter Reminder//EN','CALSCALE:GREGORIAN','BEGIN:VEVENT',
        'UID:' + d + '-' + Math.abs(s.name.split('').reduce((a, c) => (a * 31 + c.charCodeAt(0)) | 0, 7)) + '@waterfiltrationmaintenance.com',
        'DTSTAMP:' + stamp, 'DTSTART;VALUE=DATE:' + d, 'RRULE:FREQ=MONTHLY;INTERVAL=' + s.months,
        'SUMMARY:' + esc('Replace: ' + s.name),
        'DESCRIPTION:' + esc('Check the manufacturer manual for the exact interval. Log the change in My Water Records.'),
        'BEGIN:VALARM','TRIGGER:-P3D','ACTION:DISPLAY','DESCRIPTION:' + esc('Filter replacement in 3 days'),'END:VALARM','END:VEVENT','END:VCALENDAR'];
      ics = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(lines.join('\r\n'));
    }
    return { s, on, valid, invalid: !valid, ics, fileName: 'filter-replacement-reminder.ics',
      empty: s.empty, full: !s.empty, emptyLabel: s.empty ? 'Show sample records' : 'Preview empty state',
      toggleEmpty: () => this.setState({ empty: !this.state.empty }) };
  }
}

export default Component;
