/* Gerrard Kok — portfolio. Case-study drawer, keyboard navigation, copy email. */
(function () {
  'use strict';

  var PROJECTS = [{"id": "p1", "no": "01", "fill": "#2F4DD0", "on": "#FFFFFF", "ink": "#2F4DD0", "tint": "#E6EAFB", "line": "rgba(255,255,255,.6)", "lineA": "Supply Chain", "lineB": "& Sourcing", "cat": "Sourcing strategy", "title": "Strategic Supplier Network & Cost Optimization", "discipline": "Supply Chain · Sourcing", "short": "Suppliers chosen on landed cost and lead time, not list price.", "desc": "Connecting global suppliers, commercial strategy and logistics into a more efficient and resilient supply chain. From supplier evaluation and price negotiation to landed cost, lead time and shipment planning, every decision contributes to a stronger procurement strategy.", "img": "assets/case1-a.jpg", "alt": "Cargo containers stacked in rows at a port", "img2": "assets/case1-b.jpg", "alt2": "Cardboard boxes shelved on white metal warehouse racking", "role": "Sourcing & vendor strategy", "summary": "Building reliable supplier partnerships through strategic sourcing, commercial negotiation and supplier evaluation. Balancing landed cost, production capabilities, quality requirements and delivery lead times to create a sourcing network that supports sustainable business growth.", "problem": "", "bullets": [{"n": "i", "text": "Global Supplier Sourcing & Evaluation"}, {"n": "ii", "text": "Cost Analysis & Commercial Negotiation"}, {"n": "iii", "text": "Supplier Relationship Management"}, {"n": "iv", "text": "Product Development & Specification Alignment"}, {"n": "v", "text": "Supply Continuity & Risk Mitigation"}, {"n": "vi", "text": "Import & Export Operations"}]}, {"id": "p2", "no": "02", "fill": "#C3E560", "on": "#141414", "ink": "#4F6B0C", "tint": "#EEF6D8", "line": "rgba(20,20,20,.45)", "lineA": "Digital", "lineB": "Transformation", "cat": "Digital innovation", "title": "Building Smarter Systems & Digital Workflows", "discipline": "Digital Transformation", "short": "Integration, automation and AI, pointed at the work still done by hand.", "desc": "Turning operational challenges into digital opportunities. Exploring how AI, automation and connected systems can simplify complex workflows, improve data visibility and empower teams to work smarter. Bridging business requirements with technology to create practical solutions that drive efficiency and scalability.", "img": "assets/case2-a.jpg", "alt": "A wall of monitors showing live operational dashboards", "img2": "assets/case2-b.jpg", "alt2": "Printed sticky notes grouped across a planning board", "role": "Programme lead", "summary": "Transforming traditional business processes through system integration, workflow automation and AI-powered solutions. From ERP and warehouse management concepts to intelligent document processing and operational dashboards, focusing on building connected systems that reduce manual work and enable better decision-making.", "problem": "", "bullets": [{"n": "i", "text": "Business Process Optimization"}, {"n": "ii", "text": "AI & Intelligent Automation"}, {"n": "iii", "text": "ERP, WMS & System Integration"}, {"n": "iv", "text": "Data Analytics & Business Intelligence"}, {"n": "v", "text": "Digital Workflow & Solution Development"}]}, {"id": "p3", "no": "03", "fill": "#F2B33D", "on": "#141414", "ink": "#8A5A00", "tint": "#FBEBCB", "line": "rgba(20,20,20,.45)", "lineA": "Operation", "lineB": "Management", "cat": "Operational excellence", "title": "Driving Efficiency Through Operational Excellence", "discipline": "Operation Management", "short": "Daily operations held steady while the long-term improvements land.", "desc": "Turning business objectives into coordinated execution. Managing people, processes and resources across multiple functions to ensure operational efficiency, service reliability and business continuity. Balancing daily operations with long-term improvements to keep the business moving forward.", "img": "assets/case3-a.jpg", "alt": "Workers moving through the aisles of a high-racked distribution centre", "img2": "assets/case3-b.jpg", "alt2": "A forklift parked in an aisle between tall pallet racking in a warehouse", "role": "Senior Operations", "summary": "Overseeing day-to-day operations across logistics, procurement, administration and cross-functional teams. Identifying operational gaps, improving workflows and strengthening coordination between departments to enhance productivity, control costs and deliver consistent results.", "problem": "", "bullets": [{"n": "i", "text": "End-to-End Operations Management"}, {"n": "ii", "text": "Import & Export Logistics Coordination"}, {"n": "iii", "text": "Cross-Functional Team Leadership"}, {"n": "iv", "text": "Process Improvement & SOP Development"}, {"n": "v", "text": "Cost Control & Operational Efficiency"}, {"n": "vi", "text": "Project Planning & Execution"}]}, {"id": "p4", "no": "04", "fill": "#E85C3F", "on": "#141414", "ink": "#B23A20", "tint": "#FCE7E1", "line": "rgba(20,20,20,.45)", "lineA": "Creative Design", "lineB": "& Innovation", "cat": "Design & creative innovation", "title": "Turning Ideas Into Creative Experiences", "discipline": "Creative Design & Innovation", "short": "Ideas made visible, from packaging through to interface.", "desc": "Exploring the intersection of creativity, design and technology. Transforming ideas into meaningful visual experiences through innovative thinking, design experimentation and digital creativity. Combining aesthetics with functionality to create solutions that are engaging, intuitive and purposeful.", "img": "assets/case4-a.jpg", "alt": "A colour swatch book, paper colour chips and an iPad showing palette sketches laid out on a designer’s desk", "img2": "assets/case4-b.jpg", "alt2": "A photography studio set with a pink backdrop and a yellow chair", "role": "Creative direction & design", "summary": "Bringing concepts to life through visual design, product presentation and digital experiences. From packaging and product design to website interfaces, interactive elements and creative content, exploring new ways to communicate ideas, solve problems and enhance user experiences.", "problem": "", "bullets": [{"n": "i", "text": "Visual & Graphic Design"}, {"n": "ii", "text": "UI/UX & Digital Experience Design"}, {"n": "iii", "text": "Creative Concept Development"}, {"n": "iv", "text": "Product & Packaging Design"}, {"n": "v", "text": "E-commerce Design & Interaction"}, {"n": "vi", "text": "AI-Assisted Design & Creative Exploration"}]}, {"id": "p5", "no": "05", "fill": "#BFB4E8", "on": "#141414", "ink": "#5A42A8", "tint": "#EAE5F8", "line": "rgba(20,20,20,.45)", "lineA": "Digital", "lineB": "Commerce", "cat": "E-commerce & digital business", "title": "Creating Smarter Digital Commerce Experiences", "discipline": "Digital Commerce", "short": "Storefronts built to convert, and to run without hand-work.", "desc": "Connecting technology, commerce and customer experience to create better digital buying journeys. Exploring how e-commerce platforms, digital tools and customer-centric experiences can transform traditional business models, streamline online operations and unlock new growth opportunities.", "img": "assets/case5-a.jpg", "alt": "A point-of-sale terminal on a marble counter", "img2": "assets/case5-b.jpg", "alt2": "Interior of a store with a wooden arched ceiling", "role": "Commerce & project lead", "summary": "Developing and optimizing e-commerce platforms through thoughtful website architecture, product organization, user experience design and digital commerce strategies. Combining platform capabilities, automation and customer insights to build seamless shopping experiences and more efficient online business operations.", "problem": "", "bullets": [{"n": "i", "text": "E-commerce Platform Development & Optimization"}, {"n": "ii", "text": "Website Architecture & User Experience"}, {"n": "iii", "text": "Product Catalog & Collection Management"}, {"n": "iv", "text": "Online Merchandising & Conversion Optimization"}, {"n": "v", "text": "E-commerce Automation & Platform Integration"}, {"n": "vi", "text": "Digital Sales & Customer Experience"}]}];
  var EMAIL = 'kok_gerrard@hotmail.com';
  var mount = document.getElementById('drawerMount');
  var open = null;
  var lastFocus = null;

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function drawerHTML(i) {
    var c = PROJECTS[i];
    var n = PROJECTS.length;
    var prev = PROJECTS[(i - 1 + n) % n];
    var next = PROJECTS[(i + 1) % n];
    var label = c.problemLabel || 'Key focus areas';
    var bullets = (c.bullets || []).map(function (b) {
      return '<div style="display:grid;grid-template-columns:36px 1fr;gap:16px;border-top:1px solid rgba(20,20,20,.14);padding:16px 0">'
           +   '<span class="mono" style="font-size:11px;color:' + c.ink + '">' + esc(b.n) + '</span>'
           +   '<span style="font-size:16px;line-height:1.65;color:#3A3832">' + esc(b.text) + '</span>'
           + '</div>';
    }).join('');
    var prose = c.problem
      ? '<p style="font-size:17px;line-height:1.7;max-width:54ch">' + esc(c.problem) + '</p>' : '';

    return '<div style="position:fixed;inset:0;z-index:70">'
      + '<button class="scrim" type="button" aria-label="Close case study" data-close style="position:absolute;inset:0;width:100%;height:100%;background:rgba(20,20,20,.38);cursor:default"></button>'
      + '<div class="drawer" role="dialog" aria-modal="true" aria-label="' + esc(c.title) + '" tabindex="-1" style="position:absolute;top:0;right:0;height:100%;width:min(780px,95vw);background:#F4F3F0;overflow-y:auto;outline:none">'
      +   '<div class="drawerHead" style="position:sticky;top:0;z-index:2;display:flex;align-items:center;justify-content:space-between;gap:16px;background:' + c.fill + ';color:' + c.on + ';padding:14px 44px">'
      +     '<span class="mono" style="font-size:11px;letter-spacing:.14em">' + esc(c.no) + ' / ' + n + '</span>'
      +     '<div style="display:flex;align-items:center;gap:8px">'
      +       '<button type="button" data-step="-1" aria-label="Previous project" style="display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border-radius:999px;border:1.5px solid ' + c.line + ';font-size:14px">&#8592;</button>'
      +       '<button type="button" data-step="1" aria-label="Next project" style="display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;border-radius:999px;border:1.5px solid ' + c.line + ';font-size:14px">&#8594;</button>'
      +       '<button type="button" data-close style="display:inline-flex;align-items:center;min-height:44px;margin-left:6px;padding:0 20px;border-radius:999px;border:1.5px solid ' + c.line + ';font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:500">Close<span class="escHint"> &middot; Esc</span></button>'
      +     '</div>'
      +   '</div>'
      +   '<div class="drawerPad" style="padding:52px 44px 88px">'
      +     '<p class="meta" style="color:' + c.ink + '">' + esc(c.discipline) + '</p>'
      +     '<h3 class="ar" style="margin-top:18px;font-size:clamp(30px,4vw,50px);line-height:.98">' + esc(c.title) + '</h3>'
      +     '<p style="margin-top:22px;font-size:16px;line-height:1.75;color:#3A3832;max-width:54ch">' + esc(c.summary) + '</p>'
      +     '<div style="display:flex;flex-wrap:wrap;gap:8px;margin:30px 0 40px">'
      +       '<span class="badge" style="background:' + c.tint + ';color:' + c.ink + '">' + esc(c.role) + '</span>'
      +     '</div>'
      +     '<div class="fr" style="height:330px"><img class="ph" src="' + esc(c.img) + '" alt="' + esc(c.alt) + '"></div>'
      +     '<p class="meta" style="margin:48px 0 12px;color:' + c.ink + '">' + esc(label) + '</p>'
      +     prose + bullets
      +     '<div class="fr" style="height:290px;margin-top:46px"><img class="ph" src="' + esc(c.img2) + '" alt="' + esc(c.alt2) + '"></div>'
      +     '<div style="display:flex;justify-content:space-between;gap:16px;border-top:1px solid rgba(20,20,20,.14);margin-top:56px;padding-top:20px">'
      +       '<button class="meta" type="button" data-step="-1" style="min-height:44px;max-width:45%">&#8592; ' + esc(prev.title) + '</button>'
      +       '<button class="meta" type="button" data-step="1" style="min-height:44px;max-width:45%;text-align:right">' + esc(next.title) + ' &#8594;</button>'
      +     '</div>'
      +   '</div>'
      + '</div></div>';
  }

  function render() {
    if (open === null) {
      mount.innerHTML = '';
      document.body.style.overflow = '';
      if (lastFocus) { lastFocus.focus(); lastFocus = null; }
      return;
    }
    mount.innerHTML = drawerHTML(open);
    document.body.style.overflow = 'hidden';
    var d = mount.querySelector('.drawer');
    if (d) { d.scrollTop = 0; d.focus(); }
  }

  function show(i) {
    if (open === null) lastFocus = document.activeElement;
    open = i;
    render();
  }
  function close() { open = null; render(); }
  function step(d) {
    if (open === null) return;
    show((open + d + PROJECTS.length) % PROJECTS.length);
  }

  /* Two buttons carry this now -- the one in the top bar and the one on the
     back of the share card -- so it lives in one place. */
  function copyEmail(btn) {
    var done = function () {
      btn.textContent = 'Email copied';
      setTimeout(function () { btn.textContent = 'Contact me'; }, 1800);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(EMAIL).then(done, function () {
        window.location.href = 'mailto:' + EMAIL;
      });
    } else {
      window.location.href = 'mailto:' + EMAIL;
    }
  }

  /* The share button hands the page to the OS share sheet where there is
     one, and otherwise copies the link. Either way what gets shared is the
     canonical URL, not whatever query string the tab happens to carry. */
  function shareSite(btn) {
    var link = document.querySelector('link[rel="canonical"]');
    var url = (link && link.href) || (location.origin + location.pathname);
    var label = btn.querySelector('[data-sharelabel]');
    function flash(t) {
      if (label) {
        label.textContent = t;
        setTimeout(function () { label.textContent = 'Share'; }, 1800);
        return;
      }
      // The icon on the front has no room for a word, so it swaps the arrow
      // for a tick. Only on success -- a tick after a failed copy would lie.
      if (t !== 'Link copied') return;
      btn.classList.add('ok');
      setTimeout(function () { btn.classList.remove('ok'); }, 1800);
    }
    if (navigator.share) {
      // Dismissing the sheet rejects, which is not an error worth reporting.
      navigator.share({ title: 'Gerrard Kok',
                        text: 'Supply Chain \u00b7 Operations \u00b7 Digital Commerce',
                        url: url }).catch(function () { });
      return;
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(function () { flash('Link copied'); }, fallback);
    } else {
      fallback();
    }
    function fallback() {
      // execCommand is gone from the spec but still works where the async
      // clipboard is blocked, which is the only case that reaches here.
      var ta = document.createElement('textarea');
      ta.value = url;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:0;left:-9999px';
      document.body.appendChild(ta);
      ta.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (err) { }
      document.body.removeChild(ta);
      flash(ok ? 'Link copied' : url.replace(/^https?:\/\//, ''));
    }
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest ? e.target.closest('[data-case],[data-close],[data-step],#copyBtn') : null;
    if (!t) return;
    if (t.id === 'copyBtn') { e.preventDefault(); copyEmail(t); return; }
    if (t.hasAttribute('data-case')) { e.preventDefault(); show(parseInt(t.getAttribute('data-case'), 10)); return; }
    if (t.hasAttribute('data-close')) { e.preventDefault(); close(); return; }
    if (t.hasAttribute('data-step')) { e.preventDefault(); step(parseInt(t.getAttribute('data-step'), 10)); }
  });

  document.addEventListener('keydown', function (e) {
    if (open === null) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); step(-1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); step(1); }
  });

  /* ---------------------------------------------------------- share card
     The arrow in the top bar opens a card: its front repeats what the page's
     own og:image shows, its back carries the contact rows, and a click turns
     it over. Unlike the drawer, nothing about it varies, so it ships in the
     page hidden and this only shows and flips it. */
  (function () {
    var wrap = document.getElementById('cardMount');
    var frame = document.getElementById('shareCard');
    if (!wrap || !frame) return;
    var returnTo = null;

    function openCard() {
      // Both this and the drawer lock the page's scroll, so they must never
      // be open together -- otherwise whichever closes first unlocks it.
      if (open !== null) close();
      returnTo = document.activeElement;
      frame.classList.remove('flipped');
      wrap.hidden = false;
      document.body.style.overflow = 'hidden';
      try { frame.focus(); } catch (err) { }
    }
    function closeCard() {
      wrap.hidden = true;
      frame.classList.remove('flipped');
      document.body.style.overflow = '';
      // Send the keyboard back to the arrow that opened this, not to the top
      // of the document.
      if (returnTo) { try { returnTo.focus(); } catch (err) { } returnTo = null; }
    }

    document.addEventListener('click', function (e) {
      var t = e.target.closest
        ? e.target.closest('#cardOpen,[data-cardclose],[data-cardflip],[data-share]') : null;
      if (!t) return;
      e.preventDefault();
      if (t.id === 'cardOpen') { openCard(); return; }
      if (t.hasAttribute('data-cardclose')) { closeCard(); return; }
      if (t.hasAttribute('data-share')) { shareSite(t); return; }
      frame.classList.toggle('flipped');
    });

    document.addEventListener('keydown', function (e) {
      if (wrap.hidden) return;
      if (e.key === 'Escape') { e.preventDefault(); closeCard(); }
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        e.preventDefault(); frame.classList.toggle('flipped');
      }
    });
  })();

  /* Swiping sideways moves between cases. The guards matter: the drawer
     scrolls vertically, so only a clearly horizontal gesture counts. */
  (function () {
    var x0 = null, y0 = 0, t0 = 0;
    document.addEventListener('touchstart', function (e) {
      if (open === null || e.touches.length !== 1) { x0 = null; return; }
      x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; t0 = Date.now();
    }, { passive: true });
    document.addEventListener('touchend', function (e) {
      if (open === null || x0 === null) return;
      var t = e.changedTouches[0];
      var dx = t.clientX - x0, dy = t.clientY - y0;
      x0 = null;
      if (Date.now() - t0 > 700) return;              /* a slow drag is not a swipe */
      if (Math.abs(dx) < 60) return;                  /* too short to be deliberate */
      if (Math.abs(dx) < Math.abs(dy) * 1.6) return;  /* mostly vertical: let it scroll */
      step(dx < 0 ? 1 : -1);
    }, { passive: true });
  })();
  /* ---- hero loop ------------------------------------------------------
     The clip is 2.6 MB against the 311 KB the still figure costs, so it is
     never on the critical path: it is fetched after load, and only then.
     Two gates before it is shown at all:
       - Save-Data, or reduced motion, means we leave the still figure alone.
       - WebKit plays VP9 but drops its alpha, which would paint a black
         rectangle where the figure should be. There is no query for that,
         so we draw one frame to a canvas and read a corner pixel: if it
         came back opaque, the alpha was dropped and we keep the stills. */
  (function () {
    var box = document.querySelector('.gkchar');
    var vid = box && box.querySelector('.gkvid');
    if (!vid || !vid.querySelector('source')) return;

    var mq = window.matchMedia;
    if (mq && mq('(prefers-reduced-motion: reduce)').matches) return;
    var conn = navigator.connection || navigator.webkitConnection;
    if (conn && conn.saveData) return;

    function alphaSurvives() {
      try {
        var c = document.createElement('canvas');
        c.width = c.height = 24;
        var x = c.getContext('2d');
        x.clearRect(0, 0, 24, 24);
        x.drawImage(vid, 0, 0, 24, 24);
        /* the top-left corner is empty in every frame of the source */
        return x.getImageData(1, 1, 1, 1).data[3] < 200;
      } catch (e) {
        return false;                   /* tainted or unreadable: do not risk it */
      }
    }

    function start() {
      vid.addEventListener('loadeddata', function () {
        /* The HEVC file is only ever chosen by a decoder that composites its
           alpha, so probing it would risk rejecting a clip that is perfectly
           fine. The canvas check is for the WebM path, where a browser may
           play the video and quietly drop its transparency. */
        var isHevc = /\.mov($|\?)/.test(vid.currentSrc || '');
        if (!isHevc && !alphaSurvives()) return;
        var p = vid.play();
        if (p && p.then) p.then(function () { box.classList.add('vid-on'); }, function () {});
        else box.classList.add('vid-on');
      }, { once: true });
      var srcs = vid.querySelectorAll('source'), i;
      for (i = 0; i < srcs.length; i++) srcs[i].src = srcs[i].dataset.src;
      vid.preload = 'auto';
      vid.load();
    }

    if (document.readyState === 'complete') setTimeout(start, 700);
    else window.addEventListener('load', function () { setTimeout(start, 700); });
  })();
  /* ---- custom cursor --------------------------------------------------
     Built in script, not markup, so a browser with JS off keeps its own
     pointer rather than losing it to the cursor:none rule -- that rule is
     only applied once this element exists to replace it. */
  (function () {
    if (!window.matchMedia) return;
    if (!matchMedia('(hover:hover) and (pointer:fine)').matches) return;
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    var el = document.createElement('div');
    el.className = 'gkcursor';
    el.setAttribute('aria-hidden', 'true');
    el.appendChild(document.createElement('i'));
    document.body.appendChild(el);
    document.documentElement.classList.add('gkcur');

    var x = 0, y = 0, frame = null;
    function paint() {
      frame = null;
      el.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
    }
    document.addEventListener('mousemove', function (e) {
      x = e.clientX; y = e.clientY;
      if (el.className.indexOf(' on') === -1) el.classList.add('on');
      /* one paint per frame however fast the pointer reports */
      if (!frame) frame = requestAnimationFrame(paint);
    }, { passive: true });

    document.addEventListener('mouseleave', function () { el.classList.remove('on'); });
    document.addEventListener('mouseenter', function () { el.classList.add('on'); });
    document.addEventListener('mousedown', function () { el.classList.add('down'); }, { passive: true });
    document.addEventListener('mouseup', function () { el.classList.remove('down'); }, { passive: true });

    /* Pick the disc colour by contrast, the same test the palette uses to
       decide between white and ink text on a discipline fill. Brightness
       alone gets the orange and lime chips wrong: they are dark enough to
       trip a luminance threshold but still read as light surfaces. */
    function chan(c) {
      c /= 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    }
    function relLum(c) {
      return 0.2126 * chan(c[0]) + 0.7152 * chan(c[1]) + 0.0722 * chan(c[2]);
    }
    function ratio(a, b) {
      return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    }
    var L_WHITE = 1, L_GREY = relLum([100, 100, 100]), GROUND = [244, 243, 240];

    /* Composite every translucent background down to the page colour. The nav
       pill is half-transparent dark over the page, so its painted colour is
       nothing like its own backgroundColor. */
    function paintedBg(node) {
      var stack = [], n = node, m, s;
      while (n && n.nodeType === 1 && n !== document.documentElement) {
        s = getComputedStyle(n).backgroundColor;
        m = s && s.match(/^rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)$/);
        if (m) {
          var a = m[4] === undefined ? 1 : parseFloat(m[4]);
          if (a > 0) {
            stack.push([+m[1], +m[2], +m[3], a]);
            if (a === 1) break;
          }
        }
        n = n.parentElement;
      }
      var out = GROUND.slice();
      for (var i = stack.length - 1; i >= 0; i--) {
        var t = stack[i], a = t[3];
        out = [t[0]*a + out[0]*(1-a), t[1]*a + out[1]*(1-a), t[2]*a + out[2]*(1-a)];
      }
      return out;
    }

    function retint(target) {
      var L = relLum(paintedBg(target));
      el.classList.toggle('ondark', ratio(L_WHITE, L) > ratio(L_GREY, L));
    }

    var SEL = 'a,button,[role="button"],input,textarea,select,summary,label';
    document.addEventListener('mouseover', function (e) {
      if (e.target.closest && e.target.closest(SEL)) el.classList.add('link');
      retint(e.target);
    }, { passive: true });
    document.addEventListener('mouseout', function (e) {
      if (e.target.closest && e.target.closest(SEL)) el.classList.remove('link');
    }, { passive: true });
  })();
})();
