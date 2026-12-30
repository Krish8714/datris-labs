"""Builds the DATRIS Tech static site. Run: python3 build.py  (writes the .html files next to this script)."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).parent
LINKEDIN = "https://www.linkedin.com/in/karthik-ithakota-5a1188149/"
EMAIL = "datrislabs@gmail.com"
ORG_LD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"ProfessionalService","name":"DATRIS Tech","url":"https://datris.tech/",
"logo":"https://datris.tech/assets/mark.svg","image":"https://datris.tech/assets/og.png","email":"datrislabs@gmail.com",
"description":"Microsoft Dynamics 365, Power Platform, Azure integration, data engineering and AI consulting and training, delivered remotely.",
"areaServed":"Worldwide","address":{"@type":"PostalAddress","addressLocality":"Hyderabad","addressCountry":"IN"},
"founder":{"@type":"Person","name":"Karthik Ithakota","jobTitle":"Power Platform Solution Architect","sameAs":["https://www.linkedin.com/in/karthik-ithakota-5a1188149/"]},
"knowsAbout":["Microsoft Dynamics 365","Power Platform","Dataverse","Azure Functions","Microsoft Fabric","Azure Databricks","Copilot Studio","Azure OpenAI","Data migration"],
"sameAs":["https://www.linkedin.com/in/karthik-ithakota-5a1188149/","https://krish8714.github.io/"]}
</script>"""
BLOG = "https://krish8714.github.io/"
TOPMATE = "https://topmate.io/karthik.ithakota"

HANDBOOK = """<section class="block handbook-top"><div class="wrap">
<aside class="handbook" aria-label="The Integration Handbook">
<p class="handbook-tag">Early Edition &middot; PDF</p>
<h2><a href="integration-handbook.html">Dataverse + Azure: <span>The Integration Handbook</span></a></h2>
<p>Learn to connect Dynamics 365 to Azure from zero: queues, retries, security, testing and CI/CD, in 17 chapters with real CRM scenarios and a capstone project.</p>
<p class="btn-row"><a class="btn" href="https://krish8714.github.io/files/integration-handbook-sample-chapter-1.pdf" data-goatcounter-click="handbook-sample-datris-__P__">Read Chapter 1 free</a> <a class="btn ghost" href="https://topmate.io/karthik.ithakota/2490645?utm_source=datris&amp;utm_medium=__P__&amp;utm_campaign=handbook" data-goatcounter-click="handbook-buy-datris-__P__">Get the handbook</a></p>
<p class="handbook-offer">First 20 buyers get 50% off with code <b>EARLY20</b>. Every future update is free.</p>
</aside>
</div></section>

"""


import json as _json0
ABOUT_LD = '<script type="application/ld+json">' + _json0.dumps({"@context":"https://schema.org","@type":"Person","name":"Karthik Ithakota","url":"https://datris.tech/about.html",
 "jobTitle":"Dynamics 365 & Power Platform Solution Architect","worksFor":{"@type":"Organization","name":"DATRIS Tech","url":"https://datris.tech/"},
 "hasCredential":["Microsoft Certified: Power Platform Solution Architect Expert","Microsoft Certified: Agentic AI Business Solutions Architect Expert","Microsoft Certified: Power Platform Developer Associate"],
 "knowsAbout":["Microsoft Dynamics 365","Dataverse","Power Platform","Dataverse plugins","Azure Functions","Azure Service Bus","Data migration","Copilot Studio"],
 "sameAs":[LINKEDIN, BLOG, "https://github.com/Krish8714", TOPMATE, "https://www.xrmtoolbox.com/plugins/Krish8714.DataverseHealthCheck/"]}) + '</script>'

FORM_TO = "https://api.web3forms.com/submit"
W3F_KEY = "29c33256-c746-4aca-9a4a-c3f7e54b9e65"
NAV = [("index.html", "Home"), ("services.html", "Services"), ("use-cases.html", "Use cases"), ("training.html", "Academy"), ("tools.html", "Free tools"),
       ("guides.html", "Guides"), ("about.html", "About")]



ICON = {
 "crm": '<path d="M4 6h16v12H4z"/><path d="M4 10h16M9 10v8"/>',
 "code": '<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/>',
 "cloud": '<path d="M7 18h10a4 4 0 0 0 .5-7.97A6 6 0 0 0 6.2 9.1 4.5 4.5 0 0 0 7 18z"/>',
 "data": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3"/>',
 "ops": '<path d="M5 7h9M5 12h14M5 17h9"/><circle cx="17" cy="7" r="2"/><circle cx="17" cy="17" r="2"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "pulse": '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5M3 17l9 5 9-5"/>',
 "ai": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18 15l.9 2.1L21 18l-2.1.9L18 21l-.9-2.1L15 18l2.1-.9z"/>',
}
TECH = [
 ("crm","Dynamics 365 and Power Platform","The core of every engagement.",["Dynamics 365 Customer Engagement","Dataverse data model and security","Model-driven apps and business process flows","Power Automate","Power Pages"]),
 ("code","Code and extensions","Business logic that holds up in production.",["C# plugins","Custom APIs","JavaScript and TypeScript on forms","Testing and performance tuning"]),
 ("cloud","Azure integration","Connecting Dataverse to other systems reliably.",["Azure Functions and Durable Functions","Service Bus and webhooks","Logic Apps","Managed identity and Key Vault"]),
 ("data","Data migration","Getting legacy data in, and keeping it right.",["SSIS with KingswaySoft","Azure Data Factory","SQL Server","High-volume parallel loads and reconciliation"]),
 ("layers","Data engineering","From raw sources to trusted, analytics-ready data.",["Microsoft Fabric and OneLake","Azure Databricks and Delta Lake","PySpark and Spark SQL","Medallion architecture (bronze, silver, gold)","Azure Data Factory and Fabric pipelines","Dataverse to Fabric Link"]),
 ("chart","Analytics and reporting","Numbers the business trusts, in one place.",["Power BI semantic models and DAX","Dashboards on Dataverse and the lakehouse","Row-level security","Paginated and operational reports"]),
 ("ai","AI and agents","AI on your data: grounded, secured and measured.",["Copilot Studio agents on Dataverse","Azure OpenAI and Azure AI Foundry","RAG with Azure AI Search","Agents that act through APIs, with human approval","Evaluation, guardrails and content safety"]),
 ("ops","ALM and delivery","Moving changes safely from dev to production.",["Solutions and environment strategy","Azure DevOps pipelines","Deploying packages across environments","Release checklists"]),
 ("pulse","Monitoring and operations","Seeing problems before users report them.",["Application Insights and Azure Monitor","Log Analytics and KQL","Alerts on failures and dead-letter queues","Run books and support handover"]),
]
def tech_grid():
    cards=[]
    for icon,title,line,items in TECH:
        lis="".join(f"<li>{i}</li>" for i in items)
        cards.append(f'''<div class="tech-card"><div class="tech-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[icon]}</svg></div>
<h3>{title}</h3><p>{line}</p><ul class="ticks">{lis}</ul></div>''')
    return '<div class="tech-grid">'+"".join(cards)+"</div>"
TECH_GRID = tech_grid()


CSS_V = hashlib.md5((ROOT / "assets/site.css").read_bytes() + (ROOT / "assets/site.js").read_bytes()).hexdigest()[:8]

