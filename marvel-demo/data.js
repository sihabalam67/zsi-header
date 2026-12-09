/* Sample data for the Marvel Contracting demo. All names, jobs and numbers are fictional. */
(function () {
  const DAY = 86400000;
  const today = new Date(); today.setHours(0, 0, 0, 0);
  const d = (offset) => new Date(today.getTime() + offset * DAY).toISOString().slice(0, 10);

  // deterministic pseudo-random
  let seed = 42;
  const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
  const pick = (a) => a[Math.floor(rnd() * a.length)];

  const crews = [
    { id: 'C1', name: 'Crew A · Framing', color: '#2563eb' },
    { id: 'C2', name: 'Crew B · Roofing', color: '#d97706' },
    { id: 'C3', name: 'Crew C · Interior', color: '#7c3aed' },
    { id: 'C4', name: 'Crew D · Electrical', color: '#0d9488' },
    { id: 'C5', name: 'Crew E · Plumbing', color: '#db2777' },
    { id: 'C6', name: 'Crew F · Masonry', color: '#16a34a' },
  ];

  const first = ['Wei', 'Jun', 'Ming', 'Hao', 'Lei', 'Chen', 'Jose', 'Luis', 'Carlos', 'Miguel', 'Juan', 'Pedro', 'Andre', 'Kevin', 'Brian', 'Tony', 'Sam', 'Rafael', 'Diego', 'Ivan', 'Marco', 'Victor', 'Omar', 'Ali', 'Raj', 'Dev', 'Yong', 'Feng', 'Bo', 'Tao', 'Hector', 'Mario', 'Eddie', 'Frank', 'Nick', 'Paul', 'Steve', 'Jimmy', 'Danny', 'Ray'];
  const last = ['Li', 'Wang', 'Zhang', 'Liu', 'Chen', 'Huang', 'Zhao', 'Wu', 'Garcia', 'Rodriguez', 'Martinez', 'Lopez', 'Gonzalez', 'Perez', 'Sanchez', 'Ramirez', 'Torres', 'Rivera', 'Kim', 'Park', 'Singh', 'Patel', 'Khan', 'Murphy', 'Russo', 'Novak', 'Lin', 'Ho', 'Tan', 'Ng'];
  const trades = ['Carpenter', 'Laborer', 'Roofer', 'Electrician', 'Plumber', 'Mason', 'Painter', 'Tile setter', 'Helper', 'Drywall'];
  const crewTrades = { C1: ['Carpenter', 'Laborer', 'Helper'], C2: ['Roofer', 'Laborer', 'Helper'], C3: ['Drywall', 'Painter', 'Tile setter', 'Carpenter'], C4: ['Electrician', 'Helper'], C5: ['Plumber', 'Helper'], C6: ['Mason', 'Laborer', 'Helper'] };

  const workers = [];
  const used = new Set();
  let wid = 1;
  crews.forEach((c) => {
    const n = c.id === 'C4' || c.id === 'C5' ? 8 : 9;
    for (let i = 0; i < n; i++) {
      let name;
      do { name = pick(first) + ' ' + pick(last); } while (used.has(name));
      used.add(name);
      const isChinese = ['Li', 'Wang', 'Zhang', 'Liu', 'Chen', 'Huang', 'Zhao', 'Wu', 'Lin', 'Ho', 'Tan', 'Ng'].includes(name.split(' ')[1]);
      workers.push({
        id: 'W' + String(wid++).padStart(3, '0'),
        name,
        crew: c.id,
        role: i === 0 ? 'Foreman' : pick(crewTrades[c.id] || trades),
        phone: '(347) ' + (200 + Math.floor(rnd() * 700)) + '-' + (1000 + Math.floor(rnd() * 8999)),
        app: isChinese ? 'WeChat' : 'WhatsApp',
        lang: isChinese ? '中文' : (rnd() > 0.6 ? 'Español' : 'English'),
        status: pick(['On site', 'On site', 'On site', 'Traveling', 'Off today']),
        rate: 28 + Math.floor(rnd() * 22),
        hours: 24 + Math.floor(rnd() * 20),
      });
    }
  });

  const office = [
    { id: 'U01', name: 'Tiffany Yeung', title: 'Office Manager', role: 'Owner / Admin' },
    { id: 'U02', name: 'Moosa Ahmed', title: 'Operations Director', role: 'Admin' },
    { id: 'U03', name: 'Grace Lin', title: 'Project Manager', role: 'Manager' },
    { id: 'U04', name: 'Daniel Ortiz', title: 'Project Manager', role: 'Manager' },
    { id: 'U05', name: 'Amy Chow', title: 'Bookkeeper', role: 'Accounting' },
    { id: 'U06', name: 'Kelly Wu', title: 'Accounts Receivable', role: 'Accounting' },
    { id: 'U07', name: 'Jason Park', title: 'Estimator', role: 'Office' },
    { id: 'U08', name: 'Maria Santos', title: 'Estimator', role: 'Office' },
    { id: 'U09', name: 'Eric Huang', title: 'Scheduler / Dispatcher', role: 'Office' },
    { id: 'U10', name: 'Nina Patel', title: 'Permits & Compliance', role: 'Office' },
    { id: 'U11', name: 'Sophie Zhang', title: 'Purchasing', role: 'Office' },
    { id: 'U12', name: 'Mike Russo', title: 'Safety Officer', role: 'Office' },
    { id: 'U13', name: 'Linda Ho', title: 'HR & Payroll', role: 'Accounting' },
    { id: 'U14', name: 'Chris Novak', title: 'Customer Service', role: 'Office' },
  ];

  const customers = [
    { id: 'K01', name: 'Bayside Gardens Co-op', contact: 'Robert Klein', phone: '(718) 555-0141', email: 'board@baysidegardens.example', type: 'Property mgmt' },
    { id: 'K02', name: 'Helen & Mark Doyle', contact: 'Helen Doyle', phone: '(718) 555-0172', email: 'hdoyle@example.com', type: 'Residential' },
    { id: 'K03', name: 'Flushing Plaza LLC', contact: 'Kenny Tsai', phone: '(718) 555-0118', email: 'ktsai@flushingplaza.example', type: 'Commercial' },
    { id: 'K04', name: 'Golden Dragon Restaurant', contact: 'Mrs. Lau', phone: '(718) 555-0193', email: 'lau@goldendragon.example', type: 'Commercial' },
    { id: 'K05', name: 'Priya Raman', contact: 'Priya Raman', phone: '(516) 555-0127', email: 'praman@example.com', type: 'Residential' },
    { id: 'K06', name: 'NorthShore Medical Group', contact: 'Dr. Allen Byrne', phone: '(516) 555-0164', email: 'facilities@nsmg.example', type: 'Commercial' },
    { id: 'K07', name: 'Astoria Heights Condos', contact: 'Sandra Vega', phone: '(718) 555-0109', email: 'svega@astoriaheights.example', type: 'Property mgmt' },
    { id: 'K08', name: 'Tom Brennan', contact: 'Tom Brennan', phone: '(718) 555-0185', email: 'tbrennan@example.com', type: 'Residential' },
    { id: 'K09', name: 'Queens Learning Center', contact: 'Ms. Okafor', phone: '(718) 555-0133', email: 'ops@qlc.example', type: 'Non-profit' },
    { id: 'K10', name: 'Jin & Mei Zhou', contact: 'Jin Zhou', phone: '(347) 555-0150', email: 'jzhou@example.com', type: 'Residential' },
    { id: 'K11', name: 'Main Street Retail Group', contact: 'Paul DeMarco', phone: '(718) 555-0177', email: 'pdemarco@msrg.example', type: 'Commercial' },
    { id: 'K12', name: 'Little Neck Dental', contact: 'Dr. Sun', phone: '(718) 555-0122', email: 'office@lndental.example', type: 'Commercial' },
  ];

  const J = (id, title, cust, addr, type, status, crew, s, e, value, progress, pm) => ({
    id, title, customer: cust, address: addr, type, status, crew, start: d(s), end: d(e), value, progress, pm,
    cost: Math.round(value * (0.55 + rnd() * 0.15)),
    tasks: [], notes: [], photos: [], priority: rnd() > 0.8 ? 'High' : 'Normal',
  });

  const jobs = [
    J('J-1041', 'Full kitchen renovation', 'K02', '58-12 Springfield Blvd, Bayside, NY', 'Renovation', 'In Progress', 'C3', -12, 9, 68500, 55, 'Grace Lin'),
    J('J-1042', 'Roof replacement – Bldg 3', 'K01', '211-05 73rd Ave, Bayside, NY', 'Roofing', 'In Progress', 'C2', -4, 3, 124000, 70, 'Daniel Ortiz'),
    J('J-1043', 'Storefront build-out', 'K03', '136-20 Roosevelt Ave, Flushing, NY', 'Commercial', 'In Progress', 'C1', -20, 14, 215000, 40, 'Grace Lin'),
    J('J-1044', 'Kitchen exhaust & electrical upgrade', 'K04', '40-28 Main St, Flushing, NY', 'Electrical', 'Scheduled', 'C4', 2, 6, 38900, 0, 'Daniel Ortiz'),
    J('J-1045', 'Basement waterproofing', 'K05', '12 Cedar Ln, Great Neck, NY', 'Waterproofing', 'Estimate Sent', 'C6', 10, 15, 22400, 0, 'Grace Lin'),
    J('J-1046', 'Exam rooms remodel (4 rooms)', 'K06', '1 Northern Blvd, Manhasset, NY', 'Commercial', 'Scheduled', 'C3', 5, 26, 97000, 0, 'Daniel Ortiz'),
    J('J-1047', 'Facade & brick repointing', 'K07', '23-15 31st St, Astoria, NY', 'Masonry', 'In Progress', 'C6', -7, 12, 83000, 35, 'Grace Lin'),
    J('J-1048', 'Bathroom remodel', 'K08', '45-11 Bell Blvd, Bayside, NY', 'Renovation', 'Inspection', 'C3', -18, -1, 31200, 95, 'Grace Lin'),
    J('J-1049', 'Classroom electrical & lighting', 'K09', '89-14 Parsons Blvd, Jamaica, NY', 'Electrical', 'Completed', 'C4', -30, -9, 44800, 100, 'Daniel Ortiz'),
    J('J-1050', 'Two-story rear extension', 'K10', '67-40 Fresh Meadow Ln, Fresh Meadows, NY', 'New construction', 'In Progress', 'C1', -35, 40, 312000, 30, 'Daniel Ortiz'),
    J('J-1051', 'Retail plumbing rough-in', 'K11', '37-02 Main St, Flushing, NY', 'Plumbing', 'In Progress', 'C5', -3, 4, 27600, 60, 'Grace Lin'),
    J('J-1052', 'Dental office build-out', 'K12', '254-10 Northern Blvd, Little Neck, NY', 'Commercial', 'Lead', null, 20, 50, 145000, 0, 'Daniel Ortiz'),
    J('J-1053', 'Boiler room re-pipe', 'K01', '211-15 73rd Ave, Bayside, NY', 'Plumbing', 'Scheduled', 'C5', 3, 8, 41500, 0, 'Daniel Ortiz'),
    J('J-1054', 'Lobby renovation', 'K07', '23-25 31st St, Astoria, NY', 'Renovation', 'Estimate Sent', null, 14, 34, 76000, 0, 'Grace Lin'),
    J('J-1055', 'Deck & patio', 'K05', '12 Cedar Ln, Great Neck, NY', 'Exterior', 'Lead', null, 30, 40, 18900, 0, 'Grace Lin'),
    J('J-1056', 'Panel upgrade 200A', 'K08', '45-11 Bell Blvd, Bayside, NY', 'Electrical', 'Invoiced', 'C4', -25, -20, 6800, 100, 'Daniel Ortiz'),
    J('J-1057', 'Restaurant dining room refresh', 'K04', '40-28 Main St, Flushing, NY', 'Renovation', 'Completed', 'C3', -45, -15, 52000, 100, 'Grace Lin'),
    J('J-1058', 'Sidewalk & stoop repair (DOT violation)', 'K11', '37-10 Main St, Flushing, NY', 'Masonry', 'Scheduled', 'C6', 1, 4, 14200, 0, 'Daniel Ortiz'),
  ];

  const taskSets = {
    Renovation: ['Site protection & demo', 'Rough plumbing', 'Rough electrical', 'Inspection: rough-in', 'Drywall & tape', 'Cabinets / fixtures install', 'Tile & finishes', 'Final walkthrough with client'],
    Roofing: ['Delivery of materials', 'Tear-off old roof', 'Deck repair', 'Underlayment & flashing', 'Install roofing', 'Gutters', 'Clean-up & magnet sweep', 'Final photos'],
    Commercial: ['Permit approved (DOB)', 'Demo', 'Framing', 'MEP rough-in', 'Inspection', 'Drywall', 'Ceiling & lighting', 'Paint & flooring', 'Punch list', 'Certificate of completion'],
    Electrical: ['Load calculation', 'Permit filed', 'Run new circuits', 'Panel work', 'Fixtures', 'Inspection', 'Label panel & handover'],
    Plumbing: ['Shut-off & drain', 'Remove old pipe', 'Install new lines', 'Pressure test', 'Inspection', 'Restore & clean-up'],
    Masonry: ['Scaffolding / sidewalk shed', 'Remove damaged mortar', 'Repoint / repair', 'Sealant', 'Remove scaffolding', 'Final photos'],
    Waterproofing: ['Excavate', 'Membrane', 'Drain tile', 'Sump pump', 'Backfill'],
    'New construction': ['Permits', 'Foundation', 'Framing', 'Roof', 'Windows & doors', 'MEP rough-in', 'Insulation', 'Drywall', 'Finishes', 'C of O'],
    Exterior: ['Design approval', 'Footings', 'Framing', 'Decking', 'Railings'],
  };
  const palette = ['#64748b', '#78716c', '#0f766e', '#1d4ed8', '#9a3412', '#4d7c0f', '#7e22ce', '#be123c'];
  jobs.forEach((j, i) => {
    const set = taskSets[j.type] || taskSets.Renovation;
    const doneCount = Math.round(set.length * j.progress / 100);
    j.tasks = set.map((t, k) => ({ id: j.id + '-t' + k, text: t, done: k < doneCount }));
    const nPhotos = j.progress > 0 ? 3 + (i % 5) : 0;
    const labels = ['Before', 'Demo', 'Rough-in', 'Progress', 'Inspection', 'Detail', 'After'];
    for (let p = 0; p < nPhotos; p++) {
      j.photos.push({ id: j.id + '-p' + p, label: labels[p % labels.length], by: pick(workers.filter((w) => w.crew === j.crew).map((w) => w.name).concat(['Office'])), date: d(-Math.floor(rnd() * 10)), color: palette[(i + p) % palette.length] });
    }
    if (j.status !== 'Lead') {
      j.notes.push({ by: j.pm, at: d(-3), text: 'Client confirmed material selections. Delivery booked.' });
    }
  });

  const invoices = [
    { id: 'INV-2207', job: 'J-1049', customer: 'K09', amount: 44800, issued: d(-8), due: d(22), status: 'Sent', qb: true },
    { id: 'INV-2206', job: 'J-1056', customer: 'K08', amount: 6800, issued: d(-19), due: d(-4), status: 'Overdue', qb: true },
    { id: 'INV-2205', job: 'J-1057', customer: 'K04', amount: 52000, issued: d(-14), due: d(16), status: 'Paid', qb: true },
    { id: 'INV-2204', job: 'J-1043', customer: 'K03', amount: 64500, issued: d(-10), due: d(20), status: 'Partially paid', paid: 30000, qb: true },
    { id: 'INV-2203', job: 'J-1050', customer: 'K10', amount: 93600, issued: d(-21), due: d(-6), status: 'Overdue', qb: true },
    { id: 'INV-2202', job: 'J-1042', customer: 'K01', amount: 37200, issued: d(-5), due: d(25), status: 'Sent', qb: true },
    { id: 'INV-2201', job: 'J-1041', customer: 'K02', amount: 20550, issued: d(-11), due: d(19), status: 'Paid', qb: true },
  ];
  const estimates = [
    { id: 'EST-0318', job: 'J-1045', customer: 'K05', amount: 22400, sent: d(-2), status: 'Sent', views: 3 },
    { id: 'EST-0317', job: 'J-1054', customer: 'K07', amount: 76000, sent: d(-6), status: 'Sent', views: 1 },
    { id: 'EST-0316', job: 'J-1052', customer: 'K12', amount: 145000, sent: null, status: 'Draft', views: 0 },
    { id: 'EST-0315', job: 'J-1046', customer: 'K06', amount: 97000, sent: d(-20), status: 'Approved', views: 5 },
    { id: 'EST-0314', job: 'J-1044', customer: 'K04', amount: 38900, sent: d(-15), status: 'Approved', views: 4 },
  ];

  const W = (name) => workers.find((w) => w.name === name) || workers[0];
  const fw = (crew, n = 0) => workers.filter((w) => w.crew === crew)[n];

  const conversations = [
    {
      id: 'M1', channel: 'WeChat', name: fw('C3', 0).name + ' (Foreman)', who: fw('C3', 0).id, job: 'J-1041', unread: 2,
      msgs: [
        { me: false, text: '厨房橱柜今天到了，但有两个柜门尺寸不对。', tr: 'The kitchen cabinets arrived today, but two cabinet doors are the wrong size.', at: '9:12 AM' },
        { me: false, photo: '#78716c', label: 'Cabinet door – wrong size', at: '9:13 AM' },
        { me: false, text: '要不要我联系供应商换货？', tr: 'Should I contact the supplier for a replacement?', at: '9:14 AM' },
      ],
    },
    {
      id: 'M2', channel: 'WhatsApp', name: fw('C2', 0).name + ' (Foreman)', who: fw('C2', 0).id, job: 'J-1042', unread: 1,
      msgs: [
        { me: true, text: 'How is the tear-off going on Bldg 3?', at: '7:40 AM' },
        { me: false, text: 'Tear-off done ✅ Deck has 3 rotten sheets, need 4 more sheets of plywood delivered today.', at: '10:05 AM' },
      ],
    },
    {
      id: 'M3', channel: 'WhatsApp', name: 'Helen Doyle (Client)', who: 'K02', job: 'J-1041', unread: 1,
      msgs: [
        { me: false, text: 'Hi! Any update on when the countertops get installed? We have family coming on the 20th 🙂', at: '8:31 AM' },
      ],
    },
    {
      id: 'M4', channel: 'Lark', name: '# office-ops', who: 'group', job: null, unread: 0,
      msgs: [
        { me: false, from: 'Amy Chow', text: 'QuickBooks sync done for November, 2 invoices still overdue.', at: 'Yesterday' },
        { me: false, from: 'Eric Huang', text: 'Crew D moved to Golden Dragon job starting Friday.', at: 'Yesterday' },
        { me: false, from: 'Nina Patel', text: 'DOB permit for Flushing Plaza approved 🎉 uploaded to Dropbox.', at: '8:02 AM' },
      ],
    },
    {
      id: 'M5', channel: 'WeChat', name: 'Mrs. Lau (Golden Dragon)', who: 'K04', job: 'J-1044', unread: 0,
      msgs: [
        { me: false, text: '星期五可以开始施工吗？我们下午三点后关门。', tr: 'Can work start on Friday? We close after 3pm.', at: 'Mon' },
        { me: true, text: 'Yes, Crew D will arrive at 3:30 PM Friday.', tr: '可以，D组将在星期五下午3:30到达。', at: 'Mon' },
      ],
    },
    {
      id: 'M6', channel: 'WhatsApp', name: fw('C6', 0).name + ' (Foreman)', who: fw('C6', 0).id, job: 'J-1047', unread: 0,
      msgs: [
        { me: false, text: 'Scaffolding inspection passed this morning. Starting repointing on the north wall.', at: 'Tue' },
        { me: true, text: 'Great, please upload progress photos at end of day.', at: 'Tue' },
      ],
    },
    {
      id: 'M7', channel: 'Lark', name: 'Grace Lin', who: 'U03', job: 'J-1043', unread: 0,
      msgs: [
        { me: false, text: 'Can you approve the change order for Flushing Plaza (+$8,400 extra electrical)?', at: 'Tue' },
      ],
    },
  ];

  const timesheets = [];
  workers.slice(0, 30).forEach((w, i) => {
    if (w.status === 'Off today') return;
    const inH = 6 + (i % 3), inM = (i * 7) % 60;
    const job = jobs.find((j) => j.crew === w.crew && (j.status === 'In Progress' || j.status === 'Scheduled')) || jobs[0];
    timesheets.push({ id: 'T' + i, worker: w.id, job: job.id, date: d(0), clockIn: `${inH}:${String(inM).padStart(2, '0')} AM`, clockOut: null, hours: null, gps: 'Verified at job site', status: 'Clocked in' });
    for (let k = 1; k <= 4; k++) {
      timesheets.push({ id: 'T' + i + '-' + k, worker: w.id, job: job.id, date: d(-k), clockIn: `${inH}:${String(inM).padStart(2, '0')} AM`, clockOut: `${inH + 8}:${String(inM).padStart(2, '0')} PM`.replace(/^(1[3-9]|2\d)/, (m) => String(m - 12)), hours: 8 + (k % 2) * 0.5, gps: 'Verified at job site', status: k > 2 ? 'Approved' : 'Pending' });
    }
  });

  const files = [
    { id: 'F1', job: 'J-1043', name: 'DOB Permit – Approved.pdf', size: '1.2 MB', by: 'Nina Patel', date: d(0), kind: 'pdf' },
    { id: 'F2', job: 'J-1043', name: 'Architectural drawings rev C.pdf', size: '14.8 MB', by: 'Grace Lin', date: d(-9), kind: 'pdf' },
    { id: 'F3', job: 'J-1041', name: 'Cabinet order confirmation.pdf', size: '320 KB', by: 'Sophie Zhang', date: d(-14), kind: 'pdf' },
    { id: 'F4', job: 'J-1041', name: 'Signed contract – Doyle.pdf', size: '540 KB', by: 'Jason Park', date: d(-20), kind: 'pdf' },
    { id: 'F5', job: 'J-1042', name: 'Roof inspection report.pdf', size: '2.1 MB', by: 'Daniel Ortiz', date: d(-6), kind: 'pdf' },
    { id: 'F6', job: 'J-1050', name: 'Structural calcs.xlsx', size: '88 KB', by: 'Daniel Ortiz', date: d(-30), kind: 'xls' },
    { id: 'F7', job: 'J-1050', name: 'Zoning approval.pdf', size: '760 KB', by: 'Nina Patel', date: d(-40), kind: 'pdf' },
    { id: 'F8', job: 'J-1047', name: 'Scaffold permit.pdf', size: '410 KB', by: 'Nina Patel', date: d(-8), kind: 'pdf' },
    { id: 'F9', job: 'J-1046', name: 'Floor plan – exam rooms.dwg', size: '5.3 MB', by: 'Jason Park', date: d(-12), kind: 'dwg' },
    { id: 'F10', job: 'J-1044', name: 'Insurance certificate (COI).pdf', size: '210 KB', by: 'Nina Patel', date: d(-3), kind: 'pdf' },
  ];

  const compliance = [
    { id: 'CP1', item: 'General Liability Insurance (COI)', owner: 'Company', expires: d(48), status: 'Valid', source: 'Trellis' },
    { id: 'CP2', item: "Workers' Comp Certificate", owner: 'Company', expires: d(12), status: 'Expiring soon', source: 'Trellis' },
    { id: 'CP3', item: 'NYC Home Improvement Contractor License', owner: 'Company', expires: d(210), status: 'Valid', source: 'Trellis' },
    { id: 'CP4', item: 'OSHA 30 – ' + workers[0].name, owner: workers[0].name, expires: d(-5), status: 'Expired', source: 'Trellis' },
    { id: 'CP5', item: 'SST card – ' + workers[9].name, owner: workers[9].name, expires: d(25), status: 'Expiring soon', source: 'Trellis' },
    { id: 'CP6', item: 'DOB Permit – Flushing Plaza', owner: 'J-1043', expires: d(180), status: 'Valid', source: 'Trellis' },
    { id: 'CP7', item: 'Sidewalk shed permit – Astoria', owner: 'J-1047', expires: d(30), status: 'Valid', source: 'Trellis' },
  ];

  const integrations = [
    { key: 'dropbox', name: 'Dropbox', letter: 'D', desc: 'Job folders, drawings, permits and field photos stored automatically in the right job folder.', on: true, last: '2 min ago', stats: '1,284 files synced' },
    { key: 'quickbooks', name: 'QuickBooks', letter: 'Q', desc: 'Customers, estimates, invoices, payments and timesheets sync both ways. No double entry.', on: true, last: '5 min ago', stats: '7 invoices · 5 estimates' },
    { key: 'whatsapp', name: 'WhatsApp Business', letter: 'W', desc: 'Send job details, schedules and alerts to field workers and clients. Replies and photos come back into the hub.', on: true, last: 'Live', stats: '38 workers connected' },
    { key: 'wechat', name: 'WeChat / WeCom', letter: '微', desc: 'Chinese-speaking crews and clients chat in WeChat, with built-in auto-translate to English.', on: true, last: 'Live', stats: '16 workers connected' },
    { key: 'lark', name: 'Lark', letter: 'L', desc: 'Office team chat, approvals and calendar stay in sync with jobs and schedules.', on: true, last: '1 min ago', stats: '#office-ops linked' },
    { key: 'trellis', name: 'Trellis', letter: 'T', desc: 'Licenses, insurance and compliance documents tracked with expiry alerts. (Exact connection to be confirmed.)', on: false, last: 'Not connected', stats: 'Setup pending' },
  ];

  const activity = [
    { at: '10:05 AM', icon: '💬', text: 'Crew B reported 3 rotten roof deck sheets on J-1042 (WhatsApp)' },
    { at: '9:14 AM', icon: '📷', text: 'Crew C uploaded a photo to J-1041 → saved to Dropbox' },
    { at: '8:02 AM', icon: '📄', text: 'DOB permit approved for J-1043, uploaded by Nina Patel' },
    { at: '7:30 AM', icon: '⏱️', text: '41 field workers clocked in (GPS verified)' },
    { at: 'Yesterday', icon: '💵', text: 'Payment of $52,000 received for INV-2205 (QuickBooks)' },
    { at: 'Yesterday', icon: '✅', text: 'Estimate EST-0315 approved by NorthShore Medical Group' },
  ];

  const revenue = [
    { m: 'Jul', billed: 284000, collected: 251000 },
    { m: 'Aug', billed: 312000, collected: 298000 },
    { m: 'Sep', billed: 268000, collected: 270000 },
    { m: 'Oct', billed: 341000, collected: 306000 },
    { m: 'Nov', billed: 365000, collected: 322000 },
    { m: 'Dec', billed: 166950, collected: 102550 },
  ];

  window.DEMO_SEED = { crews, workers, office, customers, jobs, invoices, estimates, conversations, timesheets, files, compliance, integrations, activity, revenue, today: d(0) };
})();
