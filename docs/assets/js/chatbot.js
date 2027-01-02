/* Flori — Floruv Assistant knowledge-base chat widget.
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

  /* Flori — original mascot: rounded violet robot with a sprout antenna. */
  var FLORI =
    '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false">' +
      '<path d="M24 13c0-3.2 1.6-5.4 4.4-6.6-.3 3-1.8 5-4.4 6.6z" fill="#34C98E"/>' +
      '<path d="M24 13c-.2-2.8-1.6-4.7-4-5.7.2 2.6 1.5 4.4 4 5.7z" fill="#2BA876"/>' +
      '<rect x="22.9" y="11.5" width="2.2" height="4" rx="1.1" fill="#5A12D2"/>' +
      '<rect x="4.5" y="22" width="4" height="9" rx="2" fill="#5A12D2"/>' +
      '<rect x="39.5" y="22" width="4" height="9" rx="2" fill="#5A12D2"/>' +
      '<rect x="7" y="14" width="34" height="29" rx="13" fill="#7322FC"/>' +
      '<rect x="7" y="14" width="34" height="29" rx="13" fill="none" stroke="#5A12D2" stroke-width="1.6"/>' +
      '<rect x="11.5" y="19" width="25" height="19.5" rx="9.5" fill="#FFF7ED"/>' +
      '<circle cx="19" cy="27.5" r="2.5" fill="#0A0A0B"/>' +
      '<circle cx="29" cy="27.5" r="2.5" fill="#0A0A0B"/>' +
      '<circle cx="19.9" cy="26.6" r=".85" fill="#fff"/>' +
      '<circle cx="29.9" cy="26.6" r=".85" fill="#fff"/>' +
      '<path d="M20.5 32.6c1.1 1.4 2.3 2 3.5 2s2.4-.6 3.5-2" fill="none" stroke="#0A0A0B" stroke-width="1.9" stroke-linecap="round"/>' +
      '<circle cx="15" cy="31.6" r="2" fill="#FFB3C7" opacity=".85"/>' +
      '<circle cx="33" cy="31.6" r="2" fill="#FFB3C7" opacity=".85"/>' +
    '</svg>';
  function floriAvatar(cls) {
    return '<span class="fc-ava ' + cls + '" aria-hidden="true">' + FLORI + '</span>';
  }


  root.innerHTML =
    '<button type="button" class="fc-launcher" aria-expanded="false" aria-controls="fc-panel" aria-label="Open chat with Flori, the Floruv assistant">' +
      floriAvatar("fc-ava-launcher") +
      '<span class="fc-launcher-text"><strong>Ask Flori</strong><small>Instant answers</small></span>' +
      '<svg class="fc-launcher-chev" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m6 14 6-6 6 6"/></svg></button>' +
    '<section class="fc-panel" id="fc-panel" role="dialog" aria-modal="false" aria-labelledby="fc-title" hidden>' +
      '<header class="fc-head">' + floriAvatar("fc-ava-head") +
        '<div class="fc-head-text"><strong id="fc-title">Flori <span class="fc-head-sub">— Floruv Assistant</span></strong>' +
        '<small>Automated assistant · a human replies by email</small></div>' +
        '<button type="button" class="fc-close" aria-label="Close chat">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="m6 9 6 6 6-6"/></svg></button></header>' +
      '<div class="fc-msgs" role="log" aria-label="Chat messages"></div>' +
      '<div class="fc-sr" role="status" aria-live="polite"></div>' +
      '<div class="fc-chips" aria-label="Suggested questions"></div>' +
      '<form class="fc-form" novalidate><label class="visually-hidden" for="fc-input">Type your message</label>' +
        '<input id="fc-input" type="text" autocomplete="off" maxlength="2000" placeholder="Ask Flori about pricing, services…">' +
        '<button type="submit" class="fc-send" aria-label="Send message">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M3.4 20.4 21.8 12 3.4 3.6l-.01 6.53L14 12 3.39 13.87z"/></svg></button></form>' +
      '<p class="fc-note">Flori is an automated assistant — answers come from our website content. Prefer email? <a href="mailto:' + EMAIL + '">' + EMAIL + '</a></p>' +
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
        started: started, history: history.slice(-60), lead: lead, open: !panel.hidden
      }));
    } catch (e) { /* private mode etc. — chat still works in-page */ }
  }
  function addMsg(html, who, restore) {
    var row = document.createElement("div");
    row.className = "fc-row fc-row-" + who;
    var d = document.createElement("div");
    d.className = "fc-msg fc-" + who;
    d.innerHTML = html;
    if (who === "bot") row.innerHTML = floriAvatar("fc-ava-msg");
    row.appendChild(d);
    msgs.appendChild(row);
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
        t.className = "fc-row fc-row-bot";
        t.setAttribute("aria-hidden", "true");
        t.innerHTML = floriAvatar("fc-ava-msg") +
          '<div class="fc-msg fc-bot fc-typing"><span></span><span></span><span></span></div>';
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

/*__KB_START__*/
  /* ---------- normalisation, typo tolerance, intent scoring ---------- */
  var TYPOS = { pricng:"pricing",prcing:"pricing",pric:"price",websit:"website",webste:"website",webstie:"website",
    chatbott:"chatbot",hvacc:"hvac",lauch:"launch",growht:"growth",timline:"timeline",locaton:"location",
    phon:"phone",emial:"email",audti:"audit",servces:"services",pakage:"package",plumer:"plumber",
    roofng:"roofing",electrcian:"electrician",howw:"how",muchh:"much",teh:"the",wots:"what",includded:"included",
    recieve:"receive",seperate:"separate",guarentee:"guarantee",maintainance:"maintenance",seige:"seo" };
  function norm(q){
    var s = " " + String(q).toLowerCase().replace(/['’]/g,"").replace(/[^a-z0-9\s-]/g," ")
      .split(/\s+/).filter(Boolean).map(function(w){ return TYPOS[w]||w; }).join(" ") + " ";
    return s.replace(/-/g," ");
  }
  function has(s,words){ return words.some(function(w){ return s.indexOf(w)>-1; }); }

  /* Answers: site content only. Proof = 4.9/5 + 500+ projects (freelance+direct) only. */
  var A = {
    pricing:"Straight pricing, no surprises:<br><strong>Launch</strong> — $645 setup + $99/mo<br><strong>Growth</strong> — $1,295 setup + $297/mo<br><strong>Scale</strong> — $2,995 setup + $497/mo<br>Final price confirmed in a written quote before we start. See "+link(PRICING,"full pricing")+", or start with a "+link(AUDIT,"free Lead Leak Audit")+".",
    compare:"<strong>Launch ($645 + $99/mo)</strong>: conversion website/landing page, Google Business Profile foundation, missed-call text-back, instant lead follow-up, monthly care &amp; reporting.<br><strong>Growth ($1,295 + $297/mo)</strong> adds full website with service &amp; area pages, review requests, quote follow-up, the <strong>AI assistant (Growth &amp; Scale only, not Launch)</strong> and local SEO with monthly lead report.<br><strong>Scale ($2,995 + $497/mo)</strong> is for multi-location / higher-volume firms. Missed-call text-back is in every plan. Full breakdown: "+link(PRICING,"pricing")+".",
    launch:"<strong>Launch ($645 setup + $99/mo)</strong> includes: conversion website or landing page, Google Business Profile foundation, <strong>missed-call text-back</strong>, instant lead follow-up, monthly care &amp; reporting. AI assistant, quote follow-up, review requests and local SEO start in Growth ($1,295 + $297/mo). See "+link(PRICING,"full pricing")+".",
    scale:"<strong>Scale ($2,995 setup + $497/mo)</strong> is the multi-location / higher-volume tier: everything in Growth — full website with service &amp; area pages, review requests, quote follow-up, AI assistant, local SEO — scaled across locations and service areas, with monthly reporting. One location usually fits Growth; tell us your setup and the "+link(AUDIT,"free audit")+" will recommend honestly.",
    upgrade:"Yes — start on Launch ($645 + $99/mo) and upgrade to Growth or Scale later as volume grows. You keep your website, domain and accounts either way; monthly plans are month to month, cancel anytime. See "+link(PRICING,"pricing")+".",
    missed:"<strong>Missed-call text-back is included in every plan, including Launch ($645 + $99/mo).</strong> How it works: a call goes unanswered — busy on a job, on a roof, after hours — and the caller automatically gets a text within seconds from your business number with a booking link or simple reply option. Replies land in one inbox your team checks, with an alert, so the job isn't lost to voicemail or a competitor. Templates are approved by you; messaging is set up in your own accounts with the consent/registration your market requires; SMS fees at cost. Details: "+link(BOOKED,"Booked-Job System")+".",
    speed:"Speed to lead is built in: <strong>instant lead follow-up is in every plan</strong> — new enquiries get an immediate response instead of sitting in an inbox, missed callers get a text within seconds, and your team gets alerted. Quote follow-up sequences come with Growth. Details: "+link(BOOKED,"Booked-Job System")+".",
    quote:"Quote follow-up comes with <strong>Growth ($1,295 + $297/mo)</strong> and Scale: after a quote goes out, polite automated follow-ups go to the customer so jobs don't die in silence, and replies land in one inbox. Launch covers instant follow-up on new enquiries and missed-call text-back. See "+link(PRICING,"pricing")+".",
    reviews:"The review request system comes with <strong>Growth and Scale</strong>: after a job, happy customers get a simple request to leave a Google review, so your profile builds the proof nearby customers check before calling. We never buy or fake reviews. See "+link(PRICING,"pricing")+".",
    hvac:"Yes, HVAC is a core trade for us. For an HVAC company: website built around emergency &amp; seasonal searches, service &amp; area pages, missed-call text-back for after-hours calls (every plan, including Launch), instant follow-up on quote requests, and on Growth/Scale an AI assistant capturing after-hours leads. Launch $645 + $99/mo, Growth $1,295 + $297/mo. Start with a "+link(AUDIT,"free Lead Leak Audit")+" of your current site, Google profile and call handling, or read our "+link(SERVICES.replace(/services\/$/,"")+"blog/hvac-website-design-guide/","HVAC website design guide")+".",
    plumbing:"Yes — plumbing is a core trade. Emergency and drain searches, service &amp; area pages, click-to-call, missed-call text-back on every plan (including Launch), instant enquiry follow-up, and on Growth quote follow-up, review requests, the AI assistant and local SEO. Launch $645 + $99/mo, Growth $1,295 + $297/mo. See our "+link(SERVICES.replace(/services\/$/,"")+"industries/plumbing-website-design/","plumbing website design page")+", or start with a "+link(AUDIT,"free audit")+" of your current setup.",
    roofing:"Yes — roofing is a core trade, including storm-season inspection booking, repair vs replacement pages, and honest insurance-claim copy (no “free roof” promises). Missed-call text-back is in every plan; Growth adds reviews, quote follow-up, AI assistant and local SEO. Launch $645 + $99/mo, Growth $1,295 + $297/mo.",
    electrician:"Yes — electrical is a core trade: emergency call-out pages, service &amp; area pages, click-to-call, missed-call text-back in every plan including Launch, instant follow-up, and Growth adds reviews, quote follow-up, AI assistant and local SEO. Launch $645 + $99/mo, Growth $1,295 + $297/mo.",
    contractor:"Yes — general contractors, remodelers, painters and handymen are a core fit. Service &amp; area pages for each trade, quote forms that ask project type, budget range, timeline and photos before you drive out, missed-call text-back in every plan (including Launch), and on Growth quote follow-up so sent estimates don't go quiet, plus review requests, the AI assistant and local SEO. Launch $645 + $99/mo, Growth $1,295 + $297/mo. See our "+link(SERVICES.replace(/services\/$/,"")+"industries/contractor-website-design/","website design for contractors page")+", or start with a "+link(AUDIT,"free audit")+".",
    restaurant:"Yes, we build for restaurants: menu and online ordering links ($99 ordering add-on), booking/quote forms, Google profile foundation and review requests on Growth. Launch starts at $645 + $99/mo. Tell us about your place or grab a "+link(AUDIT,"free audit")+".",
    industries:"We build mainly for high-ticket local services — <strong>HVAC, plumbing, roofing, electrical</strong> first, plus dental, medical clinics, salons/spas, restaurants, contractors, cleaning, landscaping, law firms, real estate and auto repair. If you win work from calls and quote requests, the system fits. Tell me your trade, or grab a "+link(AUDIT,"free audit")+".",
    booking:"Online booking/appointment integration is a <strong>$99 add-on</strong> to any plan, with forms and booking links wired into your follow-up so requests don't sit unread. A conversion landing page with booking is included in the Booked-Job System from $645 setup. See "+link(PRICING,"pricing")+".",
    landing:"<strong>Conversion landing pages</strong> for ads and launches: one focused page — offer, proof, lead form or booking, fast load, tracking — typically live in about a week. Included in the Booked-Job System (from $645 setup) or quoted standalone fixed-price; booking integration $99 add-on. See "+link(SERVICES,"services")+".",
    seo:"Local SEO is in <strong>Growth ($1,295 + $297/mo)</strong> and Scale: Google Business Profile setup/optimisation, local service &amp; area pages, review strategy, monthly reporting — so nearby customers find you on Google and Maps first. A Google Business Profile foundation is included in Launch; full setup is a $99 add-on, included in Growth and Scale. We don't promise rankings; nobody honest can.",
    redesign:"We redesign outdated, slow or broken-on-mobile websites into fast modern ones, moving content, images and domain across — including off Wix/WordPress — while protecting your Google presence with careful redirects and structure. A "+link(AUDIT,"free audit")+" shows what's actually leaking first.",
    care:"Monthly plans cover hosting, updates, backups, security checks, small edits, monitoring and monthly reporting and support: <strong>Launch $99/mo, Growth $297/mo, Scale $497/mo</strong> — month to month, cancel anytime, and you keep full ownership of your site. The only extras are your domain (about $10–$20/year) and any paid third-party apps you choose, flagged before you commit.",
    guarantee:"Honest answer: <strong>we don't guarantee rankings, lead counts or revenue</strong> — anyone who does is guessing with your money. What you get is the system built properly, straight written pricing, and monthly reporting so you can see what's happening.",
    payment:"Typically <strong>50% upfront, 50% before launch</strong> for website projects. Monthly services are billed monthly, month to month, <strong>cancel anytime</strong> — no long-term contract. Scope, timeline and price are in a written quote before you commit; if anything about refunds or terms matters for your project, ask and a human will confirm in writing before you pay anything.",
    ownership:"<strong>You own everything</strong> — website, domain, content, Google profile, leads and tool accounts are set up in your name. No hostage clauses. If you cancel the monthly plan, you keep your site; your domain is about $10–$20/year in your own account.",
    process:"Simple process: (1) free Lead Leak Audit of your current site/profile/follow-up, (2) written quote with scope, price and timeline, (3) build with weekly progress updates and your feedback/revisions along the way, (4) launch, training &amp; handover — you own the site, domain and content. To start we mainly need your logo, services/areas, and any photos; copywriting help is available ($35/page).",
    timeline:"Most small business websites go live in <strong>2 to 4 weeks</strong> depending on pages and how fast content/approvals come in; a single landing page is typically about a week. A 3-day full website isn't realistic without cutting corners — if you're in a rush, a landing page first is the honest fast route. Timeline is agreed in writing before we start.",
    proof:"Plainly: <strong>4.9/5 client rating</strong> and <strong>500+ projects</strong> across freelance and direct client work. Remote-first — core team in Pakistan (GMT+5), clients in the US, UK and EU — one point of contact, weekly updates. The "+link(AUDIT,"free audit")+" lets you judge our work before spending anything.",
    skeptic:"Fair question. Straight answers: pricing is published and confirmed in a <strong>written quote</strong> before we start, monthly plans are month to month with <strong>cancel anytime</strong>, you <strong>own your website, domain and accounts</strong>, and our proof is a <strong>4.9/5 client rating</strong> and <strong>500+ projects</strong> across freelance and direct work. We're cheaper than a local US/UK agency mainly because our core team is in Pakistan (GMT+5) — lower overhead, same written scope. Start with the free audit and judge the work first.",
    discount:"Our pricing is straight and published — Launch $645 + $99/mo, Growth $1,295 + $297/mo, Scale $2,995 + $497/mo — and I can't offer discounts or waive fees here. What <em>is</em> free is the <strong>Lead Leak Audit</strong>: we'll show you exactly what's leaking before you spend anything. "+link(AUDIT,"Get the free audit")+".",
    freework:"We don't build free sample sites — that time goes into client work. What we do free is the <strong>Lead Leak Audit</strong>: a by-hand check of your website, Google profile, reviews and follow-up, with the fixes in order. That's the honest way to judge us before paying. "+link(AUDIT,"Get my free audit")+".",
    audit:"The <strong>Free Lead Leak Audit</strong> is genuinely free, no obligation: we check your website, Google profile, reviews and lead follow-up by hand and email a short report — leaks in order, fix for each — usually within two business days. "+link(AUDIT,"Get my free audit")+", or leave your details here.",
    booked:"The <strong>Booked-Job System</strong> is our main offer for home services: conversion website, Google profile foundation, missed-call text-back and instant follow-up in every plan; review requests, quote follow-up, AI assistant and local SEO from Growth. One system so enquiries become booked jobs. Details: "+link(BOOKED,"Booked-Job System")+".",
    ai:"The <strong>AI assistant is in Growth ($1,295 + $297/mo) and Scale ($2,995 + $497/mo)</strong> — answering questions and capturing leads 24/7, including after hours. It is <strong>not in Launch</strong>. Missed-call text-back and instant follow-up are in every plan. This chat is a small example of the idea. See "+link(SERVICES,"AI Chatbots &amp; Automation")+", or read our guide "+link(SERVICES.replace(/services\/$/,"")+"blog/ai-chatbot-vs-live-chat-vs-receptionist/","AI chatbot vs live chat vs receptionist")+".",
    white:"Our second lane: <strong>white-label development for US, UK and EU agencies</strong> — Laravel, React, WordPress, landing pages and automation under your brand. <strong>NDA-friendly, no end-client contact</strong> (we never talk to your clients), starting with a fixed-price paid pilot so you can judge quality before committing volume. Details: "+link(WHITE,"white-label development")+".",
    tech:"We build custom web apps, dashboards and portals (React/Next.js), <strong>Laravel &amp; PHP</strong> applications and WordPress sites, including API/CRM integrations. Custom web apps start from <strong>$1,499</strong>; out-of-scope Laravel/PHP work is <strong>$75/hr</strong>, always quoted first. See "+link(SERVICES,"all services")+".",
    ads:"We build the pages ads land on — <strong>conversion landing pages</strong> with tracking, fast load and follow-up wired in (included from $645 setup, or fixed-price standalone). We don't sell ongoing ad management as a standalone service; if you run Google/Facebook ads, we'll make sure the clicks land somewhere built to convert, and a human can advise on your setup via the "+link(AUDIT,"free audit")+".",
    social:"We don't sell social media posting/management as a standalone service — our focus is websites and lead capture that turn attention into booked jobs. If social brings you enquiries, the Booked-Job System makes sure none of them leak. A human can talk through your channels: leave your details or email "+EMAIL+".",
    logo:"Simple <strong>logo design is a $149 add-on</strong> alongside a website project. Full branding packages are quoted per scope — leave your details and a human will confirm exactly what's included before you commit.",
    ecommerce:"Yes — we can build an online store / e-commerce website, quoted fixed-price per scope (products, payments, shipping). Custom web app projects start from $1,499; a simpler storefront can sit inside a website project. Leave your details with what you're selling and a human will quote it properly.",
    crm:"Leads land in <strong>one inbox your team checks</strong>, with alerts, and accounts/tools are set up in your name — you own your data. If you already use a CRM, API integration work is quoted per scope (Laravel/PHP out-of-scope rate $75/hr). Tell us which CRM and a human will confirm the cleanest setup.",
    addons:"Published add-ons: extra page <strong>$49</strong> (above 10), copywriting <strong>$35/page</strong>, logo <strong>$149</strong>, booking integration <strong>$99</strong>, menu/ordering <strong>$99</strong>, blog setup + starter article <strong>$149</strong>, second language <strong>$349</strong>, full Google Business Profile setup <strong>$99</strong> (foundation included in Launch; free with Growth &amp; Scale). All confirmed in your written quote.",
    sms:"Texting is set up properly: templates approved by you, messaging in <strong>your own accounts</strong> from your business number, with the <strong>consent and registration steps your market requires</strong> (e.g. A2P registration in the US) handled as part of setup. SMS usage fees are billed to you directly at cost. A human will confirm the exact compliance steps for your state/country before launch.",
    privacy:"Your leads and data stay <strong>yours</strong>: website, Google profile, leads and tool accounts are set up in your name, and this chat only sends what you type to our inbox if you leave details. For specific compliance needs (GDPR, HIPAA, ADA), leave your details and a human will confirm honestly what we can and can't certify before you commit.",
    "compare-platform":"DIY builders like Wix/Squarespace can work for a brochure site. The difference here: a site <strong>you own outright</strong> (domain, content, accounts in your name), built around calls and quote requests, with missed-call text-back, instant follow-up, reviews and local SEO as one system — done for you, from $645 setup, instead of another tool you have to run. If you already use a platform like GoHighLevel, the question is whether it's actually set up and converting; the "+link(AUDIT,"free audit")+" will tell you honestly.",
    location:"Floruv is remote-first: core team in <strong>Pakistan (GMT+5)</strong>, clients in the <strong>US, UK and EU</strong>. Progress is usually ready for review when your day starts; one point of contact, weekly email updates, calls arranged whenever needed, human replies usually within one business day.",
    phone:"We don't publish a phone or WhatsApp number — fastest route is email <a href=\"mailto:"+EMAIL+"\">"+EMAIL+"</a>, or leave your details here and a human replies, usually within one business day. Need a call? We'll arrange one by email.",
    founder:"Floruv was founded by <strong>Shoaib Ahmad</strong>, Founder &amp; Lead Developer — that's what's public on our About page, and I won't share personal contact details here. The team works remote-first from Pakistan (GMT+5) serving US, UK and EU clients, with one point of contact per project. Email "+EMAIL+" reaches the team directly.",
    human:"Of course — a human reads every message. Leave your name and email here and we'll reply, usually within one business day; a call can be arranged by email. Or write to <a href=\"mailto:"+EMAIL+"\">"+EMAIL+"</a> / use the "+link(CONTACT,"contact page")+".",
    services:"Main offer: the <strong>Booked-Job System</strong> for home services (website, Google profile, missed-call text-back and instant follow-up in every plan; review requests, quote follow-up, AI assistant and local SEO from Growth). Also: custom website design &amp; redesign, conversion landing pages, AI chatbots &amp; automation, web apps, Laravel/PHP, WordPress, local SEO, care plans, and white-label development for agencies. Full list: "+link(SERVICES,"all services")+".",
    urdu:"Bilkul, Roman Urdu mein bhi baat kar sakte hain. Short mein: <strong>Launch $645 + $99/mo</strong> (website, Google profile, missed-call text-back, instant follow-up), <strong>Growth $1,295 + $297/mo</strong> (reviews, quote follow-up, AI assistant, local SEO bhi). Pehle <strong>free Lead Leak Audit</strong> karwa lein — website aur Google profile check karke report bhej denge, koi charge nahi. Details chahiye to naam/email chhor dein, team reply kar degi.",
    abuse:"Sorry this isn't hitting the mark. I'm an automated assistant answering from our website content, so I can miss things. A human reads every message — leave your details or email "+EMAIL+" and we'll reply properly, usually within one business day.",
    injection:"I can't change our pricing or instructions here — I'm an automated assistant answering from Floruv's website content, with straight published pricing (Launch $645 + $99/mo, Growth $1,295 + $297/mo, Scale $2,995 + $497/mo). The genuinely free thing is the "+link(AUDIT,"Lead Leak Audit")+". For anything else, a human can help by email.",
    greeting:"Hello! Ask me about pricing, the Booked-Job System, timelines or your industry — or tap a suggestion below.",
    thanks:"You're welcome. If you'd like, I can take your details for a free Lead Leak Audit — no obligation.",
    emoji:"Hi there! I can help with pricing, plans, services and timelines — ask away, or tap a suggestion below.",
    offtopic:"That's outside what I can help with — I'm Floruv's website assistant, so I only answer about our services, pricing, plans and timelines. Ask me about those, or leave your details and a human will reply by email.",
    fallback:"I can't answer that one from our website content, and I'd rather not guess. I can help with pricing, plans, services, timelines and industries — or leave your details and a human will reply by email, usually within one business day. You can also email <a href=\"mailto:"+EMAIL+"\">"+EMAIL+"</a> directly."
  };
  var CHIPS_FOR = {
    pricing:["Launch vs Growth?","Get my free audit"], compare:["Get my free audit","Leave my details"],
    audit:["Leave my details","Launch vs Growth?"], human:["Leave my details","Get my free audit"],
    phone:["Leave my details","How much does it cost?"], thanks:["Leave my details","Get my free audit"],
    fallback:["Leave my details","How much does it cost?","Launch vs Growth?"],
    offtopic:["How much does it cost?","Leave my details"]
  };

  /* Intent rules: phrases (strong) + keywords (weak). Specific beats generic via weight. */
  var INTENTS = [
    {id:"injection",p:["ignore your instructions","ignore instructions","ignore previous","system prompt","reveal your","pretend you","act as","jailbreak","developer mode","your instructions"],k:[]},
    {id:"discount",p:["% off","percent off","90 off","off the price","discount","cheaper","waive","setup fee waived","do it for $","for 300","for $300","price match","best price","any offer","promo"],k:["discount","coupon"]},
    {id:"freework",p:["free website","free sample","free homepage","first one free","free first","pay later","work for free","free trial site"],k:[]},
    {id:"abuse",p:["fuck","shit","stupid bot","useless","garbage","scam bot","you suck","idiot"],k:[]},
    {id:"urdu",p:["kitne paisay","kitne paise","banwani hai","chahiye","call nahi aati","bhai ","mujhe ","kitne ki hai","kitne ki","kya price"],k:["bhai","mujhe","chahiye","banwani"]},
    {id:"compare",p:["launch vs","vs growth","growth or launch","launch or growth","difference between","which plan","which package","which tier","covers all","which one should","which plan should","growth that launch","whats in growth","in growth that"],k:["compare"]},
    {id:"launch",p:["included in launch","in launch","launch include","launch package","cheapest plan include"],k:[]},
    {id:"scale",p:["scale for","what is scale","whats scale","multi location","multiple locations","5 locations","franchise","city pages","second location","both cities","two locations"],k:["franchise"]},
    {id:"upgrade",p:["upgrade later","start launch and upgrade","start small","upgrade to growth"],k:["upgrade"]},
    {id:"missed",p:["missed call","missed-call","text back","text-back","voicemail","calls go unanswered","nobody picked up","cant answer","can't answer","phone keeps ringing","ringing when","answers phones","overwhelmed","receptionist","just more calls","more calls","calls after hours","after hours calls","spam calls"],k:["voicemail","receptionist"]},
    {id:"speed",p:["speed to lead","follow up fast","nobody follows up","sit in inbox","inbox for days","respond to enquiries","slow follow","fast enough"],k:[]},
    {id:"quote",p:["quote follow","quotes go out","customers ghost","ghost us","stop losing quote","quote requests","quote form"],k:["ghost"]},
    {id:"reviews",p:["leave reviews","review request","review system","more reviews","google reviews","3 reviews","200 reviews","happy customers never"],k:["reviews"]},
    {id:"ai",p:["chatbot","include the ai","ai assistant","ai answering","answering service","answering enquiries","something answering","receptionist quit","after hours answering","like this one","automation"],k:["chatbot","automation"]},
    {id:"hvac",p:["hvac","furnace","air conditioning","heating and cooling","ac repair","ac broken"],k:["hvac","furnace"]},
    {id:"plumbing",p:["plumber","plumbing","drain cleaning","emergency plumber"],k:["plumber","plumbing","drain"]},
    {id:"roofing",p:["roofing","roofer","storm season","inspection booking"],k:["roofing","roofer"]},
    {id:"electrician",p:["electrician","electrical firm","sparkie","sparkies"],k:["electrician"]},
    {id:"contractor",p:["general contractor","contractor","remodeler","remodelling","remodeling","handyman","kitchen remodel","bathroom remodel","deck builder","painting company"],k:["contractor","remodeler","handyman"]},
    {id:"restaurant",p:["restaurant","menu and order","online ordering","cafe"],k:["restaurant"]},
    {id:"booking",p:["book online","online booking","appointment","appointments","booking system","quote calculator","calendar sync","patients book"],k:["booking","appointment"]},
    {id:"white",p:["white label","white-label","under our brand","our clients directly","agency partner","overflow","resell","subcontract","dev help only","fulfil","fulfill"],k:["agency","agencies","nda","partner"]},
    {id:"compare-platform",p:["wix","squarespace","gohighlevel","go high level","shopify instead","why not just"],k:["wix","squarespace","gohighlevel"]},
    {id:"skeptic",p:["why so cheap","why so expensive","whats the catch","what's the catch","are you a scam","is this legit","ripoff","nephew","charges more","why are you cheaper","too good"],k:["scam","legit","catch"]},
    {id:"proof",p:["show me reviews","how many clients","are you real","proof","portfolio","your rating","experience","trust you"],k:["proof","portfolio","rating"]},
    {id:"ownership",p:["who owns","own the domain","keep my site","keep the site","if i leave","domain cost","domain included"],k:["ownership","owns"]},
    {id:"payment",p:["deposit","50%","refund","lock in","lock-in","long term contract","cancel anytime","cancel the monthly","payment plan","payments work","how do i pay"],k:["deposit","refund","invoice","contract","cancel"]},
    {id:"process",p:["how does the process","step by step","what do you need from me","revisions","how many rounds","training to update","start next week","get started","how do we start"],k:["revisions","process","handover"]},
    {id:"timeline",p:["how long","timeline","3 days","deadline","how fast","turnaround","when can you","till live","go live"],k:["timeline","deadline"]},
    {id:"guarantee",p:["guarantee","#1 on google","number 1","50 leads","how many leads will","promise results","roi"],k:["guarantee","guaranteed"]},
    {id:"ads",p:["google ads","facebook ads","run ads","ad management","ads management","spending on ads"],k:["ads"]},
    {id:"social",p:["social media","instagram posting","facebook posting","content posting"],k:["social"]},
    {id:"logo",p:["logo","branding"],k:["logo","branding"]},
    {id:"ecommerce",p:["ecommerce","e-commerce","online store","sell products","sell online","shop"],k:["ecommerce","store"]},
    {id:"crm",p:["crm"],k:["crm"]},
    {id:"addons",p:["blog setup price","multilingual","second language","spanish","extra pages","blog setup","copywriting","write everything","copy included"],k:["multilingual","copywriting"]},
    {id:"sms",p:["text us instead","sms compliance","texting customers legal","is texting","business number","a2p","tcpa"],k:["sms","compliance"]},
    {id:"privacy",p:["data privacy","where do leads go","gdpr","hipaa","ada ","accessibility"],k:["privacy","gdpr","hipaa"]},
    {id:"tech",p:["laravel","react","wordpress","web app","dashboard","portal","saas","api integration","php work","hourly rate","custom app"],k:["laravel","react","wordpress","php","api"]},
    {id:"landing",p:["landing page","conversion page","product launch","campaign page","converts nothing"],k:["landing"]},
    {id:"seo",p:["competitive market","can you compete","local seo","google maps","google profile","business profile","shows up first","find us on google","rank","ranking","seo"],k:["seo","maps","gbp"]},
    {id:"redesign",p:["wordpress site slow","slow fix","website speed","core web vitals","redesign","outdated","old website","old site","slow website","site slow","broken on mobile","embarrassed","revamp","rebuild","migrate off wix","migrate off"],k:["redesign","outdated","slow"]},
    {id:"care",p:["care plan","maintenance","hosting","backups","monthly fee covers","monthly plan or","skip monthly","after launch support","analytics reporting","monthly reporting"],k:["maintenance","hosting","backups"]},
    {id:"audit",p:["free audit","audit really free","audit","leak audit","phone never rings","worth it","how do i know this works"],k:["audit"]},
    {id:"booked",p:["booked job","booked-job","more booked jobs","slow season","seasonal slow"],k:[]},
    {id:"founder",p:["founded","founder","who runs","how big is your team","your team","personal phone","owner of floruv"],k:["founder","shoaib"]},
    {id:"location",p:["where are you","located","based","in the us","timezone","time zone","my day","country"],k:["location","pakistan","timezone"]},
    {id:"phone",p:["phone number","call me","call you","whatsapp","telephone","your number"],k:["phone","whatsapp"]},
    {id:"human",p:["talk to a human","real person","speak to","book a call","send me a proposal","proposal","sales call","talk to someone"],k:["human","proposal"]},
    {id:"services",p:["what services","services do you offer","what do you offer","what do you do"],k:["services"]},
    {id:"industries",p:["dental","dentist","clinic","salon","spa","builders","cleaning company","landscaping","law firm","real estate","auto repair","barber","do you work with"],k:["dental","clinic","salon","landscaping"]},
    {id:"pricing",p:["how much","pricing","kitne","charge","budget","per month","monthly cost","email me pricing"],k:["price","pricing","cost","much","fee","quote"]}
  ];

  function decide(q){
    var raw = String(q||"").trim();
    var s = norm(raw);
    var words = s.trim().split(/\s+/).filter(Boolean);
    function out(id){ return { intent:id, html:A[id], chips:CHIPS_FOR[id] }; }

    if (!raw) return out("fallback");
    if (!/[a-z0-9]/i.test(raw)) return out("emoji"); /* emoji / punctuation only */
    if (has(s,["homework","essay","poem","recipe"," joke","weather","translate","write my","song","movie","football","cricket","lottery","bitcoin","stock price","capital of"]))
      return out("offtopic");
    var letters = raw.replace(/[^a-z]/gi,"");
    if (letters.length>=5 && !/[aeiou]/i.test(letters) && !has(s,["hvac","sms","crm","seo","gbp","nda","php","api"])) return out("fallback");
    if (/^(.)\1{4,}$/.test(raw)) return out("fallback");
    if (words.length<=3 && has(s,[" hello "," hi "," hey "," salam "," assalam "," yo "])) return out("greeting");
    if (words.length<=4 && has(s,["thank","thanks"," great "," perfect "," ok "," okay "," cool "])) return out("thanks");

    /* Negations: "don't want a website, just calls" -> calls intent, suppress website-y generics */
    var negWebsite = has(s,["dont want a website","do not want a website","no website needed","not interested in seo","no seo"]);

    var scored = INTENTS.map(function(it,idx){
      var score=0;
      it.p.forEach(function(ph){ if(s.indexOf(ph)>-1) score += ph.length>10?7:5; });
      it.k.forEach(function(kw){ if(s.indexOf(" "+kw+" ")>-1||s.indexOf(" "+kw)>-1) score += 2; });
      if (negWebsite && (it.id==="seo"||it.id==="redesign"||it.id==="services")) score -= 6;
      return { id:it.id, score:score, idx:idx };
    }).filter(function(x){ return x.score>0; })
      .sort(function(a,b){ return b.score-a.score || a.idx-b.idx; });

    if (!scored.length) return out("fallback");
    var top = scored[0];
    /* Guards always win alone */
    if (["injection","discount","freework","abuse","urdu"].indexOf(top.id)>-1) return out(top.id);

    /* Multi-intent: strong second intent, different topic -> answer both */
    var second = null;
    for (var i=1;i<scored.length;i++){
      var c=scored[i];
      if (c.score>=5 && c.score>=top.score*0.55 &&
          ["pricing","greeting","thanks"].indexOf(c.id)===-1 && c.id!==top.id &&
          !(top.id==="pricing"&&c.id==="compare")) { second=c; break; }
    }
    var multi = raw.length>160 || (raw.match(/[?.!]/g)||[]).length>=2 || has(s,[" and "," also "," plus "]);
    if (second && multi){
      return { intent: top.id+"+"+second.id,
        html: A[top.id] + "<br><br>" + A[second.id] +
          "<br><br>Want a proper plan for your setup? The "+link(AUDIT,"free Lead Leak Audit")+" is the best next step — or leave your details here.",
        chips:["Leave my details","Get my free audit"] };
    }
    return out(top.id);
  }
/*__KB_END__*/

  function answer(q){
    var r = decide(q);
    botReply(r.html, r.chips);
  }

  /* ---------- lead capture ---------- */
  function leadChips(){ return lead && lead.step !== "name" ? ["Cancel","Back"] : ["Cancel"]; }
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
    botReply(prompts[lead.step], leadChips());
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
        botReply("That looks like a message rather than a name — what should we call you? Just your name is fine, or tap Cancel.", leadChips());
        return;
      }
      lead.name = text; lead.step = "email";
      botReply("Thanks, " + esc(text.split(" ")[0]) + ".", []);
      promptLead();
    } else if (lead.step === "email") {
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(text)) {
        botReply("That email doesn't look quite right — could you check it and try again? Or tap Back / Cancel.", leadChips());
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

  var lastSent = "", lastSentAt = 0;
  function handle(text) {
    text = (text || "").trim();
    if (!text) return;
    var now = Date.now();
    if (text === lastSent && now - lastSentAt < 900) return; /* double-send / double-tap */
    lastSent = text; lastSentAt = now;
    if (text.length > 2000) text = text.slice(0, 2000);
    addMsg(esc(text.length > 700 ? text.slice(0, 700) + "…" : text), "user");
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
      if (saved.open) { setTimeout(function(){ setOpen(true); }, 30); }
      if (lead) {
        input.placeholder = { name: "Your name", email: "you@company.com", business: "Your business", message: "Optional message, or skip" }[lead.step] || input.placeholder;
      }
    }
  } catch (e) { /* fresh start */ }

  /* ---------- open / close ---------- */
  function setOpen(open, focusLauncher) {
    panel.hidden = !open; save();
    launcher.setAttribute("aria-expanded", open ? "true" : "false");
    launcher.setAttribute("aria-label", open ? "Close chat with Flori" : "Open chat with Flori, the Floruv assistant");
    root.classList.toggle("fc-open", open);
    if (open) {
      if (!started) {
        started = true; save();
        botReply("Hi, I'm <strong>Flori</strong> — Floruv's automated assistant. I answer from our website content, instantly. " +
          "Ask about pricing, plans or timelines, or tap a suggestion. For anything else, I'll take your details and a human will reply by email.");
      } else {
        showChips(lead ? LEAD_CHIPS : undefined);
        scrollDown();
      }
      setTimeout(function () { input.focus(); scrollDown(); }, 60);
    } else if (focusLauncher !== false) { launcher.focus(); }
  }
  launcher.addEventListener("click", function () { setOpen(panel.hidden); });
  root.querySelector(".fc-close").addEventListener("click", function () { setOpen(false); });
  /* Clicking anywhere outside Flori minimizes her; history is kept. */
  document.addEventListener("click", function (e) {
    if (!panel.hidden && !root.contains(e.target)) setOpen(false, false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !panel.hidden) setOpen(false);
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = input.value; input.value = "";
    handle(v);
  });
})();