def page(file, title, description, body, head_extra=""):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{label}</a>' for href, label in NAV
    )
    canonical = "https://datris.tech/" + ("" if file == "index.html" else file)
    full_title = "DATRIS Tech: CRM, Data and AI" if file == "index.html" else f"{title} | DATRIS Tech"
    brand_word = "LABS" if file == "training.html" else "TECH"
    robots = '<meta name="robots" content="noindex">\n' if file == "thanks.html" else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots}<title>{full_title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://datris.tech/assets/{"integration-handbook-cover.jpg?v=2" if file == "integration-handbook.html" else "og.png"}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="x-default" href="{canonical}">
{ORG_LD if file == "index.html" else ""}
{head_extra}
<link rel="icon" href="assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/site.css?v={CSS_V}">
<script>window.goatcounter = {{ path: function(p) {{ return 'datris.tech' + p; }} }};</script>
<script data-goatcounter="https://krish8714.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<header class="site-header"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="34" height="34"><span class="brand-text"><span class="brand-name"><b>DATRIS</b><span>{brand_word}</span></span><small class="brand-tag">Innovation meets people</small></span></a>
<nav class="nav">
{nav}
<a class="nav-cta" href="contact.html"{' aria-current="page"' if file == "contact.html" else ""}>Get in touch</a>
</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-footer"><div class="wrap footer-grid">
<div><a class="brand" href="index.html"><img src="assets/mark.svg" alt="" width="34" height="34"><span class="brand-text"><span class="brand-name"><b>DATRIS</b><span>{brand_word}</span></span><small class="brand-tag">Innovation meets people</small></span></a>
<p>CRM, Data and AI, built for real projects. A Microsoft-focused consulting firm for CRM, data engineering and AI, with DATRIS Labs as its training arm. Serving clients worldwide.</p></div>
<div><h4>Services</h4><a href="services.html">Solution design and reviews</a><a href="services.html">Plugins and integrations</a><a href="services.html">Data migration</a><a href="services.html#from-scratch">Data engineering</a><a href="services.html#from-scratch">AI development</a></div>
<div><h4>Company</h4><a href="about.html">About us</a><a href="about.html#mission">Mission and values</a><a href="use-cases.html">Use cases</a><a href="training.html">DATRIS Labs</a><a href="{BLOG}">Insights and series</a><a href="contact.html">Contact</a></div>
<div><h4>Contact</h4><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}">LinkedIn</a><span>Remote &middot; Serving clients worldwide</span><span>Based in India (UTC+5:30)</span></div>
</div><div class="wrap footer-base">&copy; 2026 DATRIS Tech. All rights reserved. &middot; <a href="privacy.html">Privacy policy</a></div></footer>
<script src="assets/site.js?v={CSS_V}" defer></script>
</body>
</html>
"""
    html = html.replace("<!--HANDBOOK-->", HANDBOOK.replace("__P__", {"index.html": "home", "training.html": "academy"}.get(file, "page")))
    (ROOT / file).write_text(html, encoding="utf-8")


CTA = f"""<section class="block"><div class="wrap">
<div class="cta"><div><h2>Let's talk about your project</h2>
<p>Tell us about your project or goal. We respond within one business day.</p></div>
<a class="btn" href="contact.html">Get in touch</a></div>
</div></section>"""


def arch_diagram():
    W, H = 780, 626
    NW, NH = 154, 58
    GEN = '<rect class="gi" x="{x}" y="{y}" width="32" height="32" rx="8"/><path d="M{a} {b}h16M{a} {c}h16M{a} {d}h10" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>'
    nodes = {
        "cs":  (60, 46, "copilot-studio", "Copilot Studio"),
        "oai": (283, 46, "azure-openai", "Azure OpenAI"),
        "aif": (506, 46, "ai-foundry", "AI Foundry"),
        "d365":(60, 186, "dynamics-365", "Dynamics 365"),
        "dv":  (283, 186, "dataverse", "Dataverse"),
        "pa":  (506, 186, "power-automate", "Power Automate"),
        "sb":  (50, 326, "service-bus", "Service Bus"),
        "fn":  (232, 326, "azure-functions", "Azure Functions"),
        "la":  (428, 326, "logic-apps", "Logic Apps"),
        "apim":(594, 326, "api-management", "API Management"),
        "adf": (28, 466, "data-factory", "Data Factory"),
        "lake":(198, 466, "storage", "ADLS Gen2"),
        "lh":  (368, 466, "fabric", "Lakehouse"),
        "pbi": (538, 466, "power-bi", "Power BI"),
    }
    WIDE = {"apim": 172}
    def c(k, side):
        x, y = nodes[k][0], nodes[k][1]
        NW = WIDE.get(k, 154)
        off = 0
        if side[-1] in "-+":
            off = -50 if side[-1] == "-" else 50
            side = side[:-1]
        return {"t": (x+NW/2+off, y), "b": (x+NW/2+off, y+NH), "l": (x, y+NH/2), "r": (x+NW, y+NH/2), "rb": (x+NW, y+NH-8)}[side]
    edges = [("cs","b","dv","t"),("oai","b","dv","t"),("aif","b","dv","t"),("aif","l","oai","r"),
             ("d365","r","dv","l"),("pa","l","dv","r"),
             ("dv","b-","sb","t"),("dv","b-","fn","t"),("sb","r","fn","l"),("dv","rb","la","t"),("apim","l","la","r"),
             ("dv","b+","lh","t"),("dv","b+","pbi","t"),
             ("adf","r","lake","l"),("lake","r","lh","l"),("lh","r","pbi","l")]
    out = [f'<svg class="arch" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Architecture: Copilot Studio and AI Foundry agents, with models from Azure OpenAI, grounded on Dataverse; Dynamics 365 and Power Automate on Dataverse; outbound integration from Dataverse through Service Bus to Azure Functions, and Logic Apps using the Dataverse connector; inbound partner calls through API Management to Logic Apps; ERP, partner APIs and the credit bureau outside; Dataverse to the lakehouse through Fabric Link and to Power BI live; Data Factory brings ERP, legacy and file data into ADLS Gen2; identity, Key Vault, monitoring, DevOps and Purview across every layer.">']
    bands = [(14,"AI & AGENTS"),(154,"CRM CORE"),(294,"INTEGRATION"),(434,"DATA ENGINEERING")]
    for y,label in bands:
        out.append(f'<rect x="2" y="{y}" width="{W-4}" height="124" rx="16" class="band"/>')
        out.append(f'<text x="18" y="{y+20}" class="band-t">{label}</text>')
    for a,sa,b,sb in edges:
        x1,y1 = c(a,sa); x2,y2 = c(b,sb)
        if sa == "rb":
            d = f"M{x1},{y1} C{x1+40},{y1} {x2},{y1+20} {x2},{y2}"
        elif sa == "b+":
            d = f"M{x1},{y1} L{x1},426 C{x1},450 {x2},442 {x2},{y2}"
        elif sa in ("b","t") and abs(x1-x2) > 2:
            my = (y1+y2)/2
            d = f"M{x1},{y1} C{x1},{my} {x2},{my} {x2},{y2}"
        else:
            d = f"M{x1},{y1} L{x2},{y2}"
        out.append(f'<g class="link" data-a="{a}" data-b="{b}"><path d="{d}" class="edge"/><path d="{d}" class="flow"/></g>')
    out.append('<text x="404" y="410" text-anchor="end" class="edge-t">Fabric Link</text><text x="540" y="438" class="edge-t">Direct (live)</text>'
               '<text x="440" y="406" class="edge-t ext">&#8644; ERP, partner APIs, credit bureau</text>'
               '<text x="34" y="547" class="edge-t ext">&#8593; ERP, legacy SQL, files</text>')
    out.append(f'<rect x="2" y="570" width="{W-4}" height="50" rx="14" class="band rail"/>'
               '<text x="18" y="590" class="band-t">ACROSS EVERY LAYER</text>'
               '<text x="18" y="610" class="rail-t">Entra ID &#183; Managed identity &#183; Key Vault &#183; Application Insights &#183; Azure DevOps &#183; Purview</text>')
    for k,(x,y,icon,label) in nodes.items():
        cls = "node core" if k == "dv" else "node"
        if icon == "fabric":
            ic = (f'<rect class="gi" x="{x+12}" y="{y+13}" width="32" height="32" rx="8"/>'
                  f'<g transform="translate({x+16},{y+17})" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{GEN_GLYPH["fabric"]}</g>')
        elif icon == "gen":
            ix, iy = x+12, y+13
            ic = GEN.format(x=ix, y=iy, a=ix+8, b=iy+10, c=iy+16, d=iy+22)
        else:
            ic = f'<image href="assets/tools/{icon}.svg" x="{x+12}" y="{y+13}" width="32" height="32"/>'
        out.append(f'<g class="{cls}" data-k="{k}"><rect x="{x}" y="{y}" width="{WIDE.get(k, NW)}" height="{NH}" rx="12"/>{ic}'
                   f'<text x="{x+52}" y="{y+35}">{label}</text></g>')
    out.append('</svg>')
    return "".join(out)

LOGOS_A = [("dynamics-365","Dynamics 365"),("d365-sales","D365 Sales"),("d365-customer-service","D365 Customer Service"),("dataverse","Dataverse"),
 ("power-apps","Power Apps"),("power-automate","Power Automate"),("power-pages","Power Pages"),("copilot-studio","Copilot Studio"),
 ("ai-builder","AI Builder")]
LOGOS_B = [("azure-functions","Azure Functions"),("service-bus","Service Bus"),("logic-apps","Logic Apps"),("api-management","API Management"),
 ("key-vault","Key Vault"),("managed-identity","Managed Identity"),("azure-devops","Azure DevOps"),("app-insights","Application Insights"),
 ("code:C# plugins",""),("code:JavaScript & TypeScript",""),("code:PCF controls","")]
LOGOS_C = [("databricks","Azure Databricks"),("data-factory","Azure Data Factory"),("storage","Data Lake Storage"),("gen:fabric:Microsoft Fabric",""),
 ("power-bi","Power BI"),("sql-database","Azure SQL"),("event-hubs","Event Hubs"),("code:Python & PySpark",""),("gen:delta:Delta Lake & Unity Catalog",""),
 ("azure-openai","Azure OpenAI"),("ai-foundry","Azure AI Foundry"),("agent-service","Foundry Agent Service"),("ai-search","Azure AI Search"),
 ("document-intelligence","Document Intelligence"),("content-safety","Content Safety"),("gen:agent:Semantic Kernel & LangGraph",""),("gen:agent:MCP servers","")]
GEN_GLYPH = {"fabric":'<path d="M4 7l8-4 8 4-8 4z"/><path d="M4 12l8 4 8-4M4 17l8 4 8-4"/>',
 "delta":'<path d="M12 4L3 20h18z"/><path d="M12 10v5"/>',
 "agent":'<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9.5 16h5"/>'}
def _tile(key, name):
    if key.startswith("code:"):
        label = key[5:]
        return f'<div class="logo-box"><span class="logo-gen"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M13.5 6l-3 12"/></svg></span><span>{label}</span></div>'
    if key.startswith("gen:"):
        _, g, label = key.split(":", 2)
        return f'<div class="logo-box"><span class="logo-gen"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{GEN_GLYPH[g]}</svg></span><span>{label}</span></div>'
    return f'<div class="logo-box"><img src="assets/tools/{key}.svg" alt="" width="40" height="40" loading="lazy"><span>{name}</span></div>'
def logo_marquee():
    def row(items, cls):
        tiles = "".join(_tile(k, n) for k, n in items)
        return f'<div class="marquee {cls}"><div class="marquee-track">{tiles}<div class="dup" aria-hidden="true" style="display:contents">{tiles}</div></div></div>'
    return '<div class="logo-wall" role="list" aria-label="Tools and services covered">' + row(LOGOS_A, "left") + row(LOGOS_B, "right") + row(LOGOS_C, "left slow") + '</div><p class="note" style="margin-top:14px">Product icons are trademarks of Microsoft, shown to indicate the technologies we work with.</p>'


# ---------------- Home ----------------
def svc_icon(k): return f'<div class="tech-icon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg></div>'
page("index.html", "Home",
     "DATRIS Tech: Dynamics 365, Power Platform, Azure integration, data migration, data engineering and AI. Consulting, training and AI pilots.",
     f"""<div class="book-bar"><div class="wrap">New book: <b>The Integration Handbook</b> &middot; Dynamics 365 + Azure, from zero &middot; <a href="https://krish8714.github.io/files/integration-handbook-sample-chapter-1.pdf" data-goatcounter-click="handbook-sample-datris-bar">Read Chapter 1 free</a> &middot; <a href="https://topmate.io/karthik.ithakota/2490645?utm_source=datris&amp;utm_medium=bar&amp;utm_campaign=handbook" data-goatcounter-click="handbook-buy-datris-bar">Get the book &rarr;</a></div></div>
<section class="hero"><div class="wrap">
<div class="hero-copy" aria-live="polite">
<p class="eyebrow" id="hc-eye">Microsoft Dynamics 365 &middot; Data &middot; AI</p>
<h1 id="hc-h1">Turn customer data into intelligent action</h1>
<p class="lead" id="hc-lead">DATRIS Tech connects Dynamics 365, Azure and AI so your customer data works harder: from CRM build and integration to a governed lakehouse and AI agents you can trust. We also train the teams who run them.</p>
<ul class="hc-links" id="hc-links" hidden></ul>
<p class="btn-row"><a class="btn" href="contact.html">Discuss your project</a> <a class="btn ghost" id="hc-b2" href="services.html">Explore services</a></p>
</div>
<div class="hero-visual">{arch_diagram()}<p class="hv-cap">How CRM, data engineering and AI connect. Hover a box to learn more, click it to see the matching program.</p></div>
</div></section>
<!--HANDBOOK-->

<section class="trust"><div class="wrap stats">
<div><b>3</b><span>practices: CRM, data engineering, AI</span></div>
<div><b>7</b><span>years delivering enterprise Dynamics 365</span></div>
<div><b>3</b><span>Microsoft certifications, two at Expert level</span></div>
<div><b>1</b><span>team from strategy to delivery to enablement</span></div>
</div><p class="trust-lead">A Microsoft-focused consulting firm, with DATRIS Labs as its training arm. <a href="about.html">About the company &rarr;</a></p></section>

<section class="block mission-band"><div class="wrap">
<p class="eyebrow">Our mission</p>
<p class="mission-quote">To help organisations turn the customer data they already own into trusted insight and intelligent action, on the Microsoft Cloud.</p>
<p><a href="about.html#mission">Our mission, vision and values &rarr;</a></p>
</div></section>

<section class="block logos-home"><div class="wrap">
<p class="eyebrow">Technology expertise</p>
<h2>Built on the Microsoft Cloud</h2>
<p class="section-intro">Deep, hands-on expertise across Dynamics 365, Power Platform, Azure, Microsoft Fabric and Azure AI.</p>
{logo_marquee()}
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">What we do</p>
<h2>Advise. Build. Enable.</h2>
<p class="section-intro">Three consulting practices on the Microsoft business stack, and an academy that makes the results last.</p>
<div class="grid two">
<div class="card svc">{svc_icon("crm")}<h3>Advisory and architecture</h3>
<p>Solution design, architecture reviews and health checks for Dynamics 365 and Power Platform: data model, security, ALM and the right mix of configuration and code.</p>
<a href="services.html">Advisory services &rarr;</a></div>
<div class="card svc">{svc_icon("code")}<h3>Implementation and integration</h3>
<p>Plugins, Custom APIs, Azure integration with Functions and Service Bus, and large-volume data migration, delivered to production standards.</p>
<a href="services.html">Delivery services &rarr;</a></div>
<div class="card svc">{svc_icon("data")}<h3>Data engineering and AI</h3>
<p>Lakehouse platforms on Microsoft Fabric and Azure Databricks, and AI agents grounded on your data, built end to end and safe to run.</p>
<a href="services.html#from-scratch">Data and AI services &rarr;</a></div>
<div class="card svc">{svc_icon("layers")}<h3>DATRIS Labs</h3>
<p>Separate, specialist programs in Dynamics 365, Power Platform, data migration, data engineering, analytics and AI, plus team enablement after every engagement.</p>
<a href="training.html">Explore the Academy &rarr;</a></div></div>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">From real projects</p>
<h2>Case studies</h2>
<p class="section-intro">Work from enterprise Dynamics 365 programs. Client names and figures stay confidential.</p>
<div class="grid two cases">
<div class="card case"><span class="case-tag">Data migration</span>
<h3>Moving a very large legacy CRM dataset into Dataverse</h3>
<p><b>Challenge:</b> A volume of legacy records too large to load sequentially in the cutover window, with complex transformation rules.</p>
<p><b>Approach:</b> SSIS packages split by entity and key range and run in parallel; C# inside SSIS for the transformations that standard components could not express; load order planned around lookups.</p>
<p><b>Delivery:</b> Packages promoted from one environment to the next with the same configuration, so every mock run tested exactly what would run at go-live.</p></div>
<div class="card case"><span class="case-tag">Platform build</span>
<h3>Business logic that holds up in production</h3>
<p><b>Challenge:</b> Business rules spread across forms, flows and code, making behaviour hard to predict and support.</p>
<p><b>Approach:</b> A clear rule for where logic lives, with C# plugins and Custom APIs for server-side rules, JavaScript only for the form experience, and Power Automate for long-running processes.</p>
<p><b>Delivery:</b> Solutions moved through environments with ALM discipline, with tracing and error handling so issues could be found quickly.</p></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Proof you can check</p>
<h2>Credentials and work in the open</h2>
<p class="section-intro">No borrowed logos or invented reviews. Everything here links to something you can verify.</p>
<div class="proof">
<a class="proof-card" href="{LINKEDIN}"><span class="proof-k">Microsoft Certified</span><h3>Power Platform Solution Architect Expert</h3><p>PL-600. Architecture, security, ALM and solution design across Dynamics 365 and Power Platform.</p></a>
<a class="proof-card" href="{LINKEDIN}"><span class="proof-k">Microsoft Certified &middot; New</span><h3>Agentic AI Business Solutions Architect Expert</h3><p>Designing business solutions where AI agents work alongside CRM, data and people.</p></a>
<a class="proof-card" href="{LINKEDIN}"><span class="proof-k">Microsoft Certified</span><h3>Power Platform Developer Associate</h3><p>PL-400. Plugins, Custom APIs, client scripting and integration.</p></a>
<a class="proof-card" href="tools.html"><span class="proof-k">Open source</span><h3>Listed in the XrmToolBox Tool Library</h3><p>Dataverse Health Check is published, reviewed and free for every Dynamics 365 team.</p></a>
<a class="proof-card" href="{BLOG}series/"><span class="proof-k">Published</span><h3>Long-form series, free to read</h3><p>A 12-part Dataverse Plugins series, a 7-part Azure Functions series, plus JavaScript, data migration and AI agents.</p></a>
<a class="proof-card" href="{LINKEDIN}"><span class="proof-k">Community</span><h3>2,000+ followers on LinkedIn</h3><p>Regular posts on Dynamics 365, integration, data and AI, discussed by practitioners in the comments.</p></a>
</div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Problems we solve</p>
<h2>Where teams usually call us</h2>
<p class="section-intro">Click a problem to see where the fix sits on the map.</p>
<div class="grid two problems">
<div class="card problem" data-light="dv,fn" data-cap="Slow plugins: keep the save fast in Dataverse and move heavy work to Azure Functions."><h3>"Our plugins are slow or run twice"</h3><p>We find the cause, fix the design, and add tracing so it doesn't come back.</p><button type="button" class="map-link">See it on the map &uarr;</button></div>
<div class="card problem" data-light="dv,sb,fn" data-cap="Dropped messages: Dataverse publishes to Service Bus, Azure Functions processes with retries and a dead-letter queue."><h3>"The integration drops messages"</h3><p>We rebuild it with Service Bus, retries and dead-letter handling, and add monitoring.</p><button type="button" class="map-link">See it on the map &uarr;</button></div>
<div class="card problem" data-light="adf,lake,dv" data-cap="Migration: legacy data staged and loaded into Dataverse at volume, with reconciliation before cutover."><h3>"Go-live is close and the migration isn't ready"</h3><p>Mapping, load order, parallel loads and reconciliation, planned for cutover weekend.</p><button type="button" class="map-link">See it on the map &uarr;</button></div>
<div class="card problem" data-light="cs,oai,aif,dv" data-cap="AI pilot: one agent grounded on Dataverse data, with security and measures agreed first."><h3>"We want AI, but don't know where to start"</h3><p>One small Copilot or agent pilot on your Dataverse data, with security and measures agreed first.</p><button type="button" class="map-link">See it on the map &uarr;</button></div>
</div>
</div></section>

