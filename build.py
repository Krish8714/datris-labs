"""Builds the DATRIS Labs static site. Run: python3 build.py  (writes the .html files next to this script)."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).parent
LINKEDIN = "https://www.linkedin.com/in/karthik-ithakota-5a1188149/"
EMAIL = "datrislabs@gmail.com"
BLOG = "https://krish8714.github.io/"
TOPMATE = "https://topmate.io/karthik.ithakota"

FORM_TO = "https://api.web3forms.com/submit"
W3F_KEY = "29c33256-c746-4aca-9a4a-c3f7e54b9e65"
NAV = [("index.html", "Home"), ("services.html", "Services"), ("training.html", "Training"),
       ("about.html", "About"), ("contact.html", "Contact")]



ICON = {
 "crm": '<path d="M4 6h16v12H4z"/><path d="M4 10h16M9 10v8"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>',
 "cloud": '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.2 9.1 4.5 4.5 0 0 0 7 18z"/>',
 "data": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
 "ops": '<path d="M5 7h9M5 12h14M5 17h9"/><circle cx="17" cy="7" r="2"/><circle cx="17" cy="17" r="2"/>',
 "ai": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18 15l.9 2.1L21 18l-2.1.9L18 21l-.9-2.1L15 18l2.1-.9z"/>',
}
TECH = [
 ("crm","Dynamics 365 and Power Platform","The core of every engagement.",["Dynamics 365 Customer Engagement","Dataverse data model and security","Model-driven apps and business process flows","Power Automate","Power Pages"]),
 ("code","Code and extensions","Business logic that holds up in production.",["C# plugins","Custom APIs","JavaScript and TypeScript on forms","Testing and performance tuning"]),
 ("cloud","Azure integration","Connecting Dataverse to other systems reliably.",["Azure Functions and Durable Functions","Service Bus and webhooks","Logic Apps","Managed identity and Key Vault"]),
 ("data","Data and migration","Getting legacy data in, and keeping it right.",["SSIS with KingswaySoft","Azure Data Factory","SQL Server","High-volume parallel loads and reconciliation"]),
 ("ops","ALM and delivery","Moving changes safely from dev to production.",["Solutions and environment strategy","Azure DevOps pipelines","Deploying packages across environments","Release checklists"]),
 ("ai","AI for CRM","Bringing AI into Dynamics 365 safely: grounded, secured and measured.",["Copilot Studio agents on Dataverse","Azure OpenAI and Azure AI Foundry","RAG over CRM data and documents","Agents that act through Custom APIs, with human approval","Power BI on Dataverse data"]),
]
def tech_grid():
    cards=[]
    for icon,title,line,items in TECH:
        lis="".join(f"<li>{i}</li>" for i in items)
        cards.append(f'''<div class="tech-card"><div class="tech-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[icon]}</svg></div>
<h3>{title}</h3><p>{line}</p><ul class="ticks">{lis}</ul></div>''')
    return '<div class="tech-grid">'+"".join(cards)+"</div>"
TECH_GRID = tech_grid()


CSS_V = hashlib.md5((ROOT / "assets/site.css").read_bytes()).hexdigest()[:8]

def page(file, title, description, body):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{label}</a>' for href, label in NAV
    )
    full_title = "DATRIS Labs: CRM, Data and AI" if file == "index.html" else f"{title} | DATRIS Labs"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://datris.tech/assets/og.png">
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css?v={CSS_V}">
<script>window.goatcounter = {{ path: function(p) {{ return 'datris.tech' + p; }} }};</script>
<script data-goatcounter="https://krish8714.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="34" height="34"><b>DATRIS</b><span>LABS</span></a>
<nav class="nav">
{nav}
<a class="nav-cta" href="contact.html">Get in touch</a>
</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap footer-grid">
<div><a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="34" height="34"><b>DATRIS</b><span>LABS</span></a>
<p>CRM, Data and AI, built for real projects. Dynamics 365 consulting, training and AI pilots from Hyderabad, India.</p></div>
<div><h4>Services</h4><a href="services.html">Solution design and reviews</a><a href="services.html">Plugins and integrations</a><a href="services.html">Data migration</a><a href="services.html">AI for CRM</a></div>
<div><h4>Company</h4><a href="about.html">About</a><a href="training.html">Training</a><a href="{BLOG}">Blog and series</a><a href="contact.html">Contact</a></div>
<div><h4>Contact</h4><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a><span>Hyderabad, India (IST)</span></div>
</div><div class="wrap footer-base">&copy; 2026 DATRIS Labs. All rights reserved.</div></footer>
</body>
</html>
"""
    (ROOT / file).write_text(html, encoding="utf-8")


