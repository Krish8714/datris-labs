"""Builds the DATRIS Labs static site. Run: python3 build.py  (writes the .html files next to this script)."""
from pathlib import Path

ROOT = Path(__file__).parent
LINKEDIN = "https://www.linkedin.com/in/karthik-ithakota-5a1188149/"
EMAIL = "ithakotakarthik72@gmail.com"
BLOG = "https://krish8714.github.io/"
TOPMATE = "https://topmate.io/karthik.ithakota"

NAV = [("index.html", "Home"), ("services.html", "Services"), ("training.html", "Training"),
       ("about.html", "About"), ("contact.html", "Contact")]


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
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/mark.svg" alt=""><b>DATRIS</b><span>LABS</span></a>
<nav class="nav">
{nav}
</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap">
<span>&copy; 2026 DATRIS Labs. CRM, Data and AI, built for real projects.</span>
<span><a href="{BLOG}">Blog</a> &middot; <a href="{LINKEDIN}">LinkedIn</a> &middot; <a href="mailto:{EMAIL}">Email</a></span>
</div></footer>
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
page("index.html", "Home",
     "Dynamics 365, Power Platform, Azure integration and data: consulting, hands-on training and mentoring from a certified Solution Architect.",
     f"""<section class="hero"><div class="wrap">
<div>
<p class="eyebrow">DATRIS Labs &middot; Hyderabad, India</p>
<h1>CRM, Data and AI, built the way real projects need it</h1>
<p class="lead">Dynamics 365, Power Platform, Azure integration and data migration. Consulting, hands-on training and mentoring from a Microsoft-certified Solution Architect.</p>
<p class="btn-row"><a class="btn" href="contact.html">Talk about your project</a> <a class="btn ghost" href="training.html">See training programs</a></p>
</div>
<img class="hero-mark" src="assets/mark.svg" alt="DATRIS Labs logo">
</div></section>

<section class="block"><div class="wrap">
<h2>What DATRIS Labs does</h2>
<p class="section-intro">One focus: the Microsoft business stack, from the CRM screen to the data behind it.</p>
<div class="grid three">
<div class="card accent"><div class="icon">1</div><h3>Consulting and architecture</h3>
<p>Solution design and reviews for Dynamics 365 and Power Platform: data model, security, plugins, integrations with Azure, and data migration.</p>
<a href="services.html">See services &rarr;</a></div>
<div class="card accent"><div class="icon">2</div><h3>Hands-on training</h3>
<p>Live programs built around one realistic project. You build every piece yourself, break it on purpose, and learn to explain it in an interview.</p>
<a href="training.html">See programs &rarr;</a></div>
<div class="card accent"><div class="icon">3</div><h3>Mentoring and interview prep</h3>
<p>One-to-one sessions for consultants and developers: project-round practice, mock interviews and career direction.</p>
<a href="{TOPMATE}">Book a session &rarr;</a></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<h2>Technology we work with</h2>
<p class="section-intro">Deep on Dynamics 365 and Power Platform, connected to Azure and the data world.</p>
<ul class="tags">
<li>Dynamics 365 CE</li><li>Dataverse</li><li>Model-driven apps</li><li>Power Automate</li><li>Power Pages</li>
<li>C# plugins</li><li>Custom APIs</li><li>JavaScript / TypeScript</li><li>Azure Functions</li><li>Service Bus</li>
<li>Logic Apps</li><li>Azure Data Factory</li><li>SSIS and KingswaySoft</li><li>SQL Server</li><li>Azure DevOps ALM</li>
<li>Copilot Studio</li><li>Power BI</li>
</ul>
</div></section>

<section class="block"><div class="wrap">
<h2>How we work</h2>
<p class="section-intro">The same approach in every engagement and every training session.</p>
<ol class="steps">
<li><b>Understand the problem</b>The business need first, then the technology.</li>
<li><b>Design it properly</b>Where the logic lives, how data flows, what can fail.</li>
<li><b>Build it hands-on</b>Real code and configuration, not slides.</li>
<li><b>Plan for day 2</b>Monitoring, errors, deployment and handover.</li>
</ol>
</div></section>

<section class="block soft"><div class="wrap">
<h2>Learn from the free series first</h2>
<p class="section-intro">Long-form guides written from real Dynamics 365 projects: Dataverse plugins for production, Azure Functions with Dynamics 365, CRM data migration and more.</p>
<p class="btn-row"><a class="btn ghost" href="{BLOG}">Read the series</a></p>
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
<p class="price">&#8377;32,999 <small>/ 16 sessions</small></p>
<ul><li>16 live 1:1 sessions, 60 minutes each</li><li>Dataverse Web API, plugins and Custom APIs</li><li>Azure Functions, Durable Functions, Service Bus</li><li>Security with managed identity and Key Vault</li><li>Data migration with ADF, ALM with Azure DevOps, monitoring</li><li>4 coaching sessions: solution design, project story, resume, mock architect interview</li></ul>
<p class="note">Technical track only (12 sessions): &#8377;29,999</p></div>

<div class="card accent"><h3>Job-ready CRM program</h3>
<p>Small group &middot; for developers with 0 to 4 years</p>
<p class="price">Fee on request</p>
<ul><li>20 live sessions, 60 minutes each, 4 to 6 people</li><li>Dataverse, security, model-driven apps, FetchXML</li><li>JavaScript, TypeScript and an intro to PCF</li><li>C# plugins, custom workflow activities, Custom APIs</li><li>Power Automate, canvas apps, Power Pages, Copilot Studio</li><li>Web API, Azure basics, ALM, then a capstone project and mock interviews</li></ul>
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
     "DATRIS Labs is led by Karthik Ithakota, a Microsoft-certified Power Platform Solution Architect with 7 years in Dynamics 365.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">About</p>
<h1>Built by a practitioner, not a training factory</h1>
</div></section>

<section class="block"><div class="wrap prose">
<p>DATRIS Labs is led by <b>Karthik Ithakota</b>, a Dynamics 365 and Power Platform architect based in Hyderabad, India. He has 8.5 years in IT, 7 of them on Dynamics 365 Customer Engagement and Power Platform projects.</p>
<p>His work covers the full path of a CRM project: data model and security, C# plugins and client scripts, integrations with Azure, and large data migrations with SSIS and Azure Data Factory, including parallel loads for high volumes and deployments across environments.</p>
<h2 style="margin-top:32px">Certifications</h2>
<ul>
<li>Microsoft Certified: Power Platform Solution Architect Expert (PL-600)</li>
<li>Microsoft Certified: Power Platform Developer Associate (PL-400)</li>
</ul>
<h2 style="margin-top:32px">Why "DATRIS"</h2>
<p>DATRIS started as a learning project: one realistic system that connects Dynamics 365 to Azure, a data platform and AI. The same project now runs through the training programs, so learners build something end to end instead of collecting disconnected demos.</p>
<h2 style="margin-top:32px">Writing</h2>
<p>Karthik publishes long-form series from real projects on <a href="{BLOG}">his blog</a> and on <a href="{LINKEDIN}">LinkedIn</a>.</p>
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
</div></section>""")

print("built", [p for p, _ in NAV])