<section class="block soft" id="playground"><div class="wrap">
<p class="eyebrow">Try it yourself</p>
<h2>Take the credit bureau down</h2>
<p class="section-intro">Send loans from Dynamics 365 to a credit bureau, then switch the bureau off. With a Service Bus queue, every loan waits, retries and is recovered. With a direct webhook, watch what happens.</p>
<div class="pg" data-mode="sb">
<div class="pg-controls">
<div class="pg-seg" role="group" aria-label="Integration path"><button type="button" class="on" data-mode="sb">Service Bus queue</button><button type="button" data-mode="wh">Direct webhook</button></div>
<button type="button" class="pg-bureau up" aria-pressed="false">Credit bureau: <b>Up</b></button>
<button type="button" class="btn pg-send">Send 5 loans</button>
<button type="button" class="btn ghost pg-resub" hidden>Resubmit dead letters</button>
</div>
<div class="pg-track">
<div class="pg-st"><h4>Dynamics 365</h4><div class="pg-box" data-st="dv"></div></div>
<div class="pg-st pg-sb"><h4>Service Bus queue</h4><div class="pg-box" data-st="q"></div><h5>Dead-letter queue</h5><div class="pg-box dlq" data-st="dlq"></div></div>
<div class="pg-st"><h4>Azure Function</h4><div class="pg-box" data-st="fn"></div></div>
<div class="pg-st"><h4>Credit bureau <span class="pg-light"></span></h4><div class="pg-box" data-st="ok"></div></div>
</div>
<div class="pg-stats"><div><b data-c="ok">0</b><span>checked</span></div><div><b data-c="retry">0</b><span>retries</span></div><div><b data-c="dlq">0</b><span>dead-lettered (safe)</span></div><div class="lost"><b data-c="lost">0</b><span>lost, with no error</span></div></div>
<p class="pg-log" aria-live="polite">Press <b>Send 5 loans</b>, then take the bureau down.</p>
</div>
<p class="note" style="margin-top:14px">A small browser simulation. <a href="https://krish8714.github.io/playground/">Open the full Integration Playground &rarr;</a> &middot; <a href="training.html#dl-301">Learn to build it in DL-301 &rarr;</a></p>
</div></section>

<section class="block"><div class="wrap">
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
<div class="tool-band">
<img src="assets/health-check-icon.png" alt="" width="72" height="72">
<div><p class="eyebrow">Free tool</p>
<h2>Dataverse Health Check</h2>
<p>A free, read-only tool in the XrmToolBox Tool Library that scores your environment in one click: plugin steps that run on every save, synchronous calls to external systems, broken or missing alternate keys, and unmanaged changes in production.</p>
<p class="btn-row"><a class="btn" href="tools.html">See how it works</a> <a class="btn ghost" href="https://github.com/Krish8714/dataverse-health-check/releases/latest">Download</a></p></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Insights</p>
<h2>Learn from our free series</h2>
<p class="section-intro">Long-form guides written from real Dynamics 365 projects.</p>
<div class="grid two">
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>Dataverse Plugins, Built for Production</h3><p>From your first plugin to Custom APIs and AI agents.</p></a>
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>Azure Functions with Dynamics 365</h3><p>Webhooks, Service Bus, Durable Functions and security.</p></a>
<a class="card insight" href="{BLOG}series/"><span>Series</span><h3>CRM Data Migration</h3><p>From the first meeting to go-live weekend.</p></a>
<a class="card insight" href="{BLOG}posts/data-engineering-for-crm/01-one-server-hdfs-data-lake/"><span>New series</span><h3>Data Engineering for CRM People</h3><p>From Dataverse to the lakehouse. Part 1: HDFS and the data lake.</p></a>
</div>
</div></section>

{CTA}""")

# ---------------- Services ----------------
page("services.html", "Services",
     "Dynamics 365 and Power Platform consulting, plus data engineering and AI built from scratch: lakehouses, pipelines, Power BI, AI agents and Azure OpenAI apps.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Services</p>
<h1>Dynamics 365, data engineering and AI, from design to production</h1>
<p class="lead">Remote engagements, sized to what you need: a one-off review, hands-on help with a build, or a data or AI platform built from scratch.</p>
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

<div class="card"><h3>Copilot and AI agents for Dynamics 365</h3>
<p>Practical AI on top of Dynamics 365, starting small and safe.</p>
<ul><li>Copilot Studio agents grounded on your Dataverse data</li><li>Azure OpenAI with retrieval over CRM records and documents</li><li>Agents that act through Custom APIs, with approval steps</li><li>Pilots and proofs of concept with clear success measures</li></ul></div>

<div class="card"><h3>ALM and deployment</h3>
<p>Getting changes from development to production safely.</p>
<ul><li>Solutions, environments and pipelines in Azure DevOps</li><li>Deployment of solutions and migration packages</li><li>Release checklists</li></ul></div>
</div>

<h2 style="margin-top:64px" id="from-scratch">Data engineering and AI, built from scratch</h2>
<p class="section-intro">No platform yet? We design and build one end to end, then hand it over with documentation and training so your team can run it.</p>
<div class="grid two">
<div class="card accent"><h3>Data engineering platform</h3>
<p>From scattered sources to trusted numbers the business can use.</p>
<ul><li>Source assessment: CRM, ERP, databases, files and APIs, and the questions the data must answer</li>
<li>Lakehouse on Microsoft Fabric or Azure Databricks, with bronze, silver and gold layers on Delta tables</li>
<li>Ingestion pipelines in Data Factory or Fabric, incremental loads, and Dataverse through Fabric Link</li>
<li>Transformations in PySpark and SQL, with data quality checks at every layer</li>
<li>Power BI semantic models and dashboards on governed data</li>
<li>Access control, cataloguing, monitoring and CI/CD for pipelines</li></ul></div>

<div class="card accent"><h3>AI development</h3>
<p>AI that solves a named business problem and is safe on your data.</p>
<ul><li>Use-case selection: business value, data readiness and risk, before any build</li>
<li>Agents in Copilot Studio and Azure AI Foundry, grounded on your data (RAG)</li>
<li>Azure OpenAI apps: document extraction, summarisation, classification and search</li>
<li>Agents that take actions through APIs, with human approval where it matters</li>
<li>Evaluation sets, guardrails, content safety and cost tracking</li>
<li>Deployment, monitoring and ALM, like any other production system</li></ul></div>
</div>
<ol class="steps" style="margin-top:24px">
<li><b>Discover</b>Goals, sources, users and constraints. A short written scope.</li>
<li><b>Design</b>Architecture, security and cost estimate, agreed before the build.</li>
<li><b>Build</b>Delivered in short sprints, with a working demo at the end of each.</li>
<li><b>Hand over</b>Documentation, knowledge transfer and optional support.</li>
</ol>
<h2 style="margin-top:56px">Technology we work with</h2>
<p class="section-intro">The platforms and tools behind each service above, from CRM to data to AI.</p>
{TECH_GRID}
<p class="note" style="margin-top:24px">Engagements are remote. Share projects in general terms first; no client documents or code until we agree how to work together.</p>
</div></section>

{CTA}""")



# ---------------- Milestone roadmaps ----------------
def ms(num, title, when, modules, outcome, career):
    mods = "".join('<li><b>' + m[0] + '</b><span>' + m[1] + '</span></li>' for m in modules)
    return ('<div class="ms"><div class="ms-dot">' + num + '</div><div class="ms-body">'
            '<div class="ms-head"><span class="ms-kicker">Milestone ' + num + '</span><span class="ms-when">' + when + '</span></div>'
            '<h3>' + title + '</h3><ul class="ms-mods">' + mods + '</ul>'
            '<div class="ms-out"><div class="ms-outcome"><span>You can now</span>' + outcome + '</div>'
            '<div class="ms-career"><span>Career step unlocked</span>' + career + '</div></div></div></div>')

