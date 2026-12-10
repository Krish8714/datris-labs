(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 1. Scroll reveal */
  var sel = '.block h2, .card, .ms, .stats > div, .logo-wall, .hero-visual, .steps li, .cta, .uc';
  var els = document.querySelectorAll(sel);
  if (!reduce && 'IntersectionObserver' in window) {
    els.forEach(function (el, i) { el.classList.add('reveal'); el.style.transitionDelay = (i % 4) * 70 + 'ms'; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  }

  /* 2. Count-up numbers in stats */
  document.querySelectorAll('.stats b').forEach(function (b) {
    var m = b.textContent.match(/^([0-9]+(?:\.[0-9]+)?)(.*)$/);
    if (!m || reduce) return;
    var target = parseFloat(m[1]), suffix = m[2], dec = (m[1].split('.')[1] || '').length, done = false;
    var run = function () {
      if (done) return; done = true;
      var t0 = null;
      var step = function (ts) {
        if (!t0) t0 = ts;
        var p = Math.min(1, (ts - t0) / 1200), v = target * (1 - Math.pow(1 - p, 3));
        b.textContent = v.toFixed(dec) + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    };
    if ('IntersectionObserver' in window) {
      var o = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { run(); o.disconnect(); } }); }, { threshold: 0.5 });
      o.observe(b);
    }
  });


  /* 3b. Hero copy follows the hovered technology */
  var hero = {
    'Copilot Studio': ['AI agents · Copilot Studio', 'Agents that work inside your CRM', 'Copilot Studio agents grounded on Dataverse data, acting only through approved Custom APIs, under the right user’s security, with a human in the loop where it matters.'],
    'Azure OpenAI': ['Generative AI · Azure OpenAI', 'AI that answers from your own data', 'Retrieval over CRM records and documents with Azure OpenAI, with security trimming, cost controls and answers you can trace back to the source.'],
    'AI Foundry': ['AI platform · Azure AI Foundry', 'Build, test and govern AI', 'Models, agents and evaluations managed in Azure AI Foundry, with guardrails and monitoring in place before anything reaches your users.'],
    'Dynamics 365': ['CRM · Dynamics 365', 'CRM shaped around your teams', 'Sales and customer service apps designed from real processes: clean data models, role-based forms and views, and business process flows people actually follow.'],
    'Dataverse': ['Data platform · Dataverse', 'Rules no app can bypass', 'Data model, security, plugins and Custom APIs in Dataverse, so every app, flow, integration and AI agent follows the same business rules.'],
    'Power Automate': ['Automation · Power Automate', 'Automate without fragile flows', 'Approvals, notifications and long-running processes in Power Automate, built with error handling, secure outputs and the right triggers from day one.'],
    'Service Bus': ['Messaging · Azure Service Bus', 'Integrations that never lose data', 'Service Bus queues between Dynamics 365 and other systems, with retries, dead-letter queues and duplicate checks, so an outage never means lost records.'],
    'Azure Functions': ['Serverless · Azure Functions', 'Move heavy work out of CRM', 'Azure Functions and Durable Functions for long-running and high-volume work, secured with managed identity and Key Vault, with no secrets in settings.'],
    'Logic Apps': ['Low-code integration · Logic Apps', 'Connect ERPs, files and email', 'Logic Apps workflows for connector-heavy jobs like SFTP files, ERP sync and email, owned by IT in Azure, with retries and run history built in.'],
    'API Management': ['API gateway · Azure API Management', 'A secure front door for APIs', 'Partners reach Dataverse and Azure Functions through API Management: subscription keys, rate limits, request validation and monitoring in one place.'],
    'Data Factory': ['Pipelines · Azure Data Factory', 'Move data at volume, reconciled', 'Data Factory pipelines that bring ERP, legacy and file data into ADLS Gen2 or into Dataverse, with incremental loads and record-by-record reconciliation.'],
    'ADLS Gen2': ['Storage · Azure Data Lake Storage Gen2', 'One landing zone for raw data', 'ERP, legacy and file extracts land in ADLS Gen2 in open formats, then reach the lakehouse through a OneLake shortcut, with no second copy.'],
    'Lakehouse': ['Analytics · Fabric and Databricks', 'From raw tables to trusted data', 'Dataverse lands in the lakehouse through Fabric Link, then bronze, silver and gold layers turn it into tables the business can trust.'],
    'Power BI': ['Reporting · Power BI', 'Reports that don’t slow your CRM', 'Live views straight on Dataverse for today’s work, and the lakehouse for years of history and heavy analytics.']
  };
  var hcEye = document.getElementById('hc-eye'), hcH1 = document.getElementById('hc-h1'),
      hcLead = document.getElementById('hc-lead'), hcB2 = document.getElementById('hc-b2'), hcLinks = document.getElementById('hc-links'),
      hcBox = document.querySelector('.hero-copy');
  var heroDefault = hcEye ? [hcEye.innerHTML, hcH1.innerHTML, hcLead.innerHTML, hcB2.innerHTML, hcB2.getAttribute('href')] : null;
  var heroCur = null, pinnedUntil = 0;
  var setHero = function (v) {
    if (!heroDefault) return;
    var key = v ? v[1] : null;
    if (key === heroCur) return; heroCur = key;
    hcBox.classList.add('swap');
    setTimeout(function () {
      if (v) { hcEye.textContent = v[0]; hcH1.textContent = v[1]; hcLead.textContent = v[2]; hcB2.textContent = v[3]; hcB2.setAttribute('href', v[4]);
        if (hcLinks) { hcLinks.innerHTML = v[5] || ''; hcLinks.hidden = !v[5]; } }
      else { hcEye.innerHTML = heroDefault[0]; hcH1.innerHTML = heroDefault[1]; hcLead.innerHTML = heroDefault[2]; hcB2.innerHTML = heroDefault[3]; hcB2.setAttribute('href', heroDefault[4]);
        if (hcLinks) { hcLinks.innerHTML = ''; hcLinks.hidden = true; } }
      hcBox.classList.remove('swap');
    }, reduce ? 0 : 140);
  };


  /* 3c. Light up a path through the diagram */
  var archSvg = document.querySelector('.arch');
  var SVGNS = 'http://www.w3.org/2000/svg';
  var clearLight = function () {
    if (!archSvg) return;
    archSvg.classList.remove('lighting');
    archSvg.querySelectorAll('.lit').forEach(function (x) { x.classList.remove('lit'); });
    archSvg.querySelectorAll('.dot').forEach(function (x) { x.remove(); });
  };
  var lightUp = function (keys, mode) {
    if (!archSvg) return;
    clearLight();
    var set = {}; keys.forEach(function (k) { set[k] = true; });
    var links = archSvg.querySelectorAll('.link');
    if (mode === 'node') {
      links.forEach(function (l) {
        if (l.dataset.a === keys[0]) set[l.dataset.b] = true;
        if (l.dataset.b === keys[0]) set[l.dataset.a] = true;
      });
    }
    archSvg.classList.add('lighting');
    archSvg.querySelectorAll('.node').forEach(function (n) { if (set[n.dataset.k]) n.classList.add('lit'); });
    links.forEach(function (l) {
      var on = mode === 'node' ? (l.dataset.a === keys[0] || l.dataset.b === keys[0]) : (set[l.dataset.a] && set[l.dataset.b]);
      if (!on) return;
      l.classList.add('lit');
      if (reduce) return;
      var d = l.querySelector('.edge').getAttribute('d');
      var c = document.createElementNS(SVGNS, 'circle');
      c.setAttribute('r', '5'); c.setAttribute('class', 'dot');
      var m = document.createElementNS(SVGNS, 'animateMotion');
      m.setAttribute('dur', '1.3s'); m.setAttribute('repeatCount', 'indefinite'); m.setAttribute('path', d);
      c.appendChild(m); l.appendChild(c);
    });
  };


  /* 3e. What each connection does */
  var linkTheory = {
    'cs>dv': 'The agent reads Dataverse as knowledge and acts through Custom APIs, under the signed-in user’s security.',
    'oai>dv': 'Grounding (RAG): Dataverse and lakehouse content is indexed in Azure AI Search, filtered to what the user may see, and sent to the model.',
    'aif>dv': 'Agents built in Foundry call Dataverse through the Web API or an MCP server, with their own app identity.',
    'aif>oai': 'Foundry is where the Azure OpenAI models are deployed, evaluated and governed. Agents call them from there.',
    'd365>dv': 'Sales and Customer Service are model-driven apps: every form, view and rule sits on Dataverse tables.',
    'pa>dv': 'The Dataverse trigger fires on create, update or delete, filtered by columns; the flow writes back through the connector.',
    'dv>sb': 'A service endpoint posts the event to a queue asynchronously, so the user’s save stays fast even if Azure is slow.',
    'dv>fn': 'A webhook can call the Function directly; the Function writes back through the Web API using managed identity.',
    'sb>fn': 'A Service Bus trigger picks up each message, retries on failure, and dead-letters it after the max delivery count.',
    'dv>la': 'Logic Apps use the Dataverse connector to react to changes and write back, for connector-heavy jobs owned by IT in Azure.',
    'apim>la': 'Partner calls arrive at API Management first (keys, rate limits, validation), then route to a Logic App or a Function.',
    'dv>lh': 'Fabric Link exposes Dataverse tables to Fabric as Delta tables, kept in sync by the platform with no copy jobs to build.',
    'dv>pbi': 'Live queries through the Dataverse connector: fine for small operational reports, but they hit service limits, so history goes through the lakehouse.',
    'adf>lake': 'Pipelines copy ERP, legacy and file data into ADLS Gen2 on a schedule, usually incrementally with a watermark.',
    'lake>lh': 'A OneLake shortcut exposes the ADLS files to the lakehouse; bronze is cleaned into silver and modelled into gold Delta tables.',
    'lh>pbi': 'Power BI reads the gold tables (Direct Lake in Fabric) for fast reports over the full history.'
  };
  var nodeLabel = function (k) { var n = archSvg && archSvg.querySelector('.node[data-k="' + k + '"] text'); return n ? n.textContent : k; };
  var linksFor = function (k) {
    if (!archSvg) return '';
    var items = [];
    archSvg.querySelectorAll('.link').forEach(function (l) {
      var a = l.dataset.a, b = l.dataset.b, txt = linkTheory[a + '>' + b];
      if (!txt || (a !== k && b !== k)) return;
      items.push('<li><b>' + nodeLabel(a) + ' &rarr; ' + nodeLabel(b) + '</b><span>' + txt + '</span></li>');
    });
    var more = items.length > 4 ? '<li class="more">+' + (items.length - 4) + ' more connections. Hover those boxes to see them.</li>' : '';
    return items.slice(0, 4).join('') + more;
  };

  /* 3. Interactive architecture diagram */
  var info = {
    'Copilot Studio': ['AI agents on CRM data', 'Agents grounded on Dataverse that act only through approved Custom APIs.', 'training.html#dl-201', 'DL-201'],
    'Azure OpenAI': ['AI with your own data', 'Retrieval over CRM records and documents, with security and cost controls.', 'training.html#dl-321', 'DL-321'],
    'Dynamics 365': ['The CRM apps', 'Sales and service apps designed around how your teams really work.', 'training.html#dl-101', 'DL-101'],
    'Dataverse': ['The data platform at the centre', 'Data model, security, plugins and Custom APIs: where business rules must live.', 'training.html#dl-101', 'DL-101'],
    'Power Automate': ['Process automation', 'Long-running business processes that do not belong in code.', 'training.html#dl-201', 'DL-201'],
    'Service Bus': ['Reliable messaging', 'No lost messages: retries and dead-letter queues between Dynamics 365 and other systems.', 'training.html#dl-301', 'DL-301'],
    'Azure Functions': ['Integration logic in Azure', 'Heavy or long-running work moved out of plugins, secured with managed identity.', 'training.html#dl-301', 'DL-301'],
    'Logic Apps': ['Low-code integration in Azure', 'Connector-based workflows between Dynamics 365, ERPs, email and files, with retries and run history built in.', 'training.html#dl-301', 'DL-301'],
    'API Management': ['A secure front door for APIs', 'One governed entry point for partners calling Dataverse and Azure Functions: keys, rate limits, validation and monitoring.', 'training.html#dl-301', 'DL-301'],
    'Data Factory': ['Data pipelines', 'Brings ERP, legacy and file data into the lake next to CRM data, at volume, reconciled record by record.', 'training.html#dl-221', 'DL-221'],
    'AI Foundry': ['Build and govern AI', 'Models, agents and evaluations managed in one place, with security built in.', 'training.html#dl-321', 'DL-321'],
    'ADLS Gen2': ['One copy of the truth', 'Raw ERP, legacy and file data stored in open formats in Azure Data Lake Storage Gen2.', 'training.html#dl-221', 'DL-221'],
    'Lakehouse': ['Analytics-ready data', 'Dataverse tables land here through Fabric Link (no copy jobs), then bronze, silver and gold layers turn them into trusted tables.', 'training.html#dl-221', 'DL-221'],
    'Power BI': ['Insight for the business', 'Reports straight on Dataverse for live views, or on the lakehouse for history and heavy analytics.', 'training.html#dl-311', 'DL-311']
  };
  var svg = document.querySelector('.arch');
  var cap = document.querySelector('.hv-cap');
  if (svg && cap) {
    var defaultCap = cap.innerHTML;
    svg.querySelectorAll('.node').forEach(function (g) {
      var name = g.querySelector('text').textContent;
      var d = info[name]; if (!d) return;
      g.setAttribute('tabindex', '0'); g.style.cursor = 'pointer';
      var show = function () {
        if (Date.now() < pinnedUntil) return;
        svg.querySelectorAll('.node').forEach(function (x) { x.classList.remove('active'); });
        g.classList.add('active');
        cap.innerHTML = (hcBox ? '<b>' + name + '</b> &middot; ' : '<b>' + d[0] + '</b> ' + d[1] + ' ') + '<a href="' + d[2] + '">Click to see the ' + d[3] + ' program &rarr;</a>';
        cap.classList.add('on');
        lightUp([g.dataset.k], 'node');
        var h = hero[name];
        if (h) setHero([h[0], h[1], h[2], 'See the ' + d[3] + ' program', d[2], linksFor(g.dataset.k)]);
      };
      g.setAttribute('role', 'link'); g.setAttribute('aria-label', name + ': see the ' + d[3] + ' program');
      var go = function () { window.location.href = d[2]; };
      g.addEventListener('mouseenter', show); g.addEventListener('focus', show); g.addEventListener('click', go);
      g.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
    });
    svg.addEventListener('mouseleave', function () {
      if (Date.now() < pinnedUntil) return;
      svg.querySelectorAll('.node').forEach(function (x) { x.classList.remove('active'); });
      cap.innerHTML = defaultCap; cap.classList.remove('on');
      clearLight();
    });
  }

  var heroSec = document.querySelector('.hero');
  if (heroSec) heroSec.addEventListener('mouseleave', function () { setHero(null); });

  /* 3d. Problem cards point at the map */
  document.querySelectorAll('.card.problem').forEach(function (card) {
    var go = function () {
      var keys = card.dataset.light.split(',');
      var vis = document.querySelector('.hero-visual');
      if (vis) vis.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      document.querySelectorAll('.card.problem').forEach(function (x) { x.classList.remove('picked'); });
      card.classList.add('picked');
      pinnedUntil = Date.now() + 2500;
      setTimeout(function () {
        lightUp(keys, 'set');
        if (cap) { cap.innerHTML = '<b>Where the fix sits</b> ' + card.dataset.cap; cap.classList.add('on'); }
      }, reduce ? 0 : 450);
    };
    card.addEventListener('click', go);
  });

  /* 4. Program finder */
  var f = document.getElementById('finder');
  if (f) {
    var P = {
      '101': {code:'DL-101', name:'Dynamics 365 CE Developer Program', live:true, fmt:'20 live sessions · 4 milestones', cert:'PL-400', why:'Builds the full Dynamics 365 developer skill set on one realistic project, then gets you interview-ready with your project story and mock interviews.'},
      '201': {code:'DL-201', name:'Power Platform and Copilot Studio Program', live:true, fmt:'16 live sessions · 4 milestones', cert:'PL-200', why:'Deliver with low code: Dataverse, model-driven apps, Power Automate, Power Pages and Copilot Studio agents.'},
      '211': {code:'DL-211', name:'CRM Data Migration Program', live:true, fmt:'12 live sessions · 3 milestones', cert:'Project certificate', why:'A full legacy-to-Dataverse migration at volume: mapping, SSIS with KingswaySoft, Azure Data Factory and record-by-record reconciliation.'},
      '301': {code:'DL-301', name:'Dynamics 365 Advanced Integration Program', live:true, fmt:'16 live sessions · 4 milestones', cert:'AZ-204 topics', why:'Azure integration in both directions: Functions, Service Bus, Logic Apps, managed identity, security and monitoring.'},
      '221': {code:'DL-221', name:'Data Engineering Program', live:false, fmt:'12 weeks · 24 sessions', cert:'DP-700', why:'Lakehouse engineering on Microsoft Fabric and Azure Databricks: SQL, Python, PySpark, Delta Lake, Unity Catalog, pipelines and CI/CD.'},
      '311': {code:'DL-311', name:'Power BI and Fabric Analytics Program', live:false, fmt:'8 weeks · 16 sessions', cert:'PL-300 · DP-600', why:'Power Query, star schemas, DAX, row-level security, Direct Lake and enterprise BI on Fabric.'},
      '321': {code:'DL-321', name:'AI Development Program', live:false, fmt:'12 weeks · 24 sessions', cert:'AI-103', why:'Azure OpenAI and AI Foundry, RAG with Azure AI Search, agents with tools and MCP, evaluation, guardrails and LLMOps.'},
      '401': {code:'DL-401', name:'CRM + Data + AI Architect Program', live:false, fmt:'12 weeks · 24 sessions', cert:'AB-100', why:'Design Dynamics 365, Azure integration, a lakehouse and AI agents as one platform, and defend it in architect interviews.'}
    };
    var pick = function (bg, exp, goal) {
      var junior = (exp === '0-2'), senior = (exp === '6-9' || exp === '10+');
      switch (goal) {
        case 'crmdev': return ['101', bg === 'crm' && !junior ? '301' : '201'];
        case 'lowcode': return ['201', '101'];
        case 'integration': return (bg === 'crm' || bg === 'dev') && !junior ? ['301', '321'] : ['101', '301'];
        case 'migration': return ['211', '221'];
        case 'de': return bg === 'crm' ? ['221', '211'] : ['221', '311'];
        case 'bi': return ['311', '221'];
        case 'ai': return bg === 'crm' && junior ? ['201', '321'] : ['321', bg === 'crm' ? '201' : '221'];
        case 'architect':
          if (senior) return ['401', bg === 'crm' ? '301' : '221'];
          return bg === 'crm' ? ['301', '401'] : ['101', '401'];
      }
      return ['101', '201'];
    };
    f.addEventListener('change', function () {
      var v = function (n) { return (f.querySelector('input[name=' + n + ']:checked') || {}).value; };
      var bg = v('bg'), exp = v('exp'), goal = v('goal');
      var out = document.getElementById('finder-result');
      if (!bg || !exp || !goal) return;
      var r = pick(bg, exp, goal), p = P[r[0]], alt = P[r[1]];
      var status = p.live ? '<span class="tag-live">Enrolling now</span>' : '<span class="soon">Opens 2027</span>';
      var cta = p.live
        ? '<a class="btn" href="contact.html">Book a free consultation</a>'
        : '<a class="btn" href="contact.html">Join the waitlist</a>';
      var bridge = (!p.live && alt.live) ? '<p class="note">Start now with ' + alt.code + ' while ' + p.code + ' opens; it builds directly toward it.</p>' : '';
      out.innerHTML = '<p class="prog-code">Best match: ' + p.code + ' ' + status + '</p><h3>' + p.name + '</h3><p>' + p.why + '</p>'
        + '<ul class="finder-facts"><li><b>Format</b> Live online · ' + p.fmt + '</li><li><b>Certification path</b> ' + p.cert + '</li><li><b>Time zones</b> IST sessions; ask for a slot that suits your country</li></ul>'
        + bridge
        + '<p class="note"><b>Also consider:</b> ' + alt.code + ' ' + alt.name + (alt.live ? '' : ' (opens 2027)') + '</p>'
        + '<p class="btn-row">' + cta + ' <a class="btn ghost" href="#roadmap">See the roadmap</a></p>';
      out.hidden = false;
      out.classList.remove('pop'); void out.offsetWidth; out.classList.add('pop');
    });
  }

  /* 5. Mini integration playground */
  var pgEl = document.querySelector('.pg');
  if (pgEl) {
    var st = {}; pgEl.querySelectorAll('.pg-box').forEach(function (b) { st[b.dataset.st] = b; });
    var cnt = {}; pgEl.querySelectorAll('[data-c]').forEach(function (b) { cnt[b.dataset.c] = b; });
    var log = pgEl.querySelector('.pg-log'), resub = pgEl.querySelector('.pg-resub'), bureauBtn = pgEl.querySelector('.pg-bureau');
    var mode = 'sb', bureauUp = true, loans = [], seq = 1001, timer = null, n = { ok: 0, retry: 0, dlq: 0, lost: 0 };
    var bump = function (k) { n[k]++; cnt[k].textContent = n[k]; };
    var say = function (h) { log.innerHTML = h; };
    var place = function (L, where) {
      L.at = where;
      if (where === 'gone') { L.el.classList.add('vanish'); setTimeout(function () { L.el.remove(); }, 600); return; }
      st[where].appendChild(L.el);
      L.el.classList.remove('pop'); void L.el.offsetWidth; L.el.classList.add('pop');
    };
    var badge = function (L) { L.el.querySelector('i').textContent = L.tries ? 'retry ' + L.tries : ''; };
    var tick = function () {
      var busy = false;
      loans.forEach(function (L) {
        if (L.at === 'ok' || L.at === 'gone' || L.at === 'dlq') return;
        busy = true;
        if (L.wait > 0) { L.wait--; return; }
        if (L.at === 'dv') { place(L, mode === 'sb' ? 'q' : 'fn'); L.wait = 0; return; }
        if (L.at === 'q') { place(L, 'fn'); return; }
        if (L.at === 'fn') {
          if (bureauUp) { L.tries = 0; badge(L); place(L, 'ok'); bump('ok'); say('<b>L-' + L.id + '</b> credit check done.'); return; }
          if (L.mode === 'wh') { place(L, 'gone'); bump('lost'); say('<b>L-' + L.id + '</b> vanished. The webhook call failed, and nothing on the form says so.'); return; }
          L.tries++; bump('retry'); badge(L);
          if (L.tries > 3) { L.tries = 0; badge(L); place(L, 'dlq'); bump('dlq'); say('<b>L-' + L.id + '</b> parked in the dead-letter queue after 3 retries. Nothing is lost.'); }
          else { place(L, 'q'); L.wait = Math.pow(2, L.tries - 1); say('Bureau down: <b>L-' + L.id + '</b> back in the queue, retry ' + L.tries + ' after a back-off.'); }
        }
      });
      resub.hidden = !(n.dlq > 0 && loans.some(function (L) { return L.at === 'dlq'; }));
      if (!busy && !loans.some(function (L) { return L.at === 'dlq'; })) { clearInterval(timer); timer = null; }
    };
    var run = function () { if (!timer) timer = setInterval(tick, reduce ? 500 : 750); };
    pgEl.querySelector('.pg-send').addEventListener('click', function () {
      for (var i = 0; i < 5; i++) {
        var el = document.createElement('span'); el.className = 'pg-loan'; el.innerHTML = 'L-' + seq + '<i></i>';
        var L = { id: seq++, el: el, at: null, tries: 0, wait: i, mode: mode };
        loans.push(L); place(L, 'dv');
      }
      say('5 loans saved in Dynamics 365.'); run();
    });
    bureauBtn.addEventListener('click', function () {
      bureauUp = !bureauUp;
      bureauBtn.classList.toggle('up', bureauUp); bureauBtn.setAttribute('aria-pressed', String(!bureauUp));
      bureauBtn.querySelector('b').textContent = bureauUp ? 'Up' : 'Down';
      pgEl.classList.toggle('down', !bureauUp);
      say(bureauUp ? 'Bureau is back. Queued loans go through on their next retry.' : 'Bureau is down. Send some loans and watch each path.');
      run();
    });
    resub.addEventListener('click', function () {
      loans.forEach(function (L) { if (L.at === 'dlq') { L.tries = 0; L.wait = 0; badge(L); place(L, 'q'); } });
      say(bureauUp ? 'Dead letters resubmitted. Zero loss.' : 'Resubmitted, but the bureau is still down, so they will retry again.');
      run();
    });
    pgEl.querySelectorAll('.pg-seg button').forEach(function (b) {
      b.addEventListener('click', function () {
        mode = b.dataset.mode; pgEl.dataset.mode = mode;
        pgEl.querySelectorAll('.pg-seg button').forEach(function (x) { x.classList.toggle('on', x === b); });
        say(mode === 'sb' ? 'Path: Dynamics 365 publishes to a Service Bus queue.' : 'Path: Dynamics 365 calls the Function directly with a webhook. No queue.');
      });
    });
  }
})();