CTA = f"""<section class="block"><div class="wrap">
<div class="cta"><div><h2>Have a project or a learning goal?</h2>
<p>Tell me what you're working on. I usually reply within a day.</p></div>
<a class="btn" href="contact.html">Get in touch</a></div>
</div></section>"""

# ---------------- Home ----------------
def svc_icon(k): return f'<div class="tech-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg></div>'
page("index.html", "Home",
     "DATRIS Labs: Dynamics 365, Power Platform, Azure integration, data migration and AI for CRM. Consulting, training and AI pilots.",
     f"""<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">Dynamics 365 &middot; Power Platform &middot; Azure &middot; AI</p>
<h1>CRM, Data and AI solutions, built for real projects</h1>
<p class="lead">DATRIS Labs helps teams design, build and fix Dynamics 365 solutions, connect them to Azure and their data, and take the first safe steps with AI. We also train the people who run them.</p>
<p class="btn-row"><a class="btn" href="contact.html">Discuss your project</a> <a class="btn ghost" href="services.html">Explore services</a></p>
</div>
<div class="hero-panel">
<div class="hp-head"><img src="assets/mark.svg" alt="" width="40" height="40"><div><b>What we do</b><span>Remote, from Hyderabad, India</span></div></div>
<a href="services.html">{svc_icon("crm")}<div><b>Consulting</b><span>Design, reviews and build support</span></div></a>
<a href="services.html">{svc_icon("data")}<div><b>Data migration</b><span>Legacy to Dataverse, at volume</span></div></a>
<a href="services.html" class="ai">{svc_icon("ai")}<div><b>AI for CRM</b><span>Copilot and agent pilots</span></div></a>
<a href="training.html">{svc_icon("code")}<div><b>Training</b><span>Hands-on programs and mentoring</span></div></a>
</div>
</div></section>

<section class="trust"><div class="wrap stats">
<div><b>8.5</b><span>years in IT</span></div>
<div><b>7</b><span>years on Dynamics 365 CE and Power Platform</span></div>
<div><b>PL-600</b><span>Microsoft Certified Solution Architect Expert</span></div>
<div><b>6</b><span>long-form series published from real projects</span></div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Services</p>
<h2>How we help</h2>
<p class="section-intro">One focus: the Microsoft business stack, from the CRM screen to the data and AI behind it.</p>
<div class="grid three">
<div class="card svc">{svc_icon("crm")}<h3>Consulting and architecture</h3>
<p>Solution design and reviews for Dynamics 365 and Power Platform: data model, security, plugins, Azure integrations and data migration.</p>
<a href="services.html">See services &rarr;</a></div>
<div class="card svc">{svc_icon("ai")}<h3>AI for CRM</h3>
<p>Copilot Studio agents and Azure OpenAI grounded on your Dataverse data, starting with a small, safe pilot with clear success measures.</p>
<a href="services.html">See AI pilots &rarr;</a></div>
<div class="card svc">{svc_icon("code")}<h3>Training and mentoring</h3>
<p>Live, hands-on programs built around one realistic project, plus mock interviews and career coaching for consultants and developers.</p>
<a href="training.html">See programs &rarr;</a></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">Capabilities</p>
<h2>Technology we work with</h2>
<p class="section-intro">Each group below is work done on real projects, not a list of buzzwords.</p>
{TECH_GRID}
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Problems we solve</p>
<h2>Where teams usually call us</h2>
<div class="grid two problems">
<div class="card"><h3>"Our plugins are slow or run twice"</h3><p>We find the cause, fix the design, and add tracing so it doesn't come back.</p></div>
<div class="card"><h3>"The integration drops messages"</h3><p>We rebuild it with Service Bus, retries and dead-letter handling, and add monitoring.</p></div>
<div class="card"><h3>"Go-live is close and the migration isn't ready"</h3><p>Mapping, load order, parallel loads and reconciliation, planned for cutover weekend.</p></div>
<div class="card"><h3>"We want AI, but don't know where to start"</h3><p>One small Copilot or agent pilot on your Dataverse data, with security and measures agreed first.</p></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">Process</p>
<h2>How an engagement works</h2>
<ol class="steps">
<li><b>Free 30-minute call</b>Describe the problem in general terms. No client documents needed.</li>
<li><b>Written scope and estimate</b>What we'll do, timeline and fee, on one page.</li>
<li><b>Delivery with weekly check-ins</b>Working sessions, reviews or build work you can see progress on.</li>
<li><b>Handover</b>Notes, diagrams and a walkthrough, so your team owns the result.</li>
</ol>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Insights</p>
<h2>Learn from our free series</h2>
<p class="section-intro">Long-form guides written from real Dynamics 365 projects.</p>
<div class="grid three">
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>Dataverse Plugins, Built for Production</h3><p>From your first plugin to Custom APIs and AI agents.</p></a>
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>Azure Functions with Dynamics 365</h3><p>Webhooks, Service Bus, Durable Functions and security.</p></a>
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>CRM Data Migration</h3><p>From the first meeting to go-live weekend.</p></a>
</div>
</div></section>

{CTA}""")

