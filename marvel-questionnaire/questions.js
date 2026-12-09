/* Questionnaire definition, shared by the client form (index.html) and the answers page (results.html). */
window.QUESTIONNAIRE = [
  {
    id: 'about', phase: 'Site Survey', icon: '📋', title: 'Let’s start with you',
    intro: 'A few details so we know who we’re building this with.',
    questions: [
      { id: 'name', type: 'text', label: 'Your full name', placeholder: 'e.g. Tiffany Yeung', required: true, half: true },
      { id: 'role', type: 'text', label: 'Your role at Marvel Contracting', placeholder: 'e.g. Office Manager', half: true },
      { id: 'email', type: 'email', label: 'Email', placeholder: 'you@company.com', half: true },
      { id: 'phone', type: 'tel', label: 'Best phone number', placeholder: '(718) 000-0000', half: true },
      { id: 'decision', type: 'text', label: 'Who else is involved in the decision?', placeholder: 'e.g. Owner, Operations Manager', help: 'So we can make sure everyone’s needs are covered.' },
      { id: 'contact', type: 'radio', label: 'Preferred way to stay in touch', options: ['Phone call', 'Email', 'WhatsApp', 'WeChat'] },
    ],
  },
  {
    id: 'company', phase: 'Foundation', icon: '🏗️', title: 'Your company & team',
    intro: 'This helps us size the system correctly from day one.',
    questions: [
      { id: 'services', type: 'checks', label: 'What type of work do you do?', options: ['Windows & doors', 'Storefront systems', 'Interior renovations', 'Commercial build-outs', 'General contracting', 'Roofing', 'Masonry / facade', 'Electrical', 'Plumbing', 'Other'], other: true },
      { id: 'clients', type: 'checks', label: 'Who are your clients?', options: ['Homeowners', 'Commercial / retail', 'Property managers & co-ops', 'General contractors (as sub)', 'Government / public projects'] },
      { id: 'office', type: 'radio', label: 'Office staff', options: ['Under 10', '10–15', '16–25', '25+'], half: true },
      { id: 'field', type: 'radio', label: 'Field workers', options: ['Under 25', '25–50', '50–75', '75–100', '100+'], half: true },
      { id: 'crews', type: 'radio', label: 'How many crews / teams?', options: ['1–3', '4–6', '7–10', '10+'], half: true },
      { id: 'activeJobs', type: 'radio', label: 'Jobs running at the same time', options: ['1–5', '6–15', '16–30', '30+'], half: true },
      { id: 'languages', type: 'checks', label: 'Languages your team uses day to day', options: ['English', 'Chinese (Mandarin)', 'Chinese (Cantonese)', 'Spanish', 'Other'], other: true },
      { id: 'growth', type: 'radio', label: 'Do you expect the team to grow in the next 12 months?', options: ['Yes, significantly', 'A little', 'About the same', 'Not sure'] },
    ],
  },
  {
    id: 'tools', phase: 'Framing', icon: '🧰', title: 'The apps you use today',
    intro: 'You mentioned Dropbox, Lark, WeChat, WhatsApp, QuickBooks and Trellis. Each one connects differently, so the details matter.',
    questions: [
      { id: 'qbVersion', type: 'radio', label: 'Which QuickBooks do you use?', options: ['QuickBooks Online', 'QuickBooks Desktop (Pro / Premier)', 'QuickBooks Enterprise', 'Not sure'], tag: 'QuickBooks' },
      { id: 'qbUse', type: 'checks', label: 'What do you use QuickBooks for?', options: ['Estimates', 'Invoices', 'Receiving payments', 'Payroll', 'Job costing', 'Bills & expenses', 'Reports'], tag: 'QuickBooks' },
      { id: 'dropbox', type: 'checks', label: 'What do you keep in Dropbox?', options: ['Drawings & plans', 'Permits', 'Contracts', 'Job photos', 'Invoices & receipts', 'Safety documents'], tag: 'Dropbox' },
      { id: 'whatsapp', type: 'radio', label: 'How does your team use WhatsApp?', options: ['Personal WhatsApp', 'WhatsApp Business app', 'WhatsApp Business API', 'Group chats per job', 'Not sure'], tag: 'WhatsApp' },
      { id: 'wechat', type: 'radio', label: 'Which WeChat do you use?', options: ['Regular WeChat', 'WeCom (WeChat Work)', 'WeChat Official Account', 'Not sure'], tag: 'WeChat' },
      { id: 'lark', type: 'checks', label: 'What do you use Lark for?', options: ['Team chat', 'Docs', 'Tasks', 'Calendar', 'Approvals', 'Sheets / Base'], tag: 'Lark' },
      { id: 'trellis', type: 'text', label: 'Which “Trellis” do you use, and what for?', placeholder: 'Website link or a short description', help: 'Several products share this name, so this helps us connect the right one.', tag: 'Trellis' },
      { id: 'otherTools', type: 'checks', label: 'Any other tools in the mix?', options: ['Excel / Google Sheets', 'Paper forms', 'Google Calendar', 'CompanyCam', 'Procore', 'Buildertrend', 'ADP / Gusto', 'None'], other: true },
      { id: 'stopUsing', type: 'textarea', label: 'Is there any app you’d love to stop using completely?', placeholder: 'Tell us which one and why' },
    ],
  },
  {
    id: 'pain', phase: 'Inspection', icon: '🔍', title: 'What’s slowing you down',
    intro: 'The biggest wins come from fixing the most painful parts first.',
    questions: [
      { id: 'timeWasters', type: 'checks', max: 3, label: 'Pick your top 3 time-wasters', options: ['Chasing updates from the field', 'Scheduling & moving crews', 'Collecting photos & documents', 'Re-typing info between apps', 'Making estimates & invoices', 'Tracking hours & payroll', 'Following up on payments', 'Tracking permits & insurance', 'Language barriers', 'Not knowing if a job is profitable'] },
      { id: 'hoursLost', type: 'radio', label: 'Roughly how many office hours are lost to this each week?', options: ['Under 5', '5–10', '10–20', '20–40', '40+'] },
      { id: 'oneThing', type: 'textarea', label: 'If we could fix ONE thing for you tomorrow, what would it be?', placeholder: 'Be as specific as you like', required: true },
      { id: 'story', type: 'textarea', label: 'Tell us about a recent job where something went wrong or got delayed. What happened?', placeholder: 'Optional, but very helpful' },
    ],
  },
  {
    id: 'features', phase: 'Floor Plan', icon: '📐', title: 'What should the system do?',
    intro: 'Mark how important each feature is. This shapes Phase 1.',
    questions: [
      {
        id: 'priorities', type: 'matrix', label: 'Feature priorities', cols: ['Must have', 'Nice to have', 'Not needed'],
        rows: ['Live owner dashboard', 'Jobs board (lead → invoice)', 'Crew scheduling & dispatch', 'One inbox for WhatsApp, WeChat & Lark', 'Auto translation (Chinese ↔ English)', 'Dropbox folders & field photos', 'QuickBooks estimates & invoices', 'GPS timesheets → payroll', 'Reports & job profitability', 'Permit, license & insurance tracking', 'Field worker phone app', 'Client portal (progress & online payment)', 'Materials & purchase orders', 'Change orders', 'Safety checklists & incident reports', 'Bids & proposals'],
      },
      { id: 'missing', type: 'textarea', label: 'Anything we missed that your business needs?', placeholder: 'e.g. window measurements, glass orders, warranty tracking…' },
      { id: 'demoFeedback', type: 'textarea', label: 'Did anything in the demo not match how you work?', placeholder: 'Your honest feedback helps us get it right' },
    ],
  },
  {
    id: 'crew', phase: 'Crew', icon: '👷', title: 'Your field team',
    intro: 'The system only works if it’s easy for the people on site.',
    questions: [
      { id: 'phones', type: 'radio', label: 'Do your field workers have smartphones?', options: ['Almost all of them', 'Most of them', 'About half', 'Few of them'] },
      { id: 'phoneType', type: 'checks', label: 'Mostly iPhone or Android?', options: ['iPhone', 'Android', 'Not sure'] },
      { id: 'appPref', type: 'radio', label: 'What would your workers prefer?', options: ['A simple app made for them', 'Only WhatsApp / WeChat, no new app', 'Either is fine'] },
      { id: 'gps', type: 'radio', label: 'Are you comfortable with GPS-verified clock in/out?', options: ['Yes', 'Yes, during work hours only', 'Let’s discuss'] },
      { id: 'pay', type: 'checks', label: 'How are field workers paid?', options: ['Hourly', 'Daily rate', 'Per job / piece', 'Subcontractors (1099)', 'Salary'] },
      { id: 'payroll', type: 'radio', label: 'Who runs payroll today?', options: ['QuickBooks Payroll', 'ADP', 'Gusto', 'Outside accountant', 'Other'] },
    ],
  },
  {
    id: 'access', phase: 'Wiring', icon: '🔌', title: 'Access, data & setup',
    intro: 'Who sees what, and what we bring over from your current systems.',
    questions: [
      { id: 'financeAccess', type: 'checks', label: 'Who should see money (invoices, margins, payroll)?', options: ['Owner', 'Office manager', 'Bookkeeper / accounting', 'Project managers', 'Estimators'] },
      { id: 'import', type: 'checks', label: 'What should we import on day one?', options: ['Customer list', 'Active jobs', 'Past jobs', 'Dropbox files', 'Worker list', 'Price list / items', 'Nothing, start fresh'] },
      { id: 'clientPortal', type: 'radio', label: 'Should your clients get their own login?', options: ['Yes', 'Maybe later', 'No'] },
      { id: 'branding', type: 'radio', label: 'Should the system use your logo & colors?', options: ['Yes, we’ll send our logo', 'Yes, please design one', 'Not important'] },
      { id: 'security', type: 'radio', label: 'Any requirements for data security or storage?', options: ['No special requirements', 'Data must stay in the US', 'Let’s discuss'] },
    ],
  },
  {
    id: 'budget', phase: 'Budget & Schedule', icon: '💰', title: 'Budget & timeline',
    intro: 'This helps us recommend the right scope. There are no wrong answers, and we’ll always propose options.',
    questions: [
      { id: 'budget', type: 'cards', label: 'What budget range are you planning for the build?', required: true, options: [
        { v: 'Under $15,000', d: 'Core essentials' },
        { v: '$15,000 – $25,000', d: 'Phase 1 · core hub + key apps' },
        { v: '$25,000 – $40,000', d: 'Most features & integrations' },
        { v: '$40,000 – $60,000', d: 'Full system, all six apps' },
        { v: '$60,000+', d: 'Full system + advanced extras' },
        { v: 'Not sure yet', d: 'Recommend what fits best' },
      ] },
      { id: 'approach', type: 'radio', label: 'How would you like to build it?', options: ['Phase 1 first, then add more', 'Everything at once', 'Not sure, advise us'] },
      { id: 'payment', type: 'radio', label: 'Preferred payment structure', options: ['Milestone payments', 'Monthly installments', 'Open to options'] },
      { id: 'support', type: 'radio', label: 'Monthly budget for hosting, support & improvements after launch', options: ['Under $500 / mo', '$500 – $1,000 / mo', '$1,000 – $2,000 / mo', 'Not sure'] },
      { id: 'launch', type: 'radio', label: 'When would you like to go live?', options: ['ASAP (within 2 months)', '2–3 months', '3–6 months', 'Flexible'], half: true },
      { id: 'decisionTime', type: 'radio', label: 'When do you plan to decide?', options: ['This week', 'Within 2 weeks', 'Within a month', 'Later'], half: true },
      { id: 'deadline', type: 'text', label: 'Any important dates or busy seasons we should plan around?', placeholder: 'e.g. spring season starts in March' },
      { id: 'vendors', type: 'radio', label: 'Are you talking to other software providers?', options: ['No, just you', 'Yes, a few', 'We tried other software before'] },
      { id: 'vendorsNote', type: 'text', label: 'If you tried other software before, what didn’t work?', placeholder: 'Optional' },
    ],
  },
  {
    id: 'final', phase: 'Final Walkthrough', icon: '✅', title: 'Final walkthrough',
    intro: 'Review your answers, add anything else, and send it over.',
    questions: [
      { id: 'anythingElse', type: 'textarea', label: 'Anything else you’d like us to know before our meeting?', placeholder: 'Questions, ideas, concerns…' },
    ],
    review: true,
  },
];