RM_101 = "".join([
 ms("1","Dataverse foundations","Weeks 1–3 · Sessions 1–6",[
   ("Module 1 · Dataverse and the data model","Tables, columns, relationships, choices, the sample lending project"),
   ("Module 2 · Security","Business units, teams, security roles, field security"),
   ("Module 3 · Model-driven apps","Forms, views, FetchXML, business rules, business process flows")],
   "Design, build and secure a model-driven app from a business requirement.",
   "LinkedIn profile makeover: headline, About, skills and your first project post."),
 ms("2","Developer core","Weeks 4–7 · Sessions 7–13",[
   ("Module 4 · Client-side development","JavaScript and TypeScript on forms, ribbons, debugging, an intro to PCF"),
   ("Module 5 · C# plugins","Pipeline, stages, Target and images, loops and depth"),
   ("Module 6 · Custom APIs and quality","Custom APIs, error handling, tracing, unit tests")],
   "Write plugins and form scripts that hold up in production.",
   "Resume rebuilt around the lending project; start applying to Dynamics 365 developer roles."),
 ms("3","Power Platform, integration and AI","Weeks 8–9 · Sessions 14–17",[
   ("Module 7 · Power Platform","Power Automate cloud flows, canvas apps, Power Pages basics"),
   ("Module 8 · AI","Copilot Studio: your first agent on Dataverse data"),
   ("Module 9 · Integration and ALM","Dataverse Web API, Azure Functions and Service Bus basics, solutions and Azure DevOps pipelines")],
   "Connect Dynamics 365 to Azure and ship changes the ALM way.",
   "Interview practice with the question bank from our Interview Prep series, topic by topic."),
 ms("4","Capstone and job readiness","Week 10 · Sessions 18–20",[
   ("Module 10 · Capstone","Build and present the lending solution end to end"),
   ("Module 11 · Your project story","Explain the design, trade-offs and production issues like a working developer"),
   ("Module 12 · Mock interviews","A technical round and a project round, with written feedback")],
   "Present a complete Dynamics 365 solution and defend your choices.",
   "Interview-ready: mock interviews done, certificate issued, LinkedIn recommendation from your trainer."),
])
RM_301 = "".join([
 ms("1","Dataverse extensibility in depth","Weeks 1–2 · Sessions 1–4",[
   ("Module 1 · Web API at scale","Batching, CreateMultiple and UpsertMultiple, service protection limits"),
   ("Module 2 · Plugins and Custom APIs for scale","Idempotency, security context, transactions"),
   ("Module 3 · Where logic belongs","Configuration, flows, plugins or Azure, and change tracking with alternate keys")],
   "Make and justify platform-level design decisions.",
   "LinkedIn repositioning: from developer to integration lead."),
 ms("2","Outbound integration","Weeks 3–4 · Sessions 5–8",[
   ("Module 4 · Event-driven Dataverse","Webhooks vs Service Bus, message design"),
   ("Module 5 · Azure Functions and Durable Functions","Heavy and long-running workloads"),
   ("Module 6 · Failure by design","Retries, dead-letter queues, duplicates and replay")],
   "Move work out of Dataverse to Azure without losing a message.",
   "Architecture portfolio: an outbound diagram you can walk through in interviews."),
 ms("3","Inbound integration and security","Weeks 5–6 · Sessions 9–12",[
   ("Module 7 · Inbound APIs","HTTP-triggered Functions, upsert by alternate key, API Management as the partner front door: products, subscription keys, rate limits, request validation"),
   ("Module 8 · Scheduled sync","Timer triggers, delta tokens, Logic Apps for connector-heavy jobs (SFTP, ERP, email), and when to pick Power Automate, Logic Apps or Functions"),
   ("Module 9 · No secrets","Managed identity (including API Management and Logic Apps), Key Vault, Send-only keys, least-privilege app users")],
   "Build inbound and outbound paths that are secure and auditable.",
   "Resume rewritten for senior developer and integration lead roles."),
 ms("4","Operations and capstone","Weeks 7–8 · Sessions 13–16",[
   ("Module 10 · Monitoring","Application Insights, API Management analytics, Logic Apps run history, correlation from Dataverse to Azure, alerts"),
   ("Module 11 · ALM for integrations","One Azure DevOps pipeline for solutions and Functions"),
   ("Module 12 · Capstone and mock interview","An integration hub end to end (API Management in front, Functions, Service Bus and a Logic App), then an integration design round")],
   "Own integrations from design to monitoring in production.",
   "Interview-ready for senior and lead roles: mock interview done, certificate issued, trainer recommendation."),
])
RM_201 = "".join([
 ms("1","Platform and Dataverse","Weeks 1–2 · Sessions 1–4",[
   ("Module 1 · The Power Platform map","Power Apps, Power Automate, Power Pages, Copilot Studio, Dataverse, licensing basics"),
   ("Module 2 · Requirements to data model","Tables, relationships, choices from a one-page brief"),
   ("Module 3 · Security and model-driven apps","Roles, teams, business units, forms, views, business process flows, business rules")],
   "Turn a business requirement into a secure model-driven app.",
   "LinkedIn headline and About as a Power Platform consultant."),
 ms("2","Automation","Weeks 3–4 · Sessions 5–8",[
   ("Module 4 · Power Automate essentials","Triggers, filter rows, conditions, approvals, error handling"),
   ("Module 5 · Flow patterns","Child flows, connection references, environment variables, and when a flow should become a Logic App"),
   ("Module 6 · RPA and AI Builder","Desktop flows and reading documents with AI Builder")],
   "Build flows that survive production: filtered, approved, retried and logged.",
   "First portfolio post: a flow you built and the problem it solved."),
 ms("3","Apps, portals and agents","Weeks 5–6 · Sessions 9–12",[
   ("Module 7 · Canvas apps","Screens, galleries, forms and Power Fx for field staff"),
   ("Module 8 · Power Pages","Sites, table permissions, web roles, a customer portal"),
   ("Module 9 · Copilot Studio","Knowledge, generative answers, actions, authentication, publishing to Teams")],
   "Deliver apps, a secure portal and an agent people actually use.",
   "Resume rewritten for Power Platform consultant roles."),
 ms("4","Delivery and capstone","Weeks 7–8 · Sessions 13–16",[
   ("Module 10 · ALM for consultants","Managed solutions, Power Platform pipelines, deployment settings"),
   ("Module 11 · Governance","DLP policies, Managed Environments, CoE Starter Kit basics"),
   ("Module 12 · Capstone and mock interviews","Present the full solution, then functional and scenario rounds")],
   "Run a Power Platform delivery from requirement to production.",
   "Interview-ready: mock interviews done, PL-200 plan, certificate issued, trainer recommendation."),
])
RM_211 = "".join([
 ms("1","Strategy and SQL","Weeks 1–2 · Sessions 1–4",[
   ("Module 1 · Migration strategy","Scope, what not to migrate, data owners, cutover types"),
   ("Module 2 · SQL for CRM people","Joins, GROUP BY, duplicates and data profiling"),
   ("Module 3 · Mapping and load order","Option sets, lookups, owners, statuses, alternate keys, staging design")],
   "Plan a migration and prove the data is understood before loading anything.",
   "LinkedIn post: your mapping approach, with a sample sheet."),
 ms("2","Loading at volume","Weeks 3–4 · Sessions 5–8",[
   ("Module 4 · SSIS with KingswaySoft","Upsert, lookups, error outputs, parallel loads, bypassing plugins"),
   ("Module 5 · Azure Data Factory","Copy into Dataverse, upsert, parameters; compare time and cost"),
   ("Module 6 · Code for special cases","CreateMultiple, ownership, statuses, notes and attachments")],
   "Load high volumes into Dataverse with SSIS, ADF or code, and pick the right tool.",
   "Resume line with real volumes and timings from your labs."),
 ms("3","Quality, cutover and capstone","Weeks 5–6 · Sessions 9–12",[
   ("Module 7 · Errors and reruns","Error tables, retries, idempotent reloads, delta loads"),
   ("Module 8 · Reconciliation and cutover","Counts, sums, sampling, sign-off, a timed run book, rollback"),
   ("Module 9 · Capstone","Migrate the LoanHub Legacy database end to end, then a scenario interview round")],
   "Run a migration from plan to sign-off.",
   "Interview-ready for migration-heavy roles: certificate issued."),
])
def roadmaps():
    return ('<div class="rm-tabs" role="tablist"><button type="button" class="on" data-rm="rm101">DL-101 · CE Developer</button>'
            '<button type="button" data-rm="rm201">DL-201 · Power Platform</button>'
            '<button type="button" data-rm="rm211">DL-211 · Data Migration</button>'
            '<button type="button" data-rm="rm301">DL-301 · Advanced Integration</button></div>'
            '<div class="rm" id="rm101">' + RM_101 + '<div class="rm-end">Interview-ready</div></div>'
            '<div class="rm" id="rm201" hidden>' + RM_201 + '<div class="rm-end">Consultant-ready</div></div>'
            '<div class="rm" id="rm211" hidden>' + RM_211 + '<div class="rm-end">Migration-ready</div></div>'
            '<div class="rm" id="rm301" hidden>' + RM_301 + '<div class="rm-end">Lead-ready</div></div>'
            '<script>document.querySelectorAll(".rm-tabs button").forEach(function(b){b.addEventListener("click",function(){'
            'document.querySelectorAll(".rm-tabs button").forEach(function(x){x.classList.remove("on")});b.classList.add("on");'
            'document.querySelectorAll(".rm").forEach(function(r){r.hidden=(r.id!==b.dataset.rm)});});});</script>')

# ---------------- Training ----------------
TOOLS = [
 ("crm","Dataverse"),("crm","Model-driven apps"),("ops","Power Automate"),("crm","Canvas apps"),
 ("crm","Power Pages"),("ai","Copilot Studio"),("code","C# plugins"),("code","Custom APIs"),
 ("code","JavaScript & TypeScript"),("code","PCF controls"),("cloud","Dataverse Web API"),("cloud","Azure Functions"),
 ("cloud","Service Bus"),("cloud","Key Vault"),("data","Azure Data Factory"),("ops","Azure DevOps ALM"),
]
def tool_tiles():
    return '<div class="tool-grid">' + "".join(
        f'<div class="tool">{svc_icon(k) if k!="ai" else svc_icon(k).replace("tech-icon","tech-icon ai-icon")}<span>{n}</span></div>' for k,n in TOOLS) + '</div>'

def phase(n, title, weeks, items, open_=False):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<details class="phase"{" open" if open_ else ""}><summary><span class="ph-n">{n}</span><span class="ph-t">{title}</span><span class="ph-w">{weeks}</span></summary><ul class="ticks">{lis}</ul></details>'

CRM_PHASES = "".join([
 phase("1","Dataverse foundations","Sessions 1–4",["What a CRM project looks like, and the sample lending project","Tables, columns, relationships and choices","Security roles, business units and teams","Model-driven apps, forms, views and FetchXML"], True),
 phase("2","Client-side development","Sessions 5–7",["JavaScript on forms: events, validation, ribbons","TypeScript setup and debugging in the browser","An introduction to PCF controls"]),
 phase("3","Server-side development","Sessions 8–11",["C# plugins: pipeline, stages, Target and images","Custom workflow activities and Custom APIs","Error handling, tracing and performance","Unit testing plugins"]),
 phase("4","Power Platform and AI","Sessions 12–14",["Power Automate cloud flows for real processes","Canvas apps and Power Pages basics","Copilot Studio: your first agent on Dataverse data"]),
 phase("5","Integration and ALM","Sessions 15–17",["Dataverse Web API from code and Postman","Azure basics: Functions and Service Bus with Dataverse","Solutions, environments and Azure DevOps pipelines"]),
 phase("6","Capstone and interviews","Sessions 18–20",["Build and present the lending project end to end","Your project story for interviews","Mock technical and project-round interviews with feedback"]),
])
ARCH_PHASES = "".join([
 phase("1","Dataverse extensibility in depth","Sessions 1–3",["Web API patterns, batching and throttling","Plugins and Custom APIs designed for scale","Where logic belongs: config, flows, plugins or Azure"], True),
 phase("2","Azure integration","Sessions 4–7",["Webhooks and Service Bus from Dataverse","Azure Functions and Durable Functions","Retries, dead-letter queues and idempotency","Managed identity and Key Vault"]),
 phase("3","Data and delivery","Sessions 8–12",["Data migration with Azure Data Factory","ALM with Azure DevOps across environments","Monitoring with Application Insights","AI agents on Dataverse: security and approvals"]),
 phase("4","Architect coaching","Sessions 13–16",["Solution design walkthroughs","Your architect project story","Resume and LinkedIn review","Mock Solution Architect interview"]),
])