# ---------------- Services ----------------
page("services.html", "Services",
     "Dynamics 365 and Power Platform consulting: solution design, plugins and integrations, Azure, data migration and reviews.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Services</p>
<h1>Help where Dynamics 365 projects usually get stuck</h1>
<p class="lead">Remote engagements, sized to what you need: a one-off review, a design, or hands-on help with the build.</p>
</div></section>

<section class="block"><div class="wrap">
<div class="grid two">
<div class="card"><h3>Dynamics 365 and Power Platform solutions</h3>
<p>Design and build of model-driven apps on Dataverse.</p>
<ul><li>Data model, security roles and business units</li><li>Business process flows and Power Automate</li><li>Deciding what belongs in configuration, flows or code</li></ul></div>

<div class="card"><h3>Plugins, Custom APIs and client scripting</h3>
<p>Server and client code that holds up in production.</p>
<ul><li>C# plugins and Custom APIs</li><li>JavaScript and TypeScript form logic</li><li>Performance, error handling and testing</li></ul></div>

<div class="card"><h3>Azure integration</h3>
<p>Connecting Dataverse to other systems the reliable way.</p>
<ul><li>Webhooks, Service Bus and Azure Functions</li><li>Retries, dead-letter queues and monitoring</li><li>Managed identity and Key Vault</li></ul></div>

<div class="card"><h3>Data migration</h3>
<p>Moving legacy data into Dataverse without surprises on go-live weekend.</p>
<ul><li>Mapping, cleansing and load order</li><li>SSIS with KingswaySoft, and Azure Data Factory</li><li>High-volume parallel loads and reconciliation</li></ul></div>

<div class="card"><h3>Solution and health reviews</h3>
<p>A second pair of eyes on an existing implementation.</p>
<ul><li>Architecture and design review</li><li>Plugin, flow and security checks</li><li>A written list of risks and fixes, in priority order</li></ul></div>

<div class="card accent"><h3>Copilot and AI agents for CRM</h3>
<p>Practical AI on top of Dynamics 365, starting small and safe.</p>
<ul><li>Copilot Studio agents grounded on your Dataverse data</li><li>Azure OpenAI with retrieval over CRM records and documents</li><li>Agents that act through Custom APIs, with approval steps</li><li>Pilots and proofs of concept with clear success measures</li></ul></div>

<div class="card"><h3>ALM and deployment</h3>
<p>Getting changes from development to production safely.</p>
<ul><li>Solutions, environments and pipelines in Azure DevOps</li><li>Deployment of solutions and migration packages</li><li>Release checklists</li></ul></div>
</div>
<p class="note" style="margin-top:24px">Engagements are remote. Share projects in general terms first; no client documents or code until we agree how to work together.</p>
</div></section>

{CTA}""")

# ---------------- Training ----------------
page("training.html", "Training",
     "Live, hands-on Dynamics 365 training: an architect integration track and a job-ready CRM program for 0 to 4 years of experience.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Training programs</p>
<h1>Learn Dynamics 365 the way real projects need it</h1>
<p class="lead">Live, hands-on sessions built around one realistic lending project. You build every piece yourself, break it on purpose, fix it, and learn how to explain it in an interview.</p>
</div></section>

<section class="block"><div class="wrap">
<div class="grid two">
<div class="card accent"><h3>Architect integration track</h3>
<p>1:1 &middot; for senior consultants moving to Solution Architect roles</p>
<p class="price">Fee on request</p>
<ul><li>Dataverse Web API, plugins and Custom APIs</li><li>Azure Functions, Durable Functions, Service Bus</li><li>Security with managed identity and Key Vault</li><li>Data migration with ADF, ALM with Azure DevOps, monitoring</li><li>4 coaching sessions: solution design, project story, resume, mock architect interview</li></ul>
<p class="note">A technical-only option (12 sessions, no coaching) is also available.</p></div>

<div class="card accent"><h3>Job-ready CRM program</h3>
<p>Small group &middot; for developers with 0 to 4 years</p>
<p class="price">Fee on request</p>
<ul><li>Dataverse, security, model-driven apps, FetchXML</li><li>JavaScript, TypeScript and an intro to PCF</li><li>C# plugins, custom workflow activities, Custom APIs</li><li>Power Automate, canvas apps, Power Pages, Copilot Studio</li><li>Web API, Azure basics, ALM, then a capstone project and mock interviews</li></ul>
<p class="note">Next batch planned for March 2027.</p></div>
</div>
</div></section>

<section class="block soft"><div class="wrap prose">
<h2>How every session works</h2>
<ul>
<li><b>Design first:</b> the business problem and why one approach beats another.</li>
<li><b>You build it:</b> hands-on in your own environment, not watching a screen.</li>
<li><b>Day-2 problems:</b> what breaks in production and how to find the cause.</li>
<li><b>Using AI:</b> where AI helps with the topic, and where it gets it wrong.</li>
<li><b>Interview practice:</b> the questions real panels ask, answered out loud.</li>
</ul>
<h2 style="margin-top:32px">Before you join</h2>
<p>Sessions are live online, on weekends, in India time (IST). You practise on a sample project, never on your client's systems, data or code. International learners are welcome; ask for USD pricing.</p>
<p class="btn-row"><a class="btn" href="contact.html">Ask about a program</a> <a class="btn ghost" href="{TOPMATE}">Single mentoring sessions</a></p>
</div></section>""")

