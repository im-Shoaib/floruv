/* Floruv Assistant — knowledge-base chat widget.
   Answers from Floruv's own site content; no third-party AI service,
   no cookies. Conversation persists for this browser session only
   (sessionStorage), so it survives moving between pages. */
(function () {
  "use strict";
  var root = document.getElementById("floruv-chat");
  if (!root) return;
  var cfg = root.dataset;
  var AUDIT = cfg.audit, PRICING = cfg.pricing, CONTACT = cfg.contact,
      BOOKED = cfg.booked, SERVICES = cfg.services, WHITE = cfg.white,
      EMAIL = cfg.email, KEY = cfg.key, ENDPOINT = cfg.endpoint;
  var STORE = "floruv-chat-v2";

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
      '<div class="fc-msgs" role="log" aria-label="Chat messages"></div>' +
      '<div class="fc-sr" role="status" aria-live="polite"></div>' +
      '<div class="fc-chips" aria-label="Suggested questions"></div>' +
      '<form class="fc-form" novalidate><label class="visually-hidden" for="fc-input">Type your message</label>' +
        '<input id="fc-input" type="text" autocomplete="off" maxlength="1000" placeholder="Ask about pricing, services…">' +
        '<button type="submit" aria-label="Send message">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 2 11 13"/><path d="M22 2 15 22l-4-9-9-4z"/></svg></button></form>' +
      '<p class="fc-note">Automated assistant — answers come from our website content. Prefer email? <a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>' +
    '</section>';

  var launcher = root.querySelector(".fc-launcher"),
      panel = root.querySelector(".fc-panel"),
      msgs = root.querySelector(".fc-msgs"),
      sr = root.querySelector(".fc-sr"),
      chipsBox = root.querySelector(".fc-chips"),
      form = root.querySelector(".fc-form"),
      input = root.querySelector("#fc-input"),
      started = false, lead = null, history = [], transcript = [], queue = Promise.resolve();

  var CHIPS = ["How much does it cost?", "Launch vs Growth?", "Get my free audit"];

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function scrollDown() {
    requestAnimationFrame(function () { msgs.scrollTop = msgs.scrollHeight; });
    setTimeout(function () { msgs.scrollTop = msgs.scrollHeight; }, 60);
  }
  function save() {
    try {
      sessionStorage.setItem(STORE, JSON.stringify({
        started: started, history: history.slice(-60), lead: lead
      }));
    } catch (e) { /* private mode etc. — chat still works in-page */ }
  }
  function addMsg(html, who, restore) {
    var d = document.createElement("div");
    d.className = "fc-msg fc-" + who;
    d.innerHTML = html;
    msgs.appendChild(d);
    var plain = d.textContent.replace(/\s+/g, " ").trim();
    transcript.push((who === "user" ? "Visitor: " : "Assistant: ") + plain);
    if (!restore) {
      history.push({ who: who, html: html });
      if (who === "bot") sr.textContent = plain;
      save();
    }
    scrollDown();
    return d;
  }
  function botReply(html, chips) {
    /* Serialise replies so rapid messages each get their own visible answer. */
    queue = queue.then(function () {
      return new Promise(function (resolve) {
        var t = document.createElement("div");
        t.className = "fc-msg fc-bot fc-typing";
        t.setAttribute("aria-hidden", "true");
        t.innerHTML = "<span></span><span></span><span></span>";
        msgs.appendChild(t); scrollDown();
        setTimeout(function () {
          t.remove(); addMsg(html, "bot"); showChips(chips); scrollDown(); resolve();
        }, 450);
      });
    });
    return queue;
  }
  function showChips(list) {
    chipsBox.innerHTML = "";
    (list === undefined ? CHIPS : list).slice(0, 3).forEach(function (label) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "fc-chip"; b.textContent = label;
      b.addEventListener("click", function () { handle(label); });
      chipsBox.appendChild(b);
    });
    scrollDown();
  }
  function link(href, text) { return '<a href="' + href + '">' + text + "</a>"; }

  /* ---------- text normalisation + typo tolerance ---------- */
  var TYPOS = { pricng: "pricing", prcing: "pricing", websit: "website", webste: "website",
    chatbott: "chatbot", hvacc: "hvac", lauch: "launch", growht: "growth", timline: "timeline",
    locaton: "location", phon: "phone", emial: "email", audti: "audit", servces: "services",
    pakage: "package", plumer: "plumber", roofng: "roofing", electrcian: "electrician" };
  function norm(q) {
    return " " + q.toLowerCase().replace(/[^a-z0-9\s-]/g, " ")
      .split(/\s+/).map(function (w) { return TYPOS[w] || w; }).join(" ") + " ";
  }
  function has(s, words) {
    return words.some(function (w) { return s.indexOf(w) > -1; });
  }

  /* ---------- knowledge answers (site content only) ---------- */
  var A = {
    pricing: function () { return "Straight pricing, no surprises:<br><strong>Launch</strong> — $995 setup + $149/mo<br>" +
      "<strong>Growth</strong> — $1,295 setup + $297/mo<br><strong>Scale</strong> — $2,995 setup + $497/mo<br>" +
      "Your final price is confirmed in a written quote before we start. See " + link(PRICING, "full pricing") +
      ", or start with a " + link(AUDIT, "free Lead Leak Audit") + " and we'll recommend the right fit."; },
    compare: function () { return "<strong>Launch ($995 + $149/mo)</strong> covers the essentials: conversion website or landing page, " +
      "Google Business Profile foundation, missed-call text-back, instant lead follow-up, and monthly care &amp; reporting.<br>" +
      "<strong>Growth ($1,295 + $297/mo)</strong> adds a full website with service &amp; area pages, the review request system, " +
      "quote follow-up, the <strong>AI assistant</strong> (Growth and Scale only — not in Launch), and local SEO with a monthly lead report.<br>" +
      "Missed-call text-back is in every plan, including Launch. Full breakdown: " + link(PRICING, "pricing") + "."; },
    launch: function () { return "<strong>Launch ($995 setup + $149/mo)</strong> includes: a conversion website or landing page, " +
      "Google Business Profile foundation, <strong>missed-call text-back</strong>, instant lead follow-up, and monthly care &amp; reporting. " +
      "The AI assistant, quote follow-up, review requests and local SEO start in Growth ($1,295 + $297/mo). See " + link(PRICING, "full pricing") + "."; },
    missed: function () { return "Yes — <strong>missed-call text-back is included in every plan, including Launch</strong>. " +
      "How it works: a call goes unanswered (busy, on a job, after hours), the caller automatically gets a text within seconds " +
      "from your business number with a booking link or simple reply option, and their reply lands in one inbox your team checks, " +
      "with an alert. Templates are approved by you first, messaging is set up in your own accounts with the consent/registration " +
      "steps your market requires, and SMS usage fees are billed to you directly at cost. Details: " + link(BOOKED, "Booked-Job System") + "."; },
    hvac: function () { return "Yes, HVAC is one of our core trades. For an HVAC company the system means: a website built around " +
      "emergency and seasonal searches, service &amp; area pages, missed-call text-back for after-hours calls (in every plan, including Launch), " +
      "instant follow-up on quote requests, and — on Growth and Scale — an AI assistant answering after-hours questions and capturing the lead. " +
      "Launch is $995 + $149/mo, Growth $1,295 + $297/mo. A " + link(AUDIT, "free Lead Leak Audit") +
      " checks your current site, Google profile and call handling first, so you see the leaks before spending anything."; },
    location: function () { return "Floruv is remote-first: our core team is based in <strong>Pakistan (GMT+5)</strong>, and we serve " +
      "clients in the <strong>US, UK and EU</strong>. That time difference usually means progress is ready for review when your working " +
      "day starts. You get one point of contact, weekly updates by email, and calls whenever you need them."; },
    phone: function () { return "We don't publish a phone number — the fastest route is email: " +
      "<a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a>, or leave your details here and a human will reply, usually within one " +
      "business day. If a call would help, we can arrange one by email."; },
    timeline: function () { return "Most small business websites go live in <strong>2 to 4 weeks</strong>, depending on pages and how quickly " +
      "content and approvals come in. A single landing page is typically about a week. We share progress every week, and your timeline " +
      "is agreed in writing before we start."; },
    proof: function () { return "Our proof, plainly: a <strong>4.9/5 client rating</strong> and <strong>500+ projects</strong> across " +
      "freelance and direct client work. Floruv is remote-first — core team in Pakistan (GMT+5), serving clients in the US, UK and EU — " +
      "with one point of contact and weekly updates, so there's no chasing."; },
    audit: function () { return "The <strong>Free Lead Leak Audit</strong> checks your website, Google profile, reviews and lead follow-up by hand, " +
      "then emails you a short report — the leaks we found, in order, with the fix for each — usually within two business days. " +
      link(AUDIT, "Get my free audit") + ", or leave your details here and we'll set it up."; },
    booked: function () { return "The <strong>Booked-Job System</strong> is our main offer for home service businesses: a conversion website, " +
      "Google Business Profile foundation, missed-call text-back and instant lead follow-up in every plan; review requests, quote follow-up, " +
      "the AI assistant and local SEO from Growth. One system so enquiries turn into booked jobs instead of leaking away. " +
      "Details: " + link(BOOKED, "Booked-Job System") + "."; },
    ai: function () { return "The AI assistant is included in the <strong>Growth ($1,295 + $297/mo)</strong> and <strong>Scale ($2,995 + $497/mo)</strong> " +
      "Booked-Job System plans — it answers questions and captures leads 24/7. It is not part of Launch. Missed-call text-back and instant " +
      "follow-up are in every plan, including Launch; quote follow-up and review requests come with Growth. " +
      "See " + link(SERVICES, "AI Chatbots &amp; Automation") + "."; },
    human: function () { return "Of course — a human reads every message. Leave your name and email here and we'll reply, usually within one " +
      "business day. You can also email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> or use the " + link(CONTACT, "contact page") + "."; }
  };

  var KB = [
    { k: ["white label", "white-label", "agency", "agencies", "partner", "resell", "fulfil", "fulfill", "outsource", "subcontract"],
      a: function () { return "Yes — our second lane is <strong>white-label development for US, UK and EU agencies</strong>: Laravel, React, " +
        "WordPress, landing pages and automation under your brand, NDA-friendly, no end-client contact, starting with a fixed-price paid pilot. " +
        "Details: " + link(WHITE, "white-label development") + "."; } },
    { k: ["laravel", "php", "react", "wordpress", "web app", "dashboard", "portal", "saas", "custom", "develop", "api"],
      a: function () { return "We build custom web apps, dashboards and portals (React/Next.js), Laravel &amp; PHP applications, and WordPress sites. " +
        "Custom web app projects start from $1,499; out-of-scope Laravel/PHP work is $75/hr, always quoted first. " +
        "See " + link(SERVICES, "all services") + " for the full list."; } },
    { k: ["landing page", "ads", "campaign", "product launch", "conversion"],
      a: function () { return "We build <strong>conversion landing pages</strong> for ads and product launches — one focused page with the offer, " +
        "proof, lead form or booking, fast load and tracking, typically live in about a week. It's included in the Booked-Job System " +
        "(from $995 setup) or quoted standalone at a fixed price; booking integration is a $99 add-on."; } },
    { k: ["seo", "google", "maps", "rank", "ranking", "search", "found", "profile", "gbp"],
      a: function () { return "Local SEO is part of the system: Google Business Profile setup and optimisation, local service pages and a review " +
        "strategy so nearby customers find you first. We don't promise rankings — nobody honest can — but we build the foundation properly " +
        "and report monthly. It's included from the Growth package ($1,295 + $297/mo)."; } },
    { k: ["redesign", "old website", "outdated", "slow website", "rebuild", "revamp"],
      a: function () { return "We redesign outdated, slow websites into fast, modern ones without losing your Google rankings — redirects, " +
        "structure and content are handled carefully. A " + link(AUDIT, "free audit") +
        " is a good first step to see what's actually leaking."; } },
    { k: ["care", "maintenance", "hosting", "updates", "backup", "security", "support plan"],
      a: function () { return "Website care is included in every package: hosting, updates, backups, security checks, small edits and monthly " +
        "reporting — from $149/mo on Launch. One flat fee, cancel any time."; } },
    { k: ["guarantee", "guaranteed", "promise", "results", "roi", "return"],
      a: function () { return "Honest answer: we don't guarantee rankings, leads or revenue — anyone who does is guessing with your money. " +
        "What we guarantee is the system itself, built properly and reported monthly, with pricing agreed in writing up front."; } },
    { k: ["payment", "pay", "deposit", "upfront", "invoice", "contract", "cancel"],
      a: function () { return "Website projects are typically <strong>50% upfront, 50% before launch</strong>. Monthly services are billed monthly " +
        "and can be cancelled at any time. Scope, timeline and price are all in the written quote before you commit."; } },
    { k: ["plumb", "roof", "electric", "dental", "dentist", "clinic", "salon", "restaurant", "contractor", "cleaning", "landscap", "law", "legal", "real estate", "auto", "industry", "industries", "niche"],
      a: function () { return "We build mainly for high-ticket local services — HVAC, plumbing, roofing and electrical first, " +
        "plus dental, clinics, salons, restaurants, contractors, cleaning, landscaping, law firms, real estate and auto repair. " +
        "If your business wins work from calls and quote requests, the system fits. Tell me your trade, or grab a " +
        link(AUDIT, "free audit") + " and we'll check your current setup."; } }
  ];

  function fallback() {
    botReply("I can't answer that one from our website content, and I'd rather not guess. I can help with pricing, plans, " +
      "services, timelines and industries — or leave your details and a human will reply by email, usually within one business day. " +
      "You can also email <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> directly.",
      ["Leave my details", "How much does it cost?", "Launch vs Growth?"]);
  }
  function offTopic() {
    botReply("That's outside what I can help with — I'm Floruv's website assistant, so I only answer questions about our " +
      "services, pricing, plans and timelines. If you'd like help with your website or lead capture, ask away, or leave your " +
      "details and a human will reply by email.", ["How much does it cost?", "Leave my details"]);
  }

  function answer(q) {
    var s = norm(q), words = s.trim().split(/\s+/).filter(Boolean);

    /* Off-topic / nonsense first, so keywords inside them never fire sales answers. */
    if (has(s, ["homework", "essay", "poem", "recipe", "joke", "weather", "translate", "write my", "do my",
                "song", "movie", "football", "cricket", "lottery", "bitcoin", "stock price"])) { offTopic(); return; }
    var letters = q.replace(/[^a-z]/gi, "");
    if (letters.length >= 4 && !/[aeiou]/i.test(letters)) { fallback(); return; }
    if (/^(.)\1{4,}$/.test(q.trim())) { fallback(); return; }

    /* Greeting / thanks only when that is (almost) the whole message. */
    if (words.length <= 3 && has(s, [" hello ", " hi ", " hey ", " salam ", " assalam "])) {
      botReply("Hello! Ask me about pricing, the Booked-Job System, timelines or your industry — or tap a suggestion below."); return;
    }
    if (words.length <= 4 && has(s, ["thank", "thanks", " great ", " perfect ", " ok ", " okay "])) {
      botReply("You're welcome. If you'd like, I can take your details for a free Lead Leak Audit — no obligation.",
        ["Leave my details", "Get my free audit"]); return;
    }

    /* Long / multi-part brief: answer the substance first, offer capture after. */
    if (q.length > 180 || (q.match(/[?.!]/g) || []).length >= 3) {
      var parts = [];
      if (has(s, ["hvac", "heating", "air conditioning", "furnace"])) parts.push("For HVAC specifically, the system covers emergency/seasonal service pages, after-hours missed-call text-back (every plan) and, on Growth, an AI assistant capturing after-hours leads.");
      if (has(s, ["missed call", "missed-call", "text back", "text-back", "voicemail", "after hours", "after-hours"]))
        parts.push("Missed-call text-back is included in every plan including Launch: unanswered callers get a text within seconds with a booking link, and replies land in one inbox your team checks.");
      if (has(s, ["website", "site", "redesign", "landing"])) parts.push("Websites typically go live in 2 to 4 weeks (a single landing page about a week), with progress shared weekly.");
      if (has(s, ["review", "quote follow", "follow-up", "follow up"])) parts.push("Review requests and quote follow-up come with Growth ($1,295 + $297/mo) and Scale; Launch ($995 + $149/mo) covers the website, Google profile foundation, text-back, instant follow-up and monthly care.");
      if (has(s, ["price", "cost", "budget", "much"])) parts.push("Pricing: Launch $995 + $149/mo, Growth $1,295 + $297/mo, Scale $2,995 + $497/mo, confirmed in a written quote before we start.");
      if (has(s, ["seo", "google", "maps", "rank"])) parts.push("Local SEO and the AI assistant start in Growth; we don't promise rankings, but we build the foundation properly and report monthly.");
      if (!parts.length) parts.push("Thanks for the detail. In short: we build the Booked-Job System for home service businesses — conversion website, Google profile foundation, missed-call text-back and instant follow-up in every plan (Launch $995 + $149/mo), with review requests, quote follow-up, the AI assistant and local SEO from Growth ($1,295 + $297/mo).");
      botReply(parts.join(" ") + " The best next step is a " + link(AUDIT, "free Lead Leak Audit") +
        " of your current setup — or leave your details here and a human will reply with a proper plan.",
        ["Leave my details", "Launch vs Growth?", "Get my free audit"]);
      return;
    }

    /* Specific intents before generic keyword scoring. */
    if (has(s, ["launch vs", "vs growth", "difference between", "compare", "which plan", "which package", "growth or launch", "launch or growth"])) { botReply(A.compare()); return; }
    if (has(s, ["missed call", "missed-call", "text back", "text-back", "voicemail"])) { botReply(A.missed()); return; }
    if (has(s, ["hvac", "heating", "air conditioning", "furnace"])) { botReply(A.hvac()); return; }
    if (has(s, ["where are you", "located", "location", "based", "country", "pakistan", "address", "office"])) { botReply(A.location()); return; }
    if (has(s, ["phone", "call you", "call me", "telephone", "whatsapp", "number"])) { botReply(A.phone(), ["Leave my details", "How much does it cost?"]); return; }
    if (has(s, ["launch"]) && has(s, ["include", "included", "in it", "get", "cover", "what"])) { botReply(A.launch()); return; }
    if (has(s, ["chatbot", " ai ", "automation", " bot ", "assistant"])) { botReply(A.ai()); return; }
    if (has(s, ["timeline", "how long", "weeks", "deadline", "how fast", "when can", "turnaround"])) { botReply(A.timeline()); return; }
    if (has(s, ["rating", "reviews", "projects", "experience", "trust", "portfolio", "proof", "who are you", "about"])) { botReply(A.proof()); return; }
    if (has(s, ["human", "person", "talk to", "speak", "real person", "contact", "email you"])) { botReply(A.human(), ["Leave my details", "Get my free audit"]); return; }
    if (has(s, ["audit", "leak"])) { botReply(A.audit(), ["Leave my details", "Launch vs Growth?"]); return; }
    if (has(s, ["booked-job", "booked job"])) { botReply(A.booked()); return; }
    if (has(s, ["price", "pricing", "cost", "much", "charge", "fee", "budget", "quote", "package", "plan", "monthly", "per month"])) { botReply(A.pricing(), ["Launch vs Growth?", "Get my free audit"]); return; }

    var best = null, bestScore = 0;
    KB.forEach(function (item) {
      var score = 0;
      item.k.forEach(function (kw) { if (s.indexOf(kw) > -1) score += kw.length > 4 ? 2 : 1; });
      if (score > bestScore) { bestScore = score; best = item; }
    });
    if (best && bestScore >= 2) { botReply(best.a()); return; }
    fallback();
  }

  /* ---------- lead capture ---------- */
  var LEAD_CHIPS = ["Cancel", "Back"];
  function promptLead() {
    var prompts = {
      name: "What's your name? (You can cancel any time.)",
      email: "What's the best email for our reply?",
      business: "What kind of business is it? (e.g. HVAC company in Texas, dental clinic, agency)",
      message: "Anything specific you'd like us to look at? Type it, or send “skip”."
    };
    var placeholders = { name: "Your name", email: "you@company.com", business: "Your business", message: "Optional message, or skip" };
    input.placeholder = placeholders[lead.step];
    input.setAttribute("inputmode", lead.step === "email" ? "email" : "text");
    botReply(prompts[lead.step], LEAD_CHIPS);
    save();
  }
  function startLead() {
    lead = { step: "name", name: "", email: "", business: "", message: "" };
    botReply("Great — I'll take a few details so the team can reply properly.", []);
    promptLead();
  }
  function cancelLead() {
    lead = null; input.placeholder = "Ask about pricing, services…"; input.removeAttribute("inputmode"); save();
    botReply("No problem — cancelled, nothing was sent. Ask me anything else, or email " +
      "<a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> any time.");
  }
  function validName(t) {
    return t.length >= 2 && t.length <= 40 && !/[?!.]/.test(t) &&
      /^[A-Za-zÀ-ÖØ-öø-ÿ'’.-]+( [A-Za-zÀ-ÖØ-öø-ÿ'’.-]+){0,3}$/.test(t) &&
      !/\b(i|want|need|please|help|website|price|cost|how|what|can|you|my|the|a|an)\b/i.test(t);
  }
  function leadStep(text) {
    var low = text.toLowerCase();
    if (low === "cancel" || low === "stop" || low === "never mind" || low === "nevermind") { cancelLead(); return; }
    if (low === "back") {
      var order = ["name", "email", "business", "message"], i = order.indexOf(lead.step);
      if (i <= 0) { cancelLead(); return; }
      lead.step = order[i - 1]; promptLead(); return;
    }
    if (lead.step === "name") {
      if (!validName(text)) {
        botReply("That looks like a message rather than a name — what should we call you? Just your name is fine, or tap Cancel.", LEAD_CHIPS);
        return;
      }
      lead.name = text; lead.step = "email";
      botReply("Thanks, " + esc(text.split(" ")[0]) + ".", []);
      promptLead();
    } else if (lead.step === "email") {
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) {
        botReply("That email doesn't look quite right — could you check it and try again? Or tap Back / Cancel.", LEAD_CHIPS);
        return;
      }
      lead.email = text; lead.step = "business"; promptLead();
    } else if (lead.step === "business") {
      lead.business = text; lead.step = "message"; promptLead();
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
    input.placeholder = "Ask about pricing, services…"; input.removeAttribute("inputmode"); save();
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
          ["How much does it cost?", "Launch vs Growth?"]);
      });
  }

  function handle(text) {
    text = (text || "").trim();
    if (!text) return;
    addMsg(esc(text), "user");
    chipsBox.innerHTML = "";
    if (lead) { leadStep(text); return; }
    if (/^leave my details$/i.test(text)) { startLead(); return; }
    answer(text);
  }

  /* ---------- restore session ---------- */
  try {
    var saved = JSON.parse(sessionStorage.getItem(STORE) || "null");
    if (saved && saved.history && saved.history.length) {
      started = true; history = saved.history; lead = saved.lead || null;
      history.forEach(function (m) { addMsg(m.html, m.who, true); });
      if (lead) {
        input.placeholder = { name: "Your name", email: "you@company.com", business: "Your business", message: "Optional message, or skip" }[lead.step] || input.placeholder;
      }
    }
  } catch (e) { /* fresh start */ }

  /* ---------- open / close ---------- */
  function setOpen(open) {
    panel.hidden = !open;
    launcher.setAttribute("aria-expanded", open ? "true" : "false");
    launcher.setAttribute("aria-label", open ? "Close Floruv assistant chat" : "Open Floruv assistant chat");
    root.classList.toggle("fc-open", open);
    if (open) {
      if (!started) {
        started = true; save();
        botReply("Hi, I'm the <strong>Floruv Assistant</strong> — an automated helper that answers from our website. " +
          "Ask about pricing, plans or timelines, or tap a suggestion. For anything else, I'll take your details and a human will reply by email.");
      } else {
        showChips(lead ? LEAD_CHIPS : undefined);
        scrollDown();
      }
      setTimeout(function () { input.focus(); scrollDown(); }, 60);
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