page("training.html", "Dynamics 365 CRM, Power Platform and Azure Training (Online)",
     "Live online Dynamics CRM training (Dynamics 365 CE), Power Platform and Azure training from Hyderabad, India: plugins, Dataverse, Azure Functions, Copilot Studio and data migration, built on one real project. Free guidance call.",
     f"""<div class="announce"><div class="wrap">Next Dynamics 365 CE Developer batch: <b>March 2027</b> &middot; Weekends, IST &middot; International learners welcome (USD fees, your time zone) &middot; <a href="contact.html">Book a free guidance call &rarr;</a></div></div>
<section class="page-head"><div class="wrap">
<p class="eyebrow">Dynamics CRM training &middot; DATRIS Labs, the training arm of DATRIS Tech</p>
<h1>Dynamics 365 CRM, Power Platform and Azure training, taught the way real projects work</h1>
<p class="lead">Separate programs for each discipline, from Dynamics 365 to data engineering and AI, taught by consultants who deliver this work. Each is built around one realistic lending project. You build every piece yourself, break it on purpose, fix it, and learn to explain it in an interview.</p>
<p class="btn-row"><a class="btn" href="contact.html">Book a free guidance call</a> <a class="btn ghost" href="#programs">Compare programs</a></p>
</div></section>
<!--HANDBOOK-->

<section class="block"><div class="wrap">
<div class="highlights">
<div><b>Live</b><span>Every session is taught live, not pre-recorded videos</span></div>
<div><b>Hands-on</b><span>You build in your own Power Platform environment</span></div>
<div><b>1 project</b><span>One realistic lending project from start to finish</span></div>
<div><b>Interview prep</b><span>Project story and mock interviews included</span></div>
</div>
</div></section>

<section class="block soft" id="programs"><div class="wrap">
<p class="eyebrow">Programs</p>
<h2>Choose your program</h2>
<div class="grid two">
<div class="card accent" id="dl-101"><p class="prog-code">DL-101</p><h3>Dynamics 365 CE Developer Program</h3>
<p>For developers with 0 to 3 years</p>
<p class="price">Fee on request</p>
<ul><li>Dataverse, security, model-driven apps, FetchXML</li><li>JavaScript, TypeScript and an intro to PCF</li><li>C# plugins, custom workflow activities, Custom APIs</li><li>Power Automate, canvas apps, Power Pages, Copilot Studio</li><li>Web API, Azure basics, ALM, then a capstone project and mock interviews</li></ul>
<p class="note">4 milestones · 12 modules · 20 live sessions · Next batch planned for March 2027. <a href="#roadmap">See the roadmap &rarr;</a></p>
<p class="btn-row" style="margin-top:16px"><a class="btn" href="contact.html">Reserve a seat</a></p></div>
<div class="card accent" id="dl-301"><p class="prog-code">DL-301</p><h3>Dynamics 365 Advanced Integration Program</h3>
<p>For CRM developers with 3+ years moving to senior and lead roles</p>
<p class="price">Fee on request</p>
<ul><li>Web API at scale, plugins and Custom APIs built for volume</li><li>Outbound: Service Bus, Azure Functions, Durable Functions</li><li>Inbound: partner APIs behind API Management, scheduled sync with Logic Apps</li><li>Retries, dead-letter queues, managed identity and Key Vault</li><li>Monitoring, Azure DevOps ALM, capstone and a mock design interview</li></ul>
<p class="note">4 milestones · 12 modules · 16 live sessions. <a href="#roadmap">See the roadmap &rarr;</a></p>
<p class="btn-row" style="margin-top:16px"><a class="btn" href="contact.html">Discuss the program</a></p></div>
<div class="card accent" id="dl-201"><p class="prog-code">DL-201</p><h3>Power Platform and Copilot Studio Program</h3>
<p>For functional consultants, business analysts and makers</p>
<p class="price">Fee on request</p>
<ul><li>Power Platform map, Dataverse data model and security</li><li>Model-driven apps, business process flows and business rules</li><li>Power Automate: approvals, error handling, child flows, AI Builder</li><li>Canvas apps, Power Pages portals and Copilot Studio agents</li><li>ALM with pipelines, governance and DLP, then a capstone and mock interviews</li></ul>
<p class="note">4 milestones · 12 modules · 16 live sessions · PL-200 aligned. <a href="#roadmap">See the roadmap &rarr;</a></p>
<p class="btn-row" style="margin-top:16px"><a class="btn" href="contact.html">Reserve a seat</a></p></div>
<div class="card accent" id="dl-211"><p class="prog-code">DL-211</p><h3>CRM Data Migration Program</h3>
<p>For CRM, SQL and ETL developers joining migration projects</p>
<p class="price">Fee on request</p>
<ul><li>Migration strategy, scope and what to leave behind</li><li>SQL profiling, mapping, load order and staging design</li><li>SSIS with KingswaySoft and Azure Data Factory, parallel loads at volume</li><li>Code for special cases: ownership, statuses, notes and attachments</li><li>Error handling, reconciliation, a timed cutover and a full capstone</li></ul>
<p class="note">3 milestones · 9 modules · 12 live sessions · Built on a large legacy dataset. <a href="#roadmap">See the roadmap &rarr;</a></p>
<p class="btn-row" style="margin-top:16px"><a class="btn" href="contact.html">Reserve a seat</a></p></div>
</div>
<h3 style="margin-top:48px">Coming in 2027</h3>
<div class="grid two more-progs">
<div class="card" id="dl-221"><p class="prog-code">DL-221 <span class="soon">Coming</span></p><h3>Data Engineering Program</h3><p>Fabric and Databricks lakehouse: SQL, Python, PySpark, Delta Lake, Unity Catalog, Lakeflow, ADF and CI/CD.</p><p class="note">12 weeks · 24 sessions · DP-700 aligned</p><p class="note"><a href="{BLOG}posts/data-engineering-for-crm/01-one-server-hdfs-data-lake/">Start free: Data Engineering for CRM People, Part 1 &rarr;</a></p></div>
<div class="card" id="dl-311"><p class="prog-code">DL-311 <span class="soon">Coming</span></p><h3>Power BI and Fabric Analytics Program</h3><p>Power Query, star schemas, DAX, row-level security, Direct Lake and enterprise BI on Fabric.</p><p class="note">8 weeks · 16 sessions · PL-300 and DP-600 aligned</p></div>
<div class="card" id="dl-321"><p class="prog-code">DL-321 <span class="soon">Coming</span></p><h3>AI Development Program</h3><p>Azure OpenAI and AI Foundry, RAG with Azure AI Search, agents with tools and MCP, evaluation, guardrails and LLMOps.</p><p class="note">12 weeks · 24 sessions · AI-103 aligned</p></div>
<div class="card" id="dl-401"><p class="prog-code">DL-401 <span class="soon">Coming</span></p><h3>CRM + Data + AI Architect Program</h3><p>Design Dynamics 365, Azure integration (Functions, Service Bus, Logic Apps, API Management), a lakehouse and AI agents as one platform, and defend it in architect interviews.</p><p class="note">12 weeks · 24 sessions · AB-100 aligned</p></div>
</div>
<p class="note" style="margin-top:16px">These programs open during 2027. <a href="contact.html">Ask to be told when they open &rarr;</a></p>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Tools and technologies</p>
<h2>What you will work with</h2>
<p class="section-intro">Everything you touch across the programs is what CRM, data and AI projects use today.</p>
{logo_marquee()}
</div></section>

<section class="block" id="finder-sec"><div class="wrap">
<div class="finder-wrap">
<div><p class="eyebrow">Program finder</p><h2>Find the right program in 30 seconds</h2>
<p class="section-intro">Three questions. We match you to a program by your background, experience and career goal, with the format, certification path and a next step.</p>
<form id="finder" class="finder" onsubmit="return false">
<fieldset><legend><span class="q-num">1</span> Your current background</legend>
<label><input type="radio" name="bg" value="crm"><span>Dynamics 365 / Power Platform</span></label>
<label><input type="radio" name="bg" value="dev"><span>Software development (.NET, Java, web)</span></label>
<label><input type="radio" name="bg" value="data"><span>Data, SQL or BI</span></label>
<label><input type="radio" name="bg" value="func"><span>Business analyst / functional</span></label>
<label><input type="radio" name="bg" value="new"><span>New to tech or switching careers</span></label>
</fieldset>
<fieldset><legend><span class="q-num">2</span> Years of professional experience</legend>
<label><input type="radio" name="exp" value="0-2"><span>0–2</span></label>
<label><input type="radio" name="exp" value="3-5"><span>3–5</span></label>
<label><input type="radio" name="exp" value="6-9"><span>6–9</span></label>
<label><input type="radio" name="exp" value="10+"><span>10+</span></label>
</fieldset>
<fieldset><legend><span class="q-num">3</span> Your main career goal</legend>
<label><input type="radio" name="goal" value="crmdev"><span>Become a Dynamics 365 developer</span></label>
<label><input type="radio" name="goal" value="lowcode"><span>Deliver with low code and Copilot</span></label>
<label><input type="radio" name="goal" value="integration"><span>Master Azure integration</span></label>
<label><input type="radio" name="goal" value="migration"><span>Lead data migration</span></label>
<label><input type="radio" name="goal" value="de"><span>Move into data engineering</span></label>
<label><input type="radio" name="goal" value="bi"><span>Analytics and Power BI</span></label>
<label><input type="radio" name="goal" value="ai"><span>Build AI apps and agents</span></label>
<label><input type="radio" name="goal" value="architect"><span>Become a solution architect</span></label>
</fieldset>
<p class="note">All programs are live online, with recordings. Sessions run in India time (IST); international learners can ask for a time slot that suits their country, and USD pricing.</p>
</form></div>
<div class="finder-result card" id="finder-result" hidden></div>
</div>
</div></section>

<section class="block soft" id="roadmap"><div class="wrap">
<p class="eyebrow">Roadmap</p>
<h2>Modules, milestones and your career, step by step</h2>
<p class="section-intro">Each program is split into milestones. Finish a milestone and you can do something new at work, and a career step opens up: LinkedIn, resume, interview practice, and finally mock interviews.</p>
{roadmaps()}
</div></section>

<section class="block"><div class="wrap">
<div class="split">
<div>
<p class="eyebrow">How every session works</p>
<h2>Designed for real work, not demos</h2>
<ul class="ticks big">
<li><b>Design first:</b> the business problem and why one approach beats another</li>
<li><b>You build it:</b> hands-on in your own environment, not watching a screen</li>
<li><b>Day-2 problems:</b> what breaks in production and how to find the cause</li>
<li><b>Using AI:</b> where AI helps with the topic, and where it gets it wrong</li>
<li><b>Interview practice:</b> the questions real panels ask, answered out loud</li>
</ul></div>
<div>
<p class="eyebrow">Certificate</p>
<h2>Finish with a certificate</h2>
<p class="section-intro" style="margin-bottom:16px">Complete the program and the capstone to receive a DATRIS Labs certificate you can add to LinkedIn.</p>
<img class="cert" src="assets/certificate-sample.jpg" alt="Sample DATRIS Labs certificate of completion" width="900" height="636">
</div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<div class="grid two">
<div class="card"><h3>Who should join</h3>
<ul class="ticks"><li>Developers with 0 to 3 years who want a Dynamics 365 CRM job</li><li>.NET or web developers moving into Dynamics 365</li><li>Functional consultants who want to add technical skills</li><li>CRM developers with 3+ years moving to senior and lead roles</li></ul></div>
<div class="card"><h3>Know your mentor</h3>
<p>Karthik Ithakota is a Microsoft Certified Agentic AI Business Solutions Architect Expert, Power Platform Solution Architect Expert and Power Platform Developer Associate with 7 years on Dynamics 365 Customer Engagement projects: plugins, Azure integrations and large data migrations.</p>
<p><a href="about.html">Read more about Karthik &rarr;</a></p></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">FAQs</p>
<h2>Questions people ask</h2>
<div class="faq">
<details><summary>Do I need prior Dynamics 365 experience?</summary><p>No for the CE Developer Program; basic programming (C# or JavaScript) helps. The Advanced Integration Program expects real project experience.</p></details>
<details><summary>When are the sessions?</summary><p>Live online on weekends, in India time (IST). Exact times are agreed with each batch or 1:1 learner.</p></details>
<details><summary>What do I need to practise?</summary><p>A laptop and a work or school account for a free Power Apps Developer environment. We help you set it up in the first session. Azure topics use the Azure free tier where possible.</p></details>
<details><summary>What is the fee, and can I pay in parts?</summary><p>The fee depends on the program and format; ask for a quote. Payment can be split: 50% to confirm your seat, 50% midway.</p></details>
<details><summary>Do you guarantee a job?</summary><p>No. We prepare you with a real project, a clear project story and mock interviews, which is what interview panels test.</p></details>
<details><summary>Can international learners join?</summary><p>Yes. Learners outside India get fees in US dollars, and we schedule live sessions for your time zone: early mornings IST suit Australia and the US West Coast, evenings IST suit the UK, Europe and the US East Coast. 1:1 programs are available for any time zone.</p></details>
</div>
</div></section>

<section class="block"><div class="wrap">
<div class="cta"><div><h2>Not sure which program fits?</h2>
<p>Book a free 20-minute guidance call. Tell us your background and goal, and we will suggest the right path.</p></div>
<a class="btn" href="contact.html">Book a free guidance call</a></div>
</div></section>""", head_extra=open(ROOT / "training_ld.html", encoding="utf-8").read())