# ---------------- About ----------------
page("about.html", "About",
     "DATRIS Labs is led by Karthik Ithakota, a Microsoft-certified Power Platform Solution Architect with 7 years on Dynamics 365 projects.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">About</p>
<h1>Built by a practitioner, not a training factory</h1>
<p class="lead">DATRIS Labs is led by Karthik Ithakota, a Dynamics 365 and Power Platform Solution Architect in Hyderabad, India. Teams bring him in to design, review and rescue Dynamics 365 work; learners come to build real skills.</p>
</div></section>

<section class="block"><div class="wrap">
<div class="stats">
<div><b>8.5</b><span>years in IT</span></div>
<div><b>7</b><span>years on Dynamics 365 CE and Power Platform</span></div>
<div><b>2</b><span>Microsoft certifications: PL-600 and PL-400</span></div>
<div><b>6</b><span>long-form series published from real projects</span></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<h2>What I have done on projects</h2>
<p class="section-intro">Client names stay confidential. This is the kind of work I have delivered on enterprise Dynamics 365 programs.</p>
<div class="grid two">
<div class="card"><h3>Solution design</h3><p>Data models, security roles and business units, and the call on what belongs in configuration, Power Automate or code.</p></div>
<div class="card"><h3>Plugins and Custom APIs</h3><p>C# plugins and Custom APIs written for production: correct stages and images, no infinite loops, proper error handling and tracing.</p></div>
<div class="card"><h3>Azure integrations</h3><p>Dataverse connected to other systems through webhooks, Service Bus and Azure Functions, with retries and dead-letter handling.</p></div>
<div class="card"><h3>Large data migrations</h3><p>SSIS packages running in parallel for very high volumes, C# inside SSIS for complex transformations, and packages deployed from one environment to the next.</p></div>
<div class="card"><h3>Client-side development</h3><p>JavaScript and TypeScript for forms, ribbons and validation, built to be debuggable and maintainable.</p></div>
<div class="card"><h3>ALM and go-live</h3><p>Solution layering, deployments across environments, and the checklists that make a go-live weekend calm.</p></div>
</div>
<div class="focus"><div class="tech-icon" style="background:linear-gradient(135deg,#e08a2c,#f0a85a)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON["ai"]}</svg></div>
<div><h3>Current focus: AI for CRM</h3><p>Copilot Studio agents grounded on Dataverse, Azure OpenAI with retrieval over CRM data, and agents that act through Custom APIs with human approval. If you want to try AI on your Dynamics 365 data, a small, safe pilot is the best place to start.</p></div></div>
</div></section>

<section class="block"><div class="wrap">
<h2>How a project engagement works</h2>
<p class="section-intro">Small, clear steps, so you always know what you are paying for.</p>
<ol class="steps">
<li><b>Free 30-minute call</b>You describe the problem in general terms. No client documents needed.</li>
<li><b>Written scope and estimate</b>What I will do, what I need from you, timeline and fee, in one page.</li>
<li><b>Delivery with weekly check-ins</b>Working sessions, reviews or build work, with progress you can see.</li>
<li><b>Handover</b>Notes, diagrams and a walkthrough, so your team owns the result.</li>
</ol>
</div></section>

<section class="block soft"><div class="wrap">
<div class="grid two">
<div class="card"><h3>Ways to work together</h3>
<ul><li>Architecture or solution review (fixed scope)</li><li>Hands-on build support for plugins, integrations or migrations</li><li>Part-time remote support alongside your team</li><li>Coaching for your in-house developers</li><li>AI pilot: a Copilot or agent on your Dataverse data</li></ul></div>
<div class="card"><h3>Practical details</h3>
<ul><li>Remote, based in Hyderabad (IST, UTC+5:30)</li><li>Overlap with Singapore, Gulf, UK and Europe working hours</li><li>Evening and weekend availability for part-time work</li><li>Confidentiality respected; NDA on request</li></ul></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<div class="grid two">
<div><h2>Certifications</h2>
<ul class="ticks big"><li>Microsoft Certified: Power Platform Solution Architect Expert (PL-600)</li><li>Microsoft Certified: Power Platform Developer Associate (PL-400)</li></ul></div>
<div><h2>Why "DATRIS"</h2>
<p class="section-intro" style="margin:0">DATRIS started as a learning project: one realistic system that connects Dynamics 365 to Azure, a data platform and AI. The same project runs through the training programs, so learners build something end to end instead of collecting demos.</p></div>
</div>
<p class="btn-row" style="margin-top:32px"><a class="btn" href="contact.html">Discuss a project</a> <a class="btn ghost" href="{BLOG}">Read the series</a> <a class="btn ghost" href="{LINKEDIN}">LinkedIn profile</a></p>
</div></section>

{CTA}""")

# ---------------- Contact ----------------
page("contact.html", "Contact",
     "Contact DATRIS Labs about Dynamics 365 consulting, training programs or mentoring.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Contact</p>
<h1>Let's talk about what you need</h1>
<p class="lead">Message on LinkedIn or by email. I usually reply within a day.</p>
<p class="btn-row"><a class="btn" href="{LINKEDIN}">Message on LinkedIn</a> <a class="btn ghost" href="mailto:{EMAIL}?subject=DATRIS%20Labs%20enquiry">Email {EMAIL}</a></p>
</div></section>

<section class="block"><div class="wrap prose">
<h2>To get a useful reply quickly, tell me</h2>
<ol>
<li>Your current role and years of experience, or your company and project</li>
<li>What you want: <a href="services.html">consulting</a>, a <a href="training.html">training program</a>, or a <a href="{TOPMATE}">mentoring session</a></li>
<li>Your goal and timeline, for example "interview-ready in two months" or "go-live in March"</li>
<li>Your country and preferred days or times</li>
</ol>
<p class="note">Please describe projects in general terms. Don't send client names, client documents or code.</p>
</div></section>

<section class="block soft"><div class="wrap">
<h2>Send a message</h2>
<p class="section-intro">Fill this in and it comes straight to my inbox. I usually reply within a day.</p>
<form class="contact-form card" action="{FORM_TO}" method="POST">
<input type="hidden" name="access_key" value="{W3F_KEY}">
<input type="hidden" name="subject" value="New enquiry from datris.tech">
<input type="hidden" name="from_name" value="DATRIS Labs website">
<input type="hidden" name="redirect" value="https://datris.tech/thanks.html">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<div class="row"><label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label></div>
<div class="row"><label>I'm interested in
<select name="interest"><option>Consulting or a project</option><option>AI for CRM pilot</option><option>Training program</option><option>Mentoring or interview prep</option><option>Something else</option></select></label>
<label>Country<input name="country" placeholder="e.g. India, Singapore, UK"></label></div>
<label>Message<textarea name="message" rows="6" required placeholder="Your role or company, what you need, and your timeline. Please keep client details general."></textarea></label>
<button class="btn" type="submit">Send message</button>
</form>
</div></section>""")

page("thanks.html", "Thank you", "Message received.",
     """<section class="page-head"><div class="wrap">
<p class="eyebrow">Message sent</p>
<h1>Thanks, your message is on its way</h1>
<p class="lead">I usually reply within a day. Meanwhile, you can read the free series or look at the training programs.</p>
<p class="btn-row"><a class="btn" href="index.html">Back to home</a> <a class="btn ghost" href="training.html">Training programs</a></p>
</div></section>""")

print("built", [p for p, _ in NAV])
