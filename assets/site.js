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

  /* 3. Interactive architecture diagram */
  var info = {
    'Copilot Studio': ['AI agents on CRM data', 'Agents grounded on Dataverse that act only through approved Custom APIs.', 'use-cases.html'],
    'Azure OpenAI': ['AI with your own data', 'Retrieval over CRM records and documents, with security and cost controls.', 'use-cases.html'],
    'Dynamics 365': ['The CRM apps', 'Sales and service apps designed around how your teams really work.', 'services.html'],
    'Dataverse': ['The data platform at the centre', 'Data model, security, plugins and Custom APIs: where business rules must live.', 'use-cases.html'],
    'Power Automate': ['Process automation', 'Long-running business processes that do not belong in code.', 'services.html'],
    'Service Bus': ['Reliable messaging', 'No lost messages: retries and dead-letter queues between Dynamics 365 and other systems.', 'use-cases.html'],
    'Azure Functions': ['Integration logic in Azure', 'Heavy or long-running work moved out of plugins, secured with managed identity.', 'use-cases.html'],
    'Data Factory': ['Data pipelines', 'Brings ERP, legacy and file data into the lake next to CRM data, at volume, reconciled record by record.', 'use-cases.html'],
    'AI Foundry': ['Build and govern AI', 'Models, agents and evaluations managed in one place, with security built in.', 'services.html'],
    'Data Lake': ['One copy of the truth', 'CRM history stored in open formats, ready for analytics and AI.', 'services.html'],
    'Lakehouse': ['Analytics-ready data', 'Dataverse tables land here through Fabric Link (no copy jobs), then bronze, silver and gold layers turn them into trusted tables.', 'services.html'],
    'Power BI': ['Insight for the business', 'Reports straight on Dataverse for live views, or on the lakehouse for history and heavy analytics.', 'services.html']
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
        svg.querySelectorAll('.node').forEach(function (x) { x.classList.remove('active'); });
        g.classList.add('active');
        cap.innerHTML = '<b>' + d[0] + '</b> ' + d[1] + ' <a href="' + d[2] + '">Learn more &rarr;</a>';
        cap.classList.add('on');
      };
      g.addEventListener('mouseenter', show); g.addEventListener('focus', show); g.addEventListener('click', show);
    });
    svg.addEventListener('mouseleave', function () {
      svg.querySelectorAll('.node').forEach(function (x) { x.classList.remove('active'); });
      cap.innerHTML = defaultCap; cap.classList.remove('on');
    });
  }

  /* 4. Program finder */
  var f = document.getElementById('finder');
  if (f) {
    f.addEventListener('change', function () {
      var exp = (f.querySelector('input[name=exp]:checked') || {}).value;
      var goal = (f.querySelector('input[name=goal]:checked') || {}).value;
      var out = document.getElementById('finder-result');
      if (!exp || !goal) return;
      var P = {
        '101': ['DL-101', 'Dynamics 365 CE Developer Program', 'DL-101 builds the full developer skill set on one realistic project, then gets you interview-ready with your project story and mock interviews.'],
        '201': ['DL-201', 'Power Platform and Copilot Studio Program', 'DL-201 teaches you to deliver with low code: Dataverse, Power Automate, Power Pages and Copilot Studio agents, aligned to PL-200.'],
        '211': ['DL-211', 'CRM Data Migration Program', 'DL-211 takes you through a full legacy-to-Dataverse migration at volume: mapping, SSIS with KingswaySoft, ADF and reconciliation.'],
        '301': ['DL-301', 'Dynamics 365 Advanced Integration Program', 'You already know the platform. DL-301 takes you into Azure integration in both directions, security and monitoring.'],
        '401': ['DL-401', 'CRM + Data + AI Architect Program (opens 2027)', 'DL-401 is built for architect moves. Until it opens, DL-301 is the best step, and we can talk through an architect plan on a free call.']
      };
      var k;
      if (goal === 'consultant') k = '201';
      else if (goal === 'migration') k = '211';
      else if (goal === 'architect') k = (exp === '5-8' || exp === '8+') ? '401' : '301';
      else if (goal === 'integration') k = '301';
      else k = (exp === '0-2' || exp === '2-4') ? '101' : '301';
      var p = P[k];
      out.innerHTML = '<span class="prog-code">Recommended: ' + p[0] + '</span><h3>' + p[1] + '</h3><p>' + p[2] + '</p>'
        + '<p class="btn-row"><a class="btn" href="contact.html">Book a free guidance call</a> <a class="btn ghost" href="#roadmap">See the roadmap</a></p>';
      out.hidden = false;
      out.classList.remove('pop'); void out.offsetWidth; out.classList.add('pop');
    });
  }
})();