# ---------------- About ----------------
page("about.html", "About us",
     "DATRIS Tech is a Microsoft-focused consulting firm for Dynamics 365, data engineering and AI, with DATRIS Labs as its training arm. Mission, vision, values and leadership.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">About DATRIS Tech</p>
<h1>A consulting firm for CRM, data and AI on the Microsoft Cloud</h1>
<p class="lead">DATRIS Tech designs, builds and improves Dynamics 365, data and AI solutions for organisations worldwide. DATRIS Labs, our training arm, develops the people who run them. We are practitioners first: everything we teach comes from work we deliver.</p>
</div></section>

<section class="block" id="mission"><div class="wrap">
<div class="grid two mv">
<div class="card mv-card"><p class="eyebrow">Mission</p><h3>Why we exist</h3>
<p>To help organisations turn the customer data they already own into trusted insight and intelligent action, on the Microsoft Cloud, and to build the skills that keep it working.</p></div>
<div class="card mv-card"><p class="eyebrow">Vision</p><h3>Where we are going</h3>
<p>To be the trusted partner where CRM, data engineering and AI meet: the firm organisations call when their Dynamics 365 platform must become a data and AI platform.</p></div>
</div>
<h2 style="margin-top:56px">Our values</h2>
<div class="grid three values">
<div class="card"><h3>Practitioner-led</h3><p>We only advise on and teach what we have built ourselves, in production.</p></div>
<div class="card"><h3>Integrity and confidentiality</h3><p>Client data and names stay protected. NDAs on request, honest estimates always.</p></div>
<div class="card"><h3>Outcomes over hours</h3><p>Every engagement starts with a written scope and measurable success criteria.</p></div>
<div class="card"><h3>Responsible AI</h3><p>AI that is grounded, secured and evaluated before it reaches users, with humans in control.</p></div>
<div class="card"><h3>Knowledge transfer</h3><p>We hand over documentation and train your team, so you are never dependent on us.</p></div>
<div class="card"><h3>Continuous learning</h3><p>We keep pace with the Microsoft platform and share what we learn openly.</p></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">How we are organised</p>
<h2>Three practices and an academy</h2>
<div class="grid two">
<div class="card"><h3>CRM and Power Platform</h3><p>Dynamics 365 Customer Engagement and Power Platform architecture, development, integration and ALM.</p></div>
<div class="card"><h3>Data engineering</h3><p>Lakehouses on Microsoft Fabric and Azure Databricks, pipelines, data migration and Power BI.</p></div>
<div class="card"><h3>AI and agents</h3><p>Copilot Studio, Azure OpenAI and AI Foundry solutions grounded on business data, with guardrails and evaluation.</p></div>
<div class="card"><h3>DATRIS Labs</h3><p>Separate specialist programs for each discipline, and enablement for client teams after delivery. <a href="training.html">See programs &rarr;</a></p></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Leadership</p>
<h2>Karthik Ithakota, Founder and Principal Architect</h2>
<p class="section-intro">Microsoft-certified Power Platform Solution Architect and Agentic AI Business Solutions Architect, with enterprise Dynamics 365 delivery experience across design, development, Azure integration and large-scale data migration. Author of the Dataverse Health Check tool for XrmToolBox and of long-form series on plugins, Azure Functions, security and data migration.</p>
<div class="stats">
<div><b>8.5</b><span>years in IT</span></div>
<div><b>7</b><span>years on Dynamics 365 CE and Power Platform</span></div>
<div><b>3</b><span>Microsoft certifications: Power Platform Solution Architect Expert, Agentic AI Business Solutions Architect Expert and Power Platform Developer Associate</span></div>
<div><b>8</b><span>long-form series published from real projects</span></div>
</div>
<p style="margin-top:18px"><a href="{LINKEDIN}">Connect on LinkedIn &rarr;</a></p>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">Track record</p>
<h2>Delivery experience</h2>
<p class="section-intro">Client names stay confidential. This is the kind of work we have delivered on enterprise Dynamics 365 programs.</p>
<div class="grid two">
<div class="card"><h3>Solution design</h3><p>Data models, security roles and business units, and the call on what belongs in configuration, Power Automate or code.</p></div>
<div class="card"><h3>Plugins and Custom APIs</h3><p>C# plugins and Custom APIs written for production: correct stages and images, no infinite loops, proper error handling and tracing.</p></div>
<div class="card"><h3>Azure integrations</h3><p>Dataverse connected to other systems through webhooks, Service Bus and Azure Functions, with retries and dead-letter handling.</p></div>
<div class="card"><h3>Large data migrations</h3><p>SSIS packages running in parallel for very high volumes, C# inside SSIS for complex transformations, and packages deployed from one environment to the next.</p></div>
<div class="card"><h3>Client-side development</h3><p>JavaScript and TypeScript for forms, ribbons and validation, built to be debuggable and maintainable.</p></div>
<div class="card"><h3>ALM and go-live</h3><p>Solution layering, deployments across environments, and the checklists that make a go-live weekend calm.</p></div>
</div>
<div class="focus"><div class="tech-icon" style="background:linear-gradient(135deg,#e08a2c,#f0a85a)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON["ai"]}</svg></div>
<div><h3>Current focus: data engineering and AI</h3><p>Turning Dynamics 365 platforms into data and AI platforms: Dataverse into a governed lakehouse through Fabric Link, and AI agents grounded on that data with human approval. A small, scoped pilot is the best place to start.</p></div></div>
</div></section>

<section class="block"><div class="wrap">
<h2>Our engagement model</h2>
<p class="section-intro">Clear, staged steps, so you always know what you are paying for.</p>
<ol class="steps">
<li><b>Discovery call (free, 30 minutes)</b>You describe the problem in general terms. No client documents needed.</li>
<li><b>Written scope and estimate</b>What we will deliver, what we need from you, timeline and fee, in one page.</li>
<li><b>Delivery with weekly check-ins</b>Working sessions, reviews or build work, with progress you can see.</li>
<li><b>Handover</b>Notes, diagrams and a walkthrough, so your team owns the result.</li>
</ol>
</div></section>

<section class="block soft"><div class="wrap">
<div class="grid two">
<div class="card"><h3>Ways to work together</h3>
<ul><li>Architecture or solution review (fixed scope)</li><li>Hands-on build support for plugins, integrations or migrations</li><li>Part-time remote support alongside your team</li><li>Coaching for your in-house developers</li><li>AI pilot: a Copilot or agent on your Dataverse data</li></ul></div>
<div class="card"><h3>Practical details</h3>
<ul><li>Remote delivery for clients in the UK, Europe, the Gulf, Singapore and Australia</li><li>Working-hours overlap with APAC, the Gulf, the UK and Europe; US calls by arrangement</li><li>Based in Hyderabad, India (UTC+5:30)</li><li>Evening and weekend availability for part-time work</li><li>Confidentiality respected; NDA on request</li></ul></div>
</div>
</div></section>

<section class="block"><div class="wrap">
<div class="grid two">
<div><h2>Certifications</h2>
<ul class="ticks big"><li>Microsoft Certified: Agentic AI Business Solutions Architect Expert</li><li>Microsoft Certified: Power Platform Solution Architect Expert</li><li>Microsoft Certified: Power Platform Developer Associate</li></ul></div>
<div><h2>Why "DATRIS"</h2>
<p class="section-intro" style="margin:0">DATRIS started as a learning project: one realistic system that connects Dynamics 365 to Azure, a data platform and AI. The same project runs through the training programs, so learners build something end to end instead of collecting demos.</p></div>
</div>
<p class="btn-row" style="margin-top:32px"><a class="btn" href="contact.html">Discuss a project</a> <a class="btn ghost" href="{BLOG}">Read the series</a> <a class="btn ghost" href="{LINKEDIN}">LinkedIn profile</a></p>
</div></section>

{CTA}""", head_extra=ABOUT_LD)

# ---------------- Contact ----------------
page("contact.html", "Contact",
     "Contact DATRIS Tech about Dynamics 365 consulting, training programs or mentoring.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Contact</p>
<h1>Let's talk about what you need</h1>
<p class="lead">Message on LinkedIn or by email. I usually reply within a day.</p>
<p class="btn-row"><a class="btn" href="{LINKEDIN}">Message on LinkedIn</a> <a class="btn ghost" href="mailto:{EMAIL}?subject=DATRIS%20Tech%20enquiry">Email {EMAIL}</a></p>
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
<p class="section-intro">Share a few details and our team will respond within one business day.</p>
<form class="contact-form card" action="{FORM_TO}" method="POST">
<input type="hidden" name="access_key" value="{W3F_KEY}">
<input type="hidden" name="subject" value="New enquiry from datris.tech">
<input type="hidden" name="from_name" value="DATRIS Tech website">
<input type="hidden" name="redirect" value="https://datris.tech/thanks.html">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<div class="row"><label>Your name<input name="name" required></label>
<label>Email<input type="email" name="email" required></label></div>
<div class="row"><label>I'm interested in
<select name="interest"><option>Consulting or a project</option><option>Data engineering platform</option><option>AI development or agent pilot</option><option>Training program</option><option>Mentoring or interview prep</option><option>Something else</option></select></label>
<label>Country<input name="country" placeholder="e.g. United Kingdom, UAE, Singapore, India"></label></div>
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

page("privacy.html", "Privacy policy", "How DATRIS Tech handles information from this website.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Privacy</p>
<h1>Privacy policy</h1>
<p class="lead">Last updated: 7 December 2026</p>
</div></section>
<section class="block"><div class="wrap prose">
<p>This website, datris.tech, is run by Karthik Ithakota, trading as DATRIS Tech, Hyderabad, India. This page explains what information the site collects and how it is used. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>What we collect</h2>
<ul>
<li><b>Contact form:</b> your name, email, country, area of interest and message. The form is processed by Web3Forms and delivered to our email inbox.</li>
<li><b>Visitor statistics:</b> we use GoatCounter to count page views. It does not use cookies or track you across other sites, and it does not store your IP address in a way that identifies you.</li>
<li><b>Hosting:</b> the site is hosted on GitHub Pages. GitHub may log technical data such as IP addresses for security and operation, under its own privacy statement.</li>
</ul>
<h2>How we use it</h2>
<p>Only to reply to your enquiry, discuss training or project work you asked about, and understand which pages are useful. We do not sell or share your information for marketing, and we do not send newsletters unless you ask.</p>
<h2>How long we keep it</h2>
<p>Enquiries are kept in our email for up to 24 months, then deleted, unless we are working together and need the history for that work.</p>
<h2>Your choices</h2>
<p>You can ask us to show, correct or delete the information you sent us. Email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will act within 30 days.</p>
<h2>Client information</h2>
<p>Please do not send client names, documents or code through this website. When we work together, confidentiality terms are agreed separately.</p>
<h2>Changes</h2>
<p>If this policy changes, the date at the top of this page will change too.</p>
</div></section>""")

# ---------------- Use cases ----------------
B = BLOG + "posts/"
ICON_NAME = {"dataverse":"Dataverse","service-bus":"Service Bus","azure-functions":"Azure Functions","data-factory":"Data Factory",
  "key-vault":"Key Vault","managed-identity":"Managed Identity","copilot-studio":"Copilot Studio","azure-openai":"Azure OpenAI",
  "app-insights":"App Insights","dynamics-365":"Dynamics 365","power-automate":"Power Automate","logic-apps":"Logic Apps","storage":"Storage","azure-devops":"Azure DevOps"}
GEN_SVG = '<span class="logo-gen sm"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="5" width="16" height="14" rx="2"/><path d="M4 10h16"/></svg></span>'
def chain(steps):
    parts = []
    for i, st in enumerate(steps):
        if st.startswith("txt:"):
            parts.append('<div class="ch-node txt">' + GEN_SVG + '<span>' + st[4:] + '</span></div>')
        else:
            parts.append('<div class="ch-node"><img src="assets/tools/' + st + '.svg" alt="" width="26" height="26"><span>' + ICON_NAME[st] + '</span></div>')
        if i < len(steps) - 1:
            parts.append('<span class="ch-arrow" aria-hidden="true">&rarr;</span>')
    return '<div class="chain">' + "".join(parts) + '</div>'
