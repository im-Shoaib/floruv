/* Floruv Assistant — knowledge-base chat widget.
   Answers from Floruv's own site content; no third-party AI service,
   no cookies, conversation lives only in this page session. */
(function () {
  "use strict";
  var root = document.getElementById("floruv-chat");
  if (!root) return;
  var cfg = root.dataset;
  var AUDIT = cfg.audit, PRICING = cfg.pricing, CONTACT = cfg.contact,
      BOOKED = cfg.booked, SERVICES = cfg.services, WHITE = cfg.white,
      EMAIL = cfg.email, KEY = cfg.key, ENDPOINT = cfg.endpoint;

  root.innerHTML =
    '<button type="button" class="fc-launcher" aria-expanded="false" aria-controls="fc-panel" aria-label="Open Floruv assistant chat">' +
      '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.5 8.5 0 0 1-8.5 8.5c-1.5 0-3-.4-4.2-1.1L3 20l1.1-5.3A8.5 8.5 0 1 1 21 11.5z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/></svg>' +
      '<span>Ask Floruv</span></button>' +
    '<section class="fc-panel" id="fc-panel" role="dialog" aria-modal="false" aria-labelledby="fc-title" hidden>' +
      '<header class="fc-head"><div class="fc-avatar" aria-hidden="true">F</div>' +
        '<div class="fc-head-text"><strong id="fc-title">Floruv Assistant</strong>' +
        '<small>Instant answers · a human replies by email</small></div>' +
        '<button type="button" class="fc-close" aria-label="Close chat">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header>' +
      '<div class="fc-msgs" role="log" aria-live="polite" aria-label="Chat messages"></div>' +
      '<div class="fc-chips" aria-label="Suggested questions"></div>' +
      '<form class="fc-form"><label class="visually-hidden" for="fc-input">Type your message</label>' +
        '<input id="fc-input" type="text" autocomplete="off" maxlength="500" placeholder="Ask about pricing, services…">' +
        '<button type="submit" aria-label="Send message">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/></svg></button></form>' +
      '<p class="fc-note">Automated assistant — answers come from our website content. Prefer email? <a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>' +
    '</section>';

  var launcher = root.querySelector(".fc-launcher"),
      panel = root.querySelector(".fc-panel"),
      msgs = root.querySelector(".fc-msgs"),
      chipsBox = root.querySelector(".fc-chips"),
      form = root.querySelector(".fc-form"),
      input = root.querySelector("#fc-input"),
      started = false, lead = null, transcript = [];

  var CHIPS = ["How much does it cost?", "What is the Booked-Job System?",
               "Do you work with my industry?", "How long does it take?",
               "Get my free audit", "Talk to a human"];

  function esc(s) {
    return s.replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function scrollDown() { msgs.scrollTop = msgs.scrollHeight; }
  function addMsg(html, who) {
    var d = document.createElement("div");
    d.className = "fc-msg fc-" + who;
    d.innerHTML = html;
    msgs.appendChild(d); scrollDown();
    transcript.push((who === "user" ? "Visitor: " : "Assistant: ") +
      d.textContent.replace(/\s+/g, " ").trim());
    return d;
  }
  function botReply(html, chips) {
    var t = document.createElement("div");
    t.className = "fc-msg fc-bot fc-typing";
    t.setAttribute("aria-hidden", "true");
    t.innerHTML = "<span></span><span></span><span></span>";
    msgs.appendChild(t); scrollDown();
    setTimeout(function () {
      t.remove(); addMsg(html, "bot"); showChips(chips);
    }, 550);
  }
  function showChips(list) {
    chipsBox.innerHTML = "";
    (list || CHIPS).forEach(function (label) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "fc-chip"; b.textContent = label;
      b.addEventListener("click", function () { handle(label); });
      chipsBox.appendChild(b);
    });
  }
  function link(href, text) { return '<a href="' + href + '">' + text + "</a>"; }

  /* ---------- knowledge base ---------- */
  var KB = [
    { k: ["price", "pricing", "cost", "much", "charge", "fee", "budget", "quote", "package", "plan", "monthly", "per month"],
      a: function () { return "Straight pricing, no surprises:<br><strong>Launch</strong> — $995 setup + $149/mo<br>" +
        "<strong>Growth</strong> — $1,295 setup + $297/mo<br><strong>Scale</strong> — $2,995 setup + $497/mo<br>" +
        "Your final price is confirmed in a written quote before we start. See " + link(PRICING, "full pricing") +
        ", or start with a " + link(AUDIT, "free Lead Leak Audit") + " and we'll recommend the right fit."; } },
    { k: ["booked-job", "booked job", "system", "missed call", "missed-call", "text back", "text-back", "lead", "leads", "follow-up", "follow up", "reviews"],
      a: function () { return "The <strong>Booked-Job System</strong> is our main offer for home service businesses: a conversion website, " +
        "Google Business Profile foundation, review requests, missed-call text-back, instant lead follow-up and monthly reporting — " +
        "one system so enquiries turn into booked jobs instead of leaking away. Details: " + link(BOOKED, "Booked-Job System") + "."; } },
    { k: ["hvac", "plumb", "roof", "electric", "dental", "dentist", "clinic", "salon", "restaurant", "contractor", "cleaning", "landscap", "law", "legal", "real estate", "auto", "industry", "industries", "niche", "business type"],
      a: function () { return "We build mainly for high-ticket local services — HVAC, plumbing, roofing and electrical first, " +
        "plus dental, clinics, salons, restaurants, contractors, cleaning, landscaping, law firms, real estate and auto repair. " +
        "If your business wins work from calls and quote requests, the system fits. Tell me your trade and I'll point you to the right page — " +
        "or grab a " + link(AUDIT, "free audit") + " and we'll check your current setup."; } },
    { k: ["long", "timeline", "weeks", "fast", "quickly", "deadline", "when", "start"],
      a: function () { return "Most small business websites go live in <strong>2 to 4 weeks</strong>, depending on pages and how quickly " +
        "content and approvals come in. A single landing page is typically about a week. We share progress every week, and your timeline " +
        "is agreed in writing before we start."; } },
    { k: ["audit", "free", "check my", "leak"],
      a: function () { return "The <strong>Free Lead Leak Audit</strong> checks your website, Google profile, reviews and lead follow-up by hand, " +
        "then emails you a short report — the leaks we found, in order, with the fix for each — usually within two business days. " +
        link(AUDIT, "Get my free audit") + ", or leave your details here and we'll set it up."; },
      chips: ["Leave my details", "How much does it cost?", "What is the Booked-Job System?"] },
    { k: ["white label", "white-label", "agency", "agencies", "partner", "resell", "fulfil", "fulfill", "outsource", "subcontract"],
      a: function () { return "Yes — our second lane is <strong>white-label development for US, UK and EU agencies</strong>: Laravel, React, " +
        "WordPress, landing pages and automation under your brand, NDA-friendly, no end-client contact, starting with a fixed-price paid pilot. " +
        "Details: " + link(WHITE, "white-label development") + "."; } },
    { k: ["laravel", "php", "react", "wordpress", "web app", "dashboard", "portal", "saas", "custom", "develop", "code", "api"],
      a: function () { return "We build custom web apps, dashboards and portals (React/Next.js), Laravel &amp; PHP applications, and WordPress sites. " +
        "Custom web app projects start from $1,499; out-of-scope Laravel/PHP work is $75/hr, always quoted first. " +
        "See " + link(SERVICES, "all services") + " for the full list."; } },
    { k: ["chatbot", "ai", "automation", "automatic", "bot", "assistant"],
      a: function () { return "The AI assistant is included in the <strong>Growth ($1,295 + $297/mo)</strong> and <strong>Scale ($2,995 + $497/mo)</strong> " +
        "Booked-Job System plans — it answers questions and captures leads 24/7. Missed-call text-back and instant follow-up are in every plan, " +
        "including Launch; quote follow-up and review requests come with Growth. (This chat is a small example of the idea.) " +
        "See " + link(SERVICES, "AI Chatbots &amp; Automation") + "."; } },
    { k: ["landing page", "ads", "campaign", "product launch", "conversion"],
      a: function () { return "We build <strong>conversion landing pages</strong> for ads and product launches — one focused page with the offer, " +
        "proof, lead form or booking, fast load and tracking. It's included in the Booked-Job System (from $995 setup) or quoted standalone " +
        "at a fixed price; booking integration is a $99 add-on."; } },
    { k: ["seo", "google", "maps", "rank", "ranking", "search", "found", "profile", "gbp"],
      a: function () { return "Local SEO is part of the system: Google Business Profile setup and optimisation, local service pages and a review " +
        "strategy so nearby customers find you first. We don't promise rankings — nobody honest can — but we build the foundation properly " +
        "and report monthly. It's included from the Growth package ($1,295 + $297/mo)."; } },
    { k: ["redesign", "old website", "outdated", "slow website", "rebuild", "revamp"],
      a: function () { return "We redesign outdated, slow websites into fast, modern ones without losing your Google rankings — redirects, " +
        "structure and content are handled carefully. Most redesigns take 2 to 5 weeks. A " + link(AUDIT, "free audit") +
        " is a good first step to see what's actually leaking."; } },
    { k: ["care", "maintenance", "hosting", "updates", "backup", "security", "support plan"],
      a: function () { return "Website care is included in every package: hosting, updates, backups, security checks, small edits and monthly " +
        "reporting — from $149/mo on Launch. One flat fee, cancel any time."; } },
    { k: ["who", "about", "team", "where", "located", "based", "country", "pakistan", "trust", "experience", "reviews", "rating", "projects", "portfolio", "work"],
      a: function () { return "Floruv is a web design and lead-capture agency serving clients in the US, UK and EU. Our proof, plainly: " +
        "a <strong>4.9/5 client rating</strong> and <strong>500+ projects</strong> across freelance and direct client work. " +
        "You get one point of contact and weekly updates — no chasing."; } },
    { k: ["guarantee", "guaranteed", "promise", "results", "roi", "return"],
      a: function () { return "Honest answer: we don't guarantee rankings, leads or revenue — anyone who does is guessing with your money. " +
        "What we guarantee is the system itself, built properly and reported monthly, with pricing agreed in writing up front."; } },
    { k: ["payment", "pay", "deposit", "upfront", "invoice", "contract", "cancel"],
      a: function () { return "Website projects are typically <strong>50% upfront, 50% before launch</strong>. Monthly services are billed monthly " +
        "and can be cancelled at any time. Scope, timeline and price are all in the written quote before you commit."; } },
    { k: ["human", "person", "talk", "call", "phone", "email", "contact", "speak", "real"],
      a: function () { return "Of course — a human reads every message. Leave your name and email here and we'll reply, usually within one " +
        "business day. You can also email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> or use the " + link(CONTACT, "contact page") + "."; },
      chips: ["Leave my details", "Get my free audit", "How much does it cost?"] },
    { k: ["hello", "hi", "hey", "salam", "assalam"],
      a: function () { return "Hello! Ask me about pricing, the Booked-Job System, timelines or your industry — or tap a suggestion below."; } },
    { k: ["thank", "thanks", "great", "perfect", "ok", "okay"],
      a: function () { return "You're welcome. If you'd like, I can take your details for a free Lead Leak Audit — no obligation."; },
      chips: ["Leave my details", "Get my free audit", "How much does it cost?"] }
  ];

  function answer(q) {
    var s = " " + q.toLowerCase().replace(/[^a-z0-9\s-]/g, " ") + " ", best = null, bestScore = 0;
    KB.forEach(function (item) {
      var score = 0;
      item.k.forEach(function (kw) {
        var hit = kw.length <= 2 ? s.indexOf(" " + kw + " ") > -1 : s.indexOf(kw) > -1;
        if (hit) score += kw.length > 4 ? 2 : 1;
      });
      if (score > bestScore) { bestScore = score; best = item; }
    });
    if (best) { botReply(best.a(), best.chips); return; }
    botReply("Good question — that one's beyond what I can answer from our website. I'll pass it to the team: " +
      "leave your name and email and a human will reply, usually within one business day. " +
      "Or email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> directly.",
      ["Leave my details", "How much does it cost?", "What is the Booked-Job System?"]);
  }

  /* ---------- lead capture ---------- */
  function startLead() {
    lead = { step: "name", name: "", email: "", business: "", message: "" };
    botReply("Great — what's your name?", []);
    input.placeholder = "Your name";
  }
  function leadStep(text) {
    if (lead.step === "name") {
      lead.name = text; lead.step = "email";
      botReply("Thanks, " + esc(text.split(" ")[0]) + ". What's the best email for our reply?", []);
      input.placeholder = "you@company.com"; input.type = "email";
    } else if (lead.step === "email") {
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) {
        botReply("That email doesn't look quite right — could you check it and try again?", []); return;
      }
      lead.email = text; lead.step = "business";
      botReply("And what kind of business is it? (e.g. HVAC company in Texas, dental clinic, agency)", []);
      input.placeholder = "Your business"; input.type = "text";
    } else if (lead.step === "business") {
      lead.business = text; lead.step = "message";
      botReply("Last one — anything specific you'd like us to look at? Type it, or send “skip”.", []);
      input.placeholder = "Optional message, or skip";
    } else if (lead.step === "message") {
      lead.message = /^skip$/i.test(text) ? "" : text;
      submitLead();
    }
  }
  function submitLead() {
    var fd = new FormData();
    fd.append("access_key", KEY);
    fd.append("subject", "New chat enquiry | Floruv website");
    fd.append("from_name", "Floruv website chat");
    fd.append("name", lead.name);
    fd.append("email", lead.email);
    fd.append("business_type", lead.business);
    fd.append("message", (lead.message || "(no message)") +
      "\n\n--- Chat transcript ---\n" + transcript.join("\n") +
      "\n\nPage: " + location.href);
    var done = lead; lead = null;
    input.placeholder = "Ask about pricing, services…"; input.type = "text";
    fetch(ENDPOINT, { method: "POST", body: fd, headers: { Accept: "application/json" } })
      .then(function (r) {
        if (!r.ok) throw new Error("send failed");
        return r.text();
      })
      .then(function (body) {
        if (body.indexOf('"success":true') > -1 || body.indexOf("submitted successfully") > -1) {
          botReply("Done, " + esc(done.name.split(" ")[0]) + " — your details are with the team. " +
            "Expect a reply at <strong>" + esc(done.email) + "</strong>, usually within one business day. " +
            "Meanwhile, the " + link(AUDIT, "free audit page") + " explains what we check.");
        } else { throw new Error("send failed"); }
      })
      .catch(function () {
        botReply("Sorry — that didn't send. Please email us at <a href=\"mailto:" + EMAIL + "\">" + EMAIL +
          "</a> or use the " + link(CONTACT, "contact page") + " and we'll pick it up from there.",
          ["How much does it cost?", "What is the Booked-Job System?"]);
      });
  }

  function handle(text) {
    text = (text || "").trim();
    if (!text) return;
    addMsg(esc(text), "user");
    chipsBox.innerHTML = "";
    if (lead) { leadStep(text); return; }
    if (/leave my details|get my free audit|free audit/i.test(text) && !/what|how|explain/i.test(text)) {
      if (/leave my details/i.test(text)) { startLead(); return; }
    }
    answer(text);
  }

  /* ---------- open / close ---------- */
  function setOpen(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", open ? "true" : "false");
    launcher.setAttribute("aria-label", open ? "Close Floruv assistant chat" : "Open Floruv assistant chat");
    root.classList.toggle("fc-open", open);
    if (open) {
      if (!started) {
        started = true;
        botReply("Hi, I'm the <strong>Floruv Assistant</strong> — an automated helper that answers from our website. " +
          "Ask about pricing, services or timelines, or tap a suggestion. For anything else, I'll take your details and a human will reply by email.");
      }
      setTimeout(function () { input.focus(); }, 60);
    } else { launcher.focus(); }
  }
  launcher.addEventListener("click", function () { setOpen(panel.hidden); });
  root.querySelector(".fc-close").addEventListener("click", function () { setOpen(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !panel.hidden) setOpen(false);
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = input.value; input.value = "";
    handle(v);
  });
})();