USE_CASES = [
 ("integration","Integration","Real-time sync to an ERP, without losing a message",
  "When a loan is approved in Dynamics 365, the core banking system must know within seconds, even if it is down for maintenance.",
  "Dataverse posts the event to Service Bus; an Azure Function delivers it, retries on failure, and parks bad messages in a dead-letter queue for review.",
  ["dataverse","service-bus","azure-functions","txt:ERP / core system"],
  [("Webhooks vs Service Bus", B+"azure-functions-dynamics-365/04-webhooks-vs-service-bus/"),("Retries and dead-letter queues", B+"azure-functions-dynamics-365/05-retries-dead-letter-queues/")]),
 ("integration","Integration","Processing heavy workloads without timeouts",
  "Checking hundreds of documents for a loan takes minutes, far beyond what a plugin can run.",
  "The plugin only queues the work; Durable Functions fan out the checks, wait for results and write the outcome back to Dataverse.",
  ["dataverse","service-bus","azure-functions","dataverse"],
  [("Durable Functions for heavy workloads", B+"azure-functions-dynamics-365/03-durable-functions/")]),
 ("integration","Integration","High-volume integrations that survive throttling",
  "A nightly feed pushes hundreds of thousands of changes and Dataverse starts returning service protection errors.",
  "Batch the calls, respect the retry-after headers, run in controlled parallel and make every write safe to repeat.",
  ["txt:Source system","azure-functions","dataverse"],
  [("Surviving high-volume integrations", B+"azure-functions-dynamics-365/02-high-volume-integrations/")]),
 ("security","Security","Integrations with no secrets in code",
  "Connection strings and client secrets sit in config files, and nobody knows when they expire.",
  "Azure Functions use a managed identity to reach Dataverse and Service Bus; any remaining secrets live in Key Vault.",
  ["managed-identity","azure-functions","key-vault","dataverse"],
  [("Managed identity, Key Vault and no secrets", B+"azure-functions-dynamics-365/06-securing-the-integration/")]),
 ("logic","Business logic","Rules that can never be bypassed",
  "A loan must not be approved above the branch limit, whether the change comes from a form, an import, a flow or an API.",
  "A synchronous plugin validates the rule in the right stage, using the Target and images correctly, so every path is covered.",
  ["txt:Form / import / API","dataverse","txt:Plugin check"],
  [("Choosing the plugin stage", B+"dataverse-plugins/02-choosing-the-stage/"),("Target, images and shared variables", B+"dataverse-plugins/03-reading-data-right/")]),
 ("logic","Business logic","One business operation for apps, flows and agents",
  "The same \"approve loan\" logic is copied into JavaScript, a flow and an integration, and the copies drift apart.",
  "A Custom API wraps the operation once, with its own security, and every app, flow, integration and AI agent calls it.",
  ["txt:Apps · flows · agents","dataverse","txt:Custom API"],
  [("Custom APIs, and when a plugin is wrong", B+"dataverse-plugins/11-custom-apis/")]),
 ("data","Data","Migrating a legacy CRM into Dataverse",
  "Years of customers, loans and history sit in an old system, and go-live depends on moving them correctly.",
  "Stage in SQL, clean and map, load in the right order with SSIS and KingswaySoft or Data Factory, then reconcile every record.",
  ["txt:Legacy CRM","txt:SQL staging","data-factory","dataverse"],
  [("\"Just migrate everything\"", B+"crm-data-migration/01-just-migrate-everything/"),("SQL for CRM people", B+"crm-data-migration/01a-toolkit-sql-for-crm-people/")]),
 ("ai","AI","An AI agent that is safe on CRM data",
  "The business wants an agent that can read customer data and update loans, without it doing something nobody approved.",
  "The agent acts only through Custom APIs with its own identity and limited rights; risky actions wait for human approval, and every call is logged.",
  ["copilot-studio","txt:Custom API","dataverse","txt:Human approval"],
  [("Your agent passed the demo", B+"ai-agents-dataverse/00-your-agent-passed-the-demo/"),("Plugins in the age of AI agents", B+"dataverse-plugins/12-plugins-and-ai-agents/")]),
 ("ops","Operations","Finding production errors in minutes, not days",
  "Users report \"it fails sometimes\" and the plugin trace log has already rolled over.",
  "Plugins and functions write structured telemetry to Application Insights, with alerts and a correlation ID across systems.",
  ["dataverse","azure-functions","app-insights"],
  [("Observability for plugins", B+"dataverse-plugins/08-observability/")]),
 ("logic","Business logic","A secure data model for a lending business",
  "Branch staff should see only their branch's loans, managers their region, and auditors everything but read-only.",
  "Business units, teams and security roles designed from the org chart, tested with real user scenarios before go-live.",
  ["dynamics-365","dataverse"],
  [("Security, explained with real scenarios", B+"dynamics-365-real-world/02-security/"),("Where should logic live?", B+"dynamics-365-real-world/03b-plugins-and-power-automate/")]),
]
FILTERS = [("all","All"),("integration","Integration"),("logic","Business logic"),("data","Data"),("security","Security"),("ai","AI"),("ops","Operations")]
def uc_cards():
    out = []
    for cat, label, title, problem, solution, steps, links in USE_CASES:
        lk = "".join('<a href="' + u + '">' + t + ' &rarr;</a>' for t, u in links)
        out.append('<article class="uc card" data-cat="' + cat + '"><span class="case-tag">' + label + '</span><h3>' + title + '</h3>'
                   '<p><b>The situation:</b> ' + problem + '</p><p><b>The pattern:</b> ' + solution + '</p>' + chain(steps)
                   + '<div class="uc-links"><span>Read the full guide:</span>' + lk + '</div></article>')
    return "".join(out)
def uc_filters():
    return "".join('<button type="button" data-f="' + k + '"' + (' class="on"' if k == "all" else '') + '>' + v + '</button>' for k, v in FILTERS)
UC_JS = """<script>
document.querySelectorAll('.uc-filters button').forEach(function(b){b.addEventListener('click',function(){
 document.querySelectorAll('.uc-filters button').forEach(function(x){x.classList.remove('on')}); b.classList.add('on');
 var f=b.getAttribute('data-f'); document.querySelectorAll('.uc').forEach(function(c){c.style.display=(f==='all'||c.dataset.cat===f)?'':'none'});
})});
</script>"""
page("use-cases.html", "Use cases",
     "Real Dynamics 365 use cases and the patterns behind them: integration, business logic, data migration, security, AI agents and operations.",
     '<section class="page-head"><div class="wrap"><p class="eyebrow">Use cases</p><h1>Real problems, proven patterns</h1>'
     '<p class="lead">Situations every Dynamics 365 team meets, the pattern that solves each one, and a free in-depth guide from our series. Examples use a lending business.</p></div></section>'
     '<section class="block"><div class="wrap"><div class="uc-filters">' + uc_filters() + '</div><div class="uc-grid">' + uc_cards() + '</div></div></section>'
     + UC_JS + CTA)


# ---------------- Free tools ----------------
GH = "https://github.com/Krish8714/dataverse-health-check"
page("tools.html", "Free tools",
     "Free tools for Dynamics 365 and Dataverse teams: Dataverse Health Check for XrmToolBox, the Integration Playground and the Security Playground.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">Free tools</p>
<h1>Free tools for Dynamics 365 teams</h1>
<p class="lead">Built from the problems we see on real projects, open source, and free to use.</p>
</div></section>

<section class="block"><div class="wrap">
<div class="tool-head">
<img src="assets/health-check-icon.png" alt="Dataverse Health Check icon" width="88" height="88">
<div><h2>Dataverse Health Check</h2>
<p class="lead">One click scores a Dataverse or Dynamics 365 environment out of 100 and tells you what to fix first. It only reads: nothing in your environment is changed.</p>
<p class="btn-row"><a class="btn" href="{GH}/releases/latest">Download the DLL</a> <a class="btn ghost" href="{GH}/tree/main/xrmtoolbox#readme">Documentation and source</a></p>
<p class="note"><b>Now in the XrmToolBox Tool Library:</b> open XrmToolBox, click <b>Tool Library</b>, search for <b>Dataverse Health Check</b> and install. Prefer a manual install? Download the DLL above, copy it to <code>%AppData%\\MscrmTools\\XrmToolBox\\Plugins</code>, unblock it and restart. Also on <a href="https://www.nuget.org/packages/Krish8714.DataverseHealthCheck">NuGet</a>.</p></div>
</div>
<figure class="tool-shot"><img src="assets/health-check.png" alt="Dataverse Health Check in XrmToolBox showing a score of 18 out of 100 and findings by severity" loading="lazy"><figcaption>Example report on sample data. Click any finding to see why it matters and how to fix it; export everything to CSV.</figcaption></figure>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">What it checks</p>
<h2>Four problems that quietly hurt production</h2>
<div class="grid two">
<div class="card">{svc_icon("pulse")}<h3>Filtering attributes</h3><p>Update steps with no filtering attributes run on every save of the table. Synchronous ones make every user wait; asynchronous ones flood the job queue.</p></div>
<div class="card">{svc_icon("cloud")}<h3>Synchronous external calls</h3><p>Synchronous webhooks, and synchronous plugins whose code uses HttpClient, WebClient and similar. The tool reads the assembly itself, plugin packages included.</p></div>
<div class="card">{svc_icon("data")}<h3>Alternate keys</h3><p>Keys whose index failed to build, which silently breaks every upsert that uses them, and external-ID columns with no key at all.</p></div>
<div class="card">{svc_icon("ops")}<h3>Unmanaged customizations</h3><p>Unmanaged solutions and components in test or production, where they hide what's really deployed and get in the way of upgrades.</p></div>
</div>
<p class="section-intro" style="margin-top:24px">Only <b>your</b> components are reported: the tool works out your publisher prefixes and skips Microsoft's own steps, tables and web resources. High findings cost 15 points, Medium 7, Low 2.</p>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">Three ways to run it</p>
<h2>Pick the one that suits you</h2>
<div class="grid three">
<div class="card"><h3>In XrmToolBox</h3><p>The full desktop version with all four checks, plugin assembly scanning, a health score and CSV export.</p><p><a href="{GH}/tree/main/xrmtoolbox#readme">Install guide &rarr;</a></p></div>
<div class="card"><h3>Inside Dynamics</h3><p>Upload one HTML web resource and press Run scan. It uses your own sign-in, so it sees only what your role allows.</p><p><a href="{GH}#a-inside-dynamics-no-install">How to set it up &rarr;</a></p></div>
<div class="card"><h3>From the command line</h3><p>A Python script that writes a Markdown report: handy for running against several environments or in a pipeline.</p><p><a href="{GH}#b-from-your-computer-python">How to run it &rarr;</a></p></div>
</div>
</div></section>

<section class="block soft"><div class="wrap">
<div class="grid two">
<div><p class="eyebrow">Safe by design</p><h2>Read-only, open source</h2>
<ul class="ticks big"><li>Never creates, updates or deletes anything</li><li>Tested against a fake Dataverse that fails on any write</li><li>Every build compiled and tested in GitHub Actions</li><li>MIT licensed: read every line on GitHub</li></ul></div>
<div style="display:grid;gap:16px">
<div class="card"><span class="case-tag">Also free</span><h3>Integration Playground</h3><p>Send loans from Dataverse through Service Bus to an Azure Function, take the vendor down, send duplicates, and watch retries, dead-letters and idempotency at work.</p><p class="btn-row"><a class="btn ghost" href="{BLOG}playground/">Try it in your browser</a></p></div>
<div class="card"><span class="case-tag">New &middot; free</span><h3>Security Playground</h3><p>Change a user's roles, access levels, teams, sharing, hierarchy and column security, and see live which loans they can open, edit or attach to, and why. Five challenges to solve.</p><p class="btn-row"><a class="btn ghost" href="{BLOG}security-playground/">Try it in your browser</a></p></div>
</div>
</div>
</div></section>

<section class="block"><div class="wrap cta-box">
<h2>Found something you're not sure how to fix?</h2>
<p class="lead">We fix exactly these problems on real projects, and teach them in our training programs.</p>
<p class="btn-row"><a class="btn" href="contact.html">Get in touch</a> <a class="btn ghost" href="training.html">See training programs</a></p>
</div></section>""")

# ---------- Guides (paid PDFs on Topmate) ----------
import json as _json
PERSON = {"@type":"Person","name":"Karthik Ithakota","url":"https://datris.tech/about.html",
 "jobTitle":"Dynamics 365 & Power Platform Solution Architect",
 "worksFor":{"@type":"Organization","name":"DATRIS Tech","url":"https://datris.tech/"},
 "hasCredential":["Microsoft Certified: Power Platform Solution Architect Expert","Microsoft Certified: Agentic AI Business Solutions Architect Expert","Microsoft Certified: Power Platform Developer Associate"],
 "knowsAbout":["Microsoft Dynamics 365","Dataverse","Power Platform","Dataverse plugins","Azure Functions","Azure Service Bus","Data migration","Copilot Studio"],
 "sameAs":[LINKEDIN, BLOG, "https://github.com/Krish8714", TOPMATE, "https://www.xrmtoolbox.com/plugins/Krish8714.DataverseHealthCheck/"]}
def ld(obj): return '<script type="application/ld+json">' + _json.dumps({"@context":"https://schema.org", **obj}, ensure_ascii=False) + '</script>'

GUIDES = [
 dict(file="interview-question-bank.html", name="Dynamics 365 Interview Question Bank",
      short="286 Dynamics 365 interview questions with model answers, follow-ups and traps, from fundamentals to architect level.",
      price=249, usd=12, url=TOPMATE + "/2464169", pages="70-page PDF", tag="New",
      bullets=["Dataverse, data model and security (85 questions)","Model-driven apps, JavaScript, Client API and PCF","Plugins, and choosing between business rules, JavaScript, plugins and Power Automate","Integration, the Web API and ALM","Data migration and 12 real-world scenarios","45 project-round questions in the chains interviewers follow","Architect design scenarios and a full mock interview"],
      samples=[
       ("What's the difference between Append and Append To?","Append is on the record being attached (the child). Append To is on the record receiving it (the parent). To attach a note to a loan, you need Append on notes and Append To on loans."),
       ("What's in the Target on an Update?","Only the columns that changed in that request, not the whole record. Use Contains or GetAttributeValue, and read unchanged values from a pre-image."),
       ("Does QueryExpression support aggregates?","Yes: sum, count, avg, min, max and group by, through XrmAttributeExpression in ColumnSet.AttributeExpressions. \"Aggregates need FetchXML\" is out of date."),
       ("A message is delivered twice. How do you avoid a duplicate loan?","Make processing idempotent: upsert by alternate key, or store the message ID and skip messages already processed. Service Bus delivers at least once, so duplicates will happen."),
       ("If I hide a field on the form, is the data secure?","No. It's still available through views, Excel export, the Web API and flows. Only column security protects it.")]),
 dict(file="interview-cheat-sheet.html", name="Dynamics 365 Interview Prep Cheat Sheet",
      short="22 pages of Dynamics 365 interview notes in the order you learn the platform, plus bonus pages on PCF and ALM, and 12 test-yourself questions.",
      price=49, usd=5, url=TOPMATE + "/2460840", pages="22 pages + 2 bonus pages (PDF, version 2)", tag="Version 2",
      bullets=["Dataverse basics, calculated and rollup fields, security model, processes","Power Automate: triggers, error handling and limits","Business rules and JavaScript in depth","C# for plugins, the SDK, querying and the Web API","Plugins end to end and custom workflow activities","Integration (Azure Functions, SSIS, ADF) and CI/CD with Azure DevOps","Bonus: PCF controls, and environment variables and connection references"],
      samples=[
       ("Which plugin stage lets you change a value without an extra Update call?","Pre-operation (stage 20): set the value on the Target and it's saved with the record."),
       ("Why is there no pre-image on Create?","Because nothing existed before the record was created. Create gets only a post-image."),
       ("Secure vs unsecure configuration: which one moves with the solution?","Unsecure configuration travels with the solution; secure configuration doesn't and must be re-entered in each environment.")]),
]

def guide_card(g):
    return f'''<div class="card"><span class="case-tag">{g["tag"]}</span><h3><a href="{g["file"]}">{g["name"]}</a></h3>
<p>{g["short"]}</p><p><b>₹{g["price"]}</b> in India · <b>${g["usd"]}</b> outside India · {g["pages"]}</p>
<p class="btn-row"><a class="btn" href="{g["url"]}">Buy on Topmate</a> <a class="btn ghost" href="{g["file"]}">What's inside</a></p></div>'''

for g in GUIDES:
    product_ld = ld({"@type":"Product","name":g["name"],"description":g["short"],"image":"https://datris.tech/assets/og.png",
        "brand":{"@type":"Brand","name":"DATRIS Labs"},"author":PERSON,"category":"Interview preparation guide (PDF)",
        "offers":[{"@type":"Offer","price":str(g["price"]),"priceCurrency":"INR","eligibleRegion":{"@type":"Country","name":"IN"},"availability":"https://schema.org/InStock","url":g["url"]},
                   {"@type":"Offer","price":str(g["usd"]),"priceCurrency":"USD","availability":"https://schema.org/InStock","url":g["url"]}]})
    faq_ld = ld({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["samples"]]})
    samples = "".join(f'<details class="card"><summary><b>{q}</b></summary><p>{a}</p></details>' for q,a in g["samples"])
    other = [x for x in GUIDES if x is not g][0]
    page(g["file"], g["name"], g["short"], f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">DATRIS Labs guide · {g["pages"]}</p>
<h1>{g["name"]}</h1>
<p class="lead">{g["short"]}</p>
<p class="btn-row"><a class="btn" href="{g["url"]}">Buy on Topmate · ₹{g["price"]} / ${g["usd"]}</a> <a class="btn ghost" href="#sample">Read sample questions</a></p>
<p class="note">₹{g["price"]} in India, ${g["usd"]} everywhere else; Topmate shows your local currency at checkout. Instant PDF download. Written by Karthik Ithakota, Dynamics 365 and Power Platform Solution Architect, from 7 years on Dynamics 365 CE projects, and checked against Microsoft Learn.</p>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">What's inside</p>
<h2>Every topic interviewers actually test</h2>
<ul class="ticks big">{"".join(f"<li>{b}</li>" for b in g["bullets"])}</ul>
</div></section>

<section class="block soft" id="sample"><div class="wrap">
<p class="eyebrow">Free sample</p>
<h2>A few questions from the {("question bank" if "Bank" in g["name"] else "cheat sheet")}</h2>
<div style="display:grid;gap:12px">{samples}</div>
</div></section>

<section class="block"><div class="wrap cta-box">
<h2>Get the full {("question bank" if "Bank" in g["name"] else "cheat sheet")}</h2>
<p class="lead">₹{g["price"]} in India or ${g["usd"]} outside India, instant PDF download on Topmate. Also see the <a href="{other["file"]}">{other["name"]}</a> (₹{other["price"]} / ${other["usd"]}).</p>
<p class="btn-row"><a class="btn" href="{g["url"]}">Buy on Topmate</a> <a class="btn ghost" href="guides.html">All guides</a></p>
</div></section>""", head_extra=product_ld + "\n" + faq_ld)

# ---- The Integration Handbook: book page ----
BOOK_URL = "https://topmate.io/karthik.ithakota/2490645?utm_source=datris&amp;utm_medium=bookpage&amp;utm_campaign=handbook"
BOOK_LEANPUB = "https://leanpub.com/dataverse-azure-integration-handbook"
BOOK_SAMPLE = "https://krish8714.github.io/files/integration-handbook-sample-chapter-1.pdf"
BOOK_SHORT = "A practical book on connecting Dynamics 365 and Dataverse to Azure: Azure Functions, Service Bus, retries, security, testing and CI/CD, explained from zero in 17 chapters."
BOOK_PARTS = [
 ("Start from zero", ["The zero-knowledge primer", "Why Azure Functions, and when", "1. Your first CRM to Azure Function integration", "2. How it really works: under the hood"]),
 ("Build it for production", ["3. Durable Functions, explained for CRM people", "4. Security, queues and observability", "5. Infrastructure as code, CI/CD and the architect's playbook", "6. Real-world scenarios: thinking like an architect", "7. Alternate keys and upsert", "8. Timeouts, retries and circuit breakers", "9. Testing and local development"]),
 ("Design like an architect", ["10. Choosing the right tool, and when not to use Functions", "11. Inbound security and private networking", "12. Reading data and delta sync", "13. Custom connectors for Power Automate and Power Apps"]),
 ("Complete the platform", ["14. Solutions and ALM for Dataverse", "15. The Dataverse security model", "16. The loan journey: model-driven app and business process flow", "17. Power Pages and Copilot Studio", "Capstone: build the loan system end to end", "Appendix: throttling and batching"]),
]
BOOK_FAQ = [
 ("Who is this book for?", "Dynamics 365 and Power Platform developers who want to learn Azure integration, and .NET or Azure developers who are new to Dataverse. It starts with a zero-knowledge primer and goes up to architecture decisions."),
 ("Do I need to know Azure already?", "No. The primer explains the basics first, and Chapter 1 builds one integration step by step. Some C# helps, because the samples are written in C#."),
 ("Has the code been tested?", "All C# samples are compile-checked on .NET 10. They have not been run against a live Dataverse or Azure environment, so try them in a development environment first."),
 ("What format is it?", "A 170-page PDF with text and code. It has no screenshots."),
 ("What does Early Edition mean?", "You get the full book now. Every update is free, including the final edition."),
 ("Can I read some of it first?", "Yes. Chapter 1 is free to read in full, with no sign-up."),
]
page("integration-handbook.html", "Dataverse + Azure: The Integration Handbook (Dynamics 365 Integration Book)", BOOK_SHORT, f"""<section class="page-head"><div class="wrap book-hero">
<img src="assets/integration-handbook-cover.jpg?v=2" alt="Cover of Dataverse + Azure: The Integration Handbook by Karthik Ithakota" width="800" height="1200">
<div><p class="eyebrow">Book · Early Edition · 170-page PDF</p>
<h1>Dataverse + Azure: The Integration Handbook</h1>
<p class="lead">Learn to connect Dynamics 365 to Azure the way real projects need it: from your first webhook to queues, retries, security, testing and CI/CD. Explained from zero, with one lending project all the way through.</p>
<p class="price">₹999 <small>in India</small> · $20 <small>in the US</small></p>
<p class="note"><b>First 20 buyers get 50% off with code EARLY20.</b> The code works on Topmate only.</p>
<p class="btn-row"><a class="btn" href="{BOOK_URL}" data-goatcounter-click="handbook-buy-bookpage">Buy on Topmate</a> <a class="btn" href="{BOOK_LEANPUB}" data-goatcounter-click="handbook-leanpub-bookpage">Buy on Leanpub ($20)</a> <a class="btn ghost" href="{BOOK_SAMPLE}" data-goatcounter-click="handbook-sample-bookpage">Read Chapter 1 free</a></p>
<p class="note">In India, buy on Topmate. Outside India, use Topmate or Leanpub. It is the same PDF, and every update is free. By Karthik Ithakota.</p></div>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">What you will learn</p>
<h2>Move data between Dynamics 365 and Azure, safely</h2>
<ul class="ticks big"><li>Send Dataverse events to Azure Functions with webhooks and Service Bus</li><li>Handle slow APIs, timeouts, retries and failed messages</li><li>Stop duplicate records with alternate keys and upsert</li><li>Log in without passwords, using managed identity</li><li>Test locally, then deploy with CI/CD</li><li>Decide when to use a plugin, a flow, Logic Apps or a Function</li></ul>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">Contents</p>
<h2>17 chapters, a primer and a capstone project</h2>
<div class="grid two">{"".join(f'<div class="card"><h3>{h}</h3><ul class="book-toc">' + "".join(f"<li>{c}</li>" for c in cs) + "</ul></div>" for h, cs in BOOK_PARTS)}</div>
<p class="section-intro" style="margin-top:20px">Also included: a fast-track guide, and a map to exams AB-400 and AB-100.</p>
</div></section>

<section class="block"><div class="wrap">
<p class="eyebrow">About the author</p>
<h2>Karthik Ithakota</h2>
<p class="section-intro">Microsoft Certified Power Platform Solution Architect Expert, Agentic AI Business Solutions Architect Expert and Power Platform Developer Associate. He writes the free <a href="https://krish8714.github.io/series/azure-functions-dynamics-365/">Azure Functions with Dynamics 365</a> series.</p>
</div></section>

<section class="block soft"><div class="wrap">
<p class="eyebrow">FAQs</p>
<h2>Before you buy</h2>
<div class="faq">{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in BOOK_FAQ)}</div>
</div></section>

<section class="block"><div class="wrap cta-box">
<h2>Start with the free chapter</h2>
<p class="lead">Build your first Dynamics 365 to Azure Function integration, then decide.</p>
<p class="btn-row"><a class="btn" href="{BOOK_SAMPLE}" data-goatcounter-click="handbook-sample-bookpage-end">Read Chapter 1 free</a> <a class="btn ghost" href="{BOOK_URL}" data-goatcounter-click="handbook-buy-bookpage-end">Buy on Topmate</a> <a class="btn ghost" href="{BOOK_LEANPUB}" data-goatcounter-click="handbook-leanpub-bookpage-end">Buy on Leanpub ($20)</a></p>
</div></section>""", head_extra=ld({"@type": ["Book", "Product"], "name": "Dataverse + Azure: The Integration Handbook", "description": BOOK_SHORT,
  "image": "https://datris.tech/assets/integration-handbook-cover.jpg?v=2", "url": "https://datris.tech/integration-handbook.html",
  "author": PERSON, "bookEdition": "Early Edition", "bookFormat": "https://schema.org/EBook", "numberOfPages": 170, "inLanguage": "en", "datePublished": "2026-12-28",
  "about": ["Microsoft Dataverse", "Dynamics 365", "Azure Functions", "Azure Service Bus"],
  "offers": [{"@type": "Offer", "price": "999", "priceCurrency": "INR", "eligibleRegion": {"@type": "Country", "name": "IN"}, "availability": "https://schema.org/InStock", "url": "https://topmate.io/karthik.ithakota/2490645"}, {"@type": "Offer", "price": "20", "priceCurrency": "USD", "eligibleRegion": {"@type": "Country", "name": "US"}, "availability": "https://schema.org/InStock", "url": "https://topmate.io/karthik.ithakota/2490645"}]})
  + "\n" + ld({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in BOOK_FAQ]}))

page("guides.html", "Guides",
     "Dynamics 365 interview guides by Karthik Ithakota: a 286-question interview question bank with model answers, and a 22-page interview prep cheat sheet.",
     f"""<section class="page-head"><div class="wrap">
<p class="eyebrow">DATRIS Labs guides</p>
<h1>Dynamics 365 interview guides</h1>
<p class="lead">Practical PDFs from real Dynamics 365 projects, checked against Microsoft Learn. Instant download on Topmate.</p>
</div></section>
<section class="block"><div class="wrap"><div class="grid two"><div class="card"><span class="case-tag">Early Edition</span><h3><a href="integration-handbook.html">Dataverse + Azure: The Integration Handbook</a></h3>
<p>{BOOK_SHORT}</p><p><b>₹999</b> in India · <b>$20</b> in the US · 170-page PDF</p>
<p class="btn-row"><a class="btn" href="{BOOK_URL}">Buy on Topmate</a> <a class="btn ghost" href="integration-handbook.html">What's inside</a></p></div>{"".join(guide_card(g) for g in GUIDES)}</div>
<p class="section-intro" style="margin-top:24px">Prefer to practise out loud? Book a <a href="{TOPMATE}">mock interview</a>, or a <a href="{TOPMATE}/2462469">free 20-minute career-switch call</a>.</p></div></section>""",
     head_extra=ld({"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":"https://datris.tech/"+g["file"],"name":g["name"]} for i,g in enumerate(GUIDES)]}))

print("built", [p for p, _ in NAV])
