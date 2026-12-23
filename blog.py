"""Floruv blog articles.

Each post becomes /blog/<slug>/. Text placeholders (filled at build time):
  {CALC} {PRICING} {CUSTOM} {REDESIGN} {LOCAL_SEO} {CARE} {AUDIT} {CONTACT} {BOOKED}
  {STARTER} {GROWTH} {CARE_P} {SEO_P}         -> links / prices from CONFIG
  {IND:<slug>}  {POST:<slug>}                  -> links to industry pages / other posts
Every statistic links to its source in the post's `sources` list.
"""

BLOG_POSTS = [
    # ------------------------------------------------------------------ 0 (newest)
    dict(
        slug="speed-to-lead-missed-call-text-back-contractors",
        title="Speed to Lead for Contractors: How Missed-Call Text-Back and Fast Follow-Up Win More Jobs",
        seo_title="Speed to Lead for Contractors | Missed-Call Text-Back Guide — Floruv",
        desc="Missed calls and slow replies cost HVAC, plumbing, roofing and electrical companies booked jobs. Here’s the follow-up system that fixes it — templates included.",
        date="2026-12-23", read_min=7, category="Lead generation",
        excerpt="Contractors rarely lose jobs on price. They lose them in the gap between an enquiry and a response. Here’s the system that closes that gap.",
        toc=[("missed-lead", "What counts as a “missed lead”?"), ("instant-alert", "Step 1: Instant owner alert"), ("acknowledgement", "Step 2: Immediate acknowledgement"), ("text-back", "Step 3: Missed-call text-back"), ("qualification", "Step 4: Qualification questions"), ("booking", "Step 5: Booking or callback offer"), ("quote-follow-up", "Step 6: Quote follow-up sequence"), ("review-request", "Step 7: Review request after the job"), ("cant-do", "What this system can’t do"), ("diy", "DIY or done-for-you?"), ("audit", "Start with the audit")],
        body="""
<p>Most HVAC, plumbing, roofing and electrical companies don’t lose jobs because their prices are wrong or their work is poor. They lose jobs in the gap between a customer reaching out and somebody responding. A call goes to voicemail during a job. A website form lands in an inbox nobody checks until evening. A quote is sent, then never mentioned again. In each case, the customer does the rational thing: they contact the next company on the list, and whoever responds first usually gets the conversation — and often the job.</p>
<p>“Speed to lead” means closing that gap: how fast a new enquiry gets a meaningful first response, and whether follow-up continues until the customer books or declines. Here’s the system, step by step, with templates you can adapt.</p>

<h2 id="missed-lead">What counts as a “missed lead”?</h2>
<p>A missed lead is any enquiry that doesn’t get a timely, useful response. For most contractors, they leak from five places:</p>
<ol>
<li><strong>Missed calls</strong> — especially after hours, during peak season, or when the whole team is on jobs.</li>
<li><strong>Unanswered forms and chats</strong> — a form that only sends an email to a busy inbox is a slow system by design.</li>
<li><strong>Stale quotes</strong> — estimates sent once and never followed up, even though customers often decide days later.</li>
<li><strong>Weak Google presence</strong> — an incomplete Google Business Profile or few recent reviews, so searchers choose a competitor before ever calling.</li>
<li><strong>No reactivation</strong> — past customers and old quotes never contacted again when a relevant season or service comes around.</li>
</ol>
<p>You don’t need to fix all five at once. But you do need to know which ones are leaking, because each one needs a different fix. That’s exactly what our <a href="{AUDIT}">Free Lead Leak Audit</a> checks.</p>

<h2 id="instant-alert">Step 1: Instant owner alert</h2>
<p>The first fix is visibility. Every new call, form submission and chat should trigger an immediate alert to the owner or office — not sit in an inbox. If you know a lead arrived the minute it arrives, a human can often respond while the customer is still comparing companies. This single step costs almost nothing and changes behaviour immediately, because missed leads stop being invisible.</p>

<h2 id="acknowledgement">Step 2: Immediate acknowledgement</h2>
<p>If a human can’t respond straight away, the customer should still hear from you within moments. An automated text or email that says, in plain language, “Thanks — we’ve received your request and will reply by [time]” sets an expectation and stops the customer from immediately calling a competitor. The key is honesty: promise a response window you can actually keep.</p>
<p>A simple template:</p>
<blockquote class="note"><p>Hi [Name], thanks for contacting [Company]. We’ve received your request about [service] and will get back to you by [time] today. If it’s urgent, reply to this message and we’ll prioritise it.</p></blockquote>

<h2 id="text-back">Step 3: Missed-call text-back</h2>
<p>This is the highest-impact piece for most contractors. When a call is missed, the caller automatically receives a text message within moments, opening a conversation that voicemail never would. Most people won’t leave a voicemail; many will reply to a text.</p>
<blockquote class="note"><p>Hi, this is [Company] — sorry we missed your call. How can we help? Reply here with a few details and we’ll get straight back to you.</p></blockquote>
<p>Two important rules. First, texting customers requires proper consent and, in the US, A2P 10DLC registration for business messaging — any provider who skips this is putting your number at risk of being filtered or blocked. Second, every message needs a working opt-out, and opt-outs must be honoured immediately. A good system handles both by design; that’s part of what we set up inside the <a href="{BOOKED}">Booked-Job / Missed-Lead System</a>.</p>

<h2 id="qualification">Step 4: Qualification questions</h2>
<p>A fast response is only useful if it moves the job forward. Short qualification questions — what service, what area, how urgent, any photos of the problem — let you prioritise emergencies, decline out-of-area work politely, and arrive at the callback already informed. This can be handled by a person, or by an AI assistant working from answers you’ve approved, with a clear handoff to a human whenever a conversation goes beyond those answers. The assistant should always be honest that it’s an assistant; customers accept automation they can see through far more readily than automation pretending to be a person.</p>

<h2 id="booking">Step 5: Booking or callback offer</h2>
<p>Every follow-up should end with a concrete next step: a booked visit, a scheduled callback, or a request for the information needed to quote. “We’ll be in touch” is where leads go to die. “Can we come Thursday between 9 and 11, or is Friday better?” is how jobs get booked.</p>

<h2 id="quote-follow-up">Step 6: Quote follow-up sequence</h2>
<p>Quotes deserve their own system, because this is where high-value work quietly disappears. A short, polite sequence over the following days — checking the customer received the quote, answering questions, and giving a clear way to say yes — recovers jobs that were never lost on price, just on silence. Three touches is a sensible starting point; then stop. Persistence is professional, pressure is not, and every message should make it easy to decline.</p>
<blockquote class="note"><p>Hi [Name], just checking you received our quote for [job]. Happy to answer any questions or adjust the scope if needed — would a quick call help?</p></blockquote>

<h2 id="review-request">Step 7: Review request after the job</h2>
<p>Once the job is done and the customer is happy, ask for a Google review while the experience is fresh — with a direct link, so it takes seconds. Reviews are what make the next customer choose you before calling, which means this step feeds the top of the same system. Ask every happy customer, never pay for reviews, and respond to the ones you receive.</p>

<h2 id="cant-do">What this system can’t do</h2>
<p>Honesty matters here. A follow-up system cannot create demand that doesn’t exist, fix pricing that’s wrong for your market, or close jobs your team doesn’t want. It also can’t guarantee booked jobs, rankings or revenue — anyone who promises that is selling you a story. What it does is remove the response-time leaks between the enquiries you already earn and the jobs you could already win. For most home-service companies, that gap is where the cheapest growth is hiding.</p>

<h2 id="diy">DIY or done-for-you?</h2>
<p>You can assemble this yourself from individual tools: a texting platform, form notifications, a CRM, review software. The tools are the easy part. The work is in the setup — consent and A2P registration, message templates, qualification rules, calendar and CRM connections, testing every path so nothing silently fails, and maintaining it as your services and seasons change.</p>
<p>That’s the gap Floruv fills. Our Booked-Job / Missed-Lead System combines a conversion-focused website, Google Business Profile and review flow, missed-call text-back, instant follow-up, quote follow-up and an AI assistant for after-hours enquiries — set up for a fixed price and managed monthly. Launch is $995 setup + $149/mo, Growth is $1,795 + $297/mo (founding setup $1,295 for our first five Growth clients), and Scale is $2,995 + $497/mo. Full details are on our <a href="{PRICING}">pricing page</a>.</p>
<p>Our background: a 4.9 rating across 327 reviews and 500+ completed projects on Fiverr. We’re a Pakistan-based team serving clients in the US, UK and EU, and we’d rather show you exactly where your leads leak than ask you to take our word for it.</p>

<h2 id="audit">Start with the audit</h2>
<p>Before buying anything — from us or anyone — find out where your leads actually leak. Our <a href="{AUDIT}">Free Lead Leak Audit</a> checks your call handling, form response, Google presence, reviews and website conversion, and shows you the top fixes in priority order. If your follow-up is already tight, we’ll tell you. If it isn’t, you’ll know exactly what to fix first.</p>
""",
        faqs=[("What is missed-call text-back?", "Missed-call text-back automatically sends a text message to a caller whose call you missed, so the conversation can continue by text instead of ending at voicemail. In the US it requires documented consent handling and A2P 10DLC registration for business messaging, plus a working opt-out on every message."),
              ("How fast should a contractor respond to a new lead?", "As fast as operationally possible — an automated acknowledgement immediately, and a human response within your stated business hours. The goal is minutes, not hours, because customers typically contact more than one company and the first useful response usually gets the conversation."),
              ("Do I need a new website to fix missed leads?", "Not necessarily. Text-back, instant alerts and follow-up sequences can be added to many existing websites. A new or rebuilt site helps when the pages themselves aren’t converting visitors into calls and enquiries — an audit will tell you which problem you actually have."),
              ("Can an AI assistant book jobs for my company?", "It can capture job details, ask qualification questions you’ve approved, and book a visit or request a callback according to rules you set — with honest disclosure that it’s an assistant and a handoff to a human for anything outside those rules, including emergencies."),
              ("Will a follow-up system guarantee more booked jobs?", "No — and be cautious of anyone who guarantees that. A follow-up system removes response-time leaks so more of the enquiries you already receive turn into conversations. Demand, pricing and closing remain your business’s strengths to bring."),
              ("What does the Booked-Job System cost?", "Launch is $995 setup + $149/mo, Growth is $1,795 setup + $297/mo (founding setup $1,295 for the first five Growth clients), and Scale is $2,995 setup + $497/mo. See our <a href=\"{PRICING}\">pricing page</a> for what’s included in each plan.")],
        sources=[],
        related=["services/booked-job-system/", "pricing/", "free-website-audit/"],
    ),
    # ------------------------------------------------------------------ 1
    dict(
        slug="small-business-website-cost",
        title="How Much Does a Small Business Website Cost in 2026?",
        seo_title="Small Business Website Cost in 2026: Real Prices | Floruv",
        desc="What a small business website really costs in 2026: DIY builders, freelancers and agencies compared, hidden costs, monthly fees and how to budget.",
        date="2026-12-10", read_min=9, category="Pricing",
        excerpt="DIY builders, freelancers, agencies and everything in between: what you actually pay, what’s hidden in the quote and how to budget.",
        toc=[("short-answer", "The short answer"), ("options", "Your four options compared"), ("what-moves-price", "What moves the price"), ("hidden-costs", "Costs that don’t show up in the quote"), ("monthly", "Ongoing monthly costs"), ("budget", "How much should you budget?"), ("red-flags", "Red flags in a website quote")],
        body="""
<h2 id="short-answer">The short answer</h2>
<p>A professional website for a small local business usually costs <strong>between $500 and $15,000</strong> to build, plus a small monthly amount to keep it hosted, secure and up to date. Where you land in that range depends mostly on <em>who</em> builds it and <em>how many pages</em> you need, not on how fancy it looks.</p>
<p>Published guides agree on the bands: WP Engine’s 2026 guide puts freelancers at roughly $500-$5,000+ and agencies at $5,000-$15,000+ (<a href="https://wpengine.com/blog/how-much-does-a-small-business-website-cost-in-2026/" rel="noopener" target="_blank">WP Engine</a>), and Clutch reports that most web design projects reviewed on its platform cost less than $10,000 (<a href="https://clutch.co/resources/diy-website-versus-agency-web-design-outsourcing" rel="noopener" target="_blank">Clutch</a>). Trade-specific guides land in the same place: Jobber quotes $2,000-$10,000 for a roofing website built by a developer or agency (<a href="https://www.getjobber.com/academy/roofing/roofing-website-design/" rel="noopener" target="_blank">Jobber</a>).</p>
<p>Want a number for <em>your</em> business in 30 seconds? Try our <a href="{CALC}">website cost calculator</a>.</p>

<h2 id="options">Your four options compared</h2>
<div class="table-wrap"><table class="compare-table">
<thead><tr><th scope="col">Option</th><th scope="col">Typical cost to build</th><th scope="col">Who does the work</th><th scope="col">Best for</th></tr></thead>
<tbody>
<tr><td><strong>DIY website builder</strong></td><td>Monthly plan (Wix paid plans start around $17/month) + your time</td><td>You</td><td>Brand-new businesses testing an idea</td></tr>
<tr><td><strong>Freelancer</strong></td><td>$500-$5,000+</td><td>One person</td><td>Simple sites, if you find a reliable one</td></tr>
<tr><td><strong>Large agency</strong></td><td>$5,000-$15,000+</td><td>A team, often with an account manager in between</td><td>Bigger companies with complex needs</td></tr>
<tr><td><strong>Specialist small-business studio</strong></td><td>Packages for different budgets, e.g. Floruv from ${STARTER}</td><td>A small team with one point of contact</td><td>Local service businesses that want leads</td></tr>
</tbody></table></div>
<p class="note">Builder pricing from <a href="https://www.wix.com/blog/website-builder-vs-web-developer" rel="noopener" target="_blank">Wix</a>; freelancer and agency ranges from <a href="https://wpengine.com/blog/how-much-does-a-small-business-website-cost-in-2026/" rel="noopener" target="_blank">WP Engine</a>.</p>
<p>A DIY builder looks cheapest, but the real cost is your time, and the leads a slow, generic site quietly loses. Clutch’s data shows small businesses are split almost evenly: 54% hire a professional and 46% build the site themselves (<a href="https://clutch.co/resources/diy-website-versus-agency-web-design-outsourcing" rel="noopener" target="_blank">Clutch</a>).</p>

<h2 id="what-moves-price">What moves the price</h2>
<h3>1. Number of pages</h3>
<p>This is the biggest factor. A 5-page site (home, services, about, reviews, contact) is a very different job from a 20-page site with a page for every service and every town you cover. For local SEO, more focused pages usually mean more searches you can rank for. See <a href="{POST:website-not-getting-leads}">why service pages matter</a>.</p>
<h3>2. Writing the content</h3>
<p>Many quotes assume you’ll supply all the text. Writing clear, search-friendly copy for every page takes time, so it either adds cost or gets skipped, and skipped copy is the most common reason a new website doesn’t rank.</p>
<h3>3. Features</h3>
<p>Online booking, quote forms with photo uploads, menus, galleries, multilingual pages and payment links all add work. Most local businesses need two or three of these, not all of them.</p>
<h3>4. Custom design vs template</h3>
<p>A template is cheaper but looks like thousands of other sites. A custom design costs more but is built around your services and your customers’ decisions.</p>

<h2 id="hidden-costs">Costs that don’t show up in the quote</h2>
<ul>
<li><strong>Domain name</strong>: usually around $10-$20 a year.</li>
<li><strong>Hosting</strong>: shared hosting commonly runs $3-$15 a month (<a href="https://www.hostinger.com/uk/tutorials/how-much-small-business-website-cost/" rel="noopener" target="_blank">Hostinger</a>).</li>
<li><strong>Paid plugins or apps</strong>: booking tools, form builders and premium themes often have annual fees.</li>
<li><strong>Photography</strong>: real photos of your team and work beat stock images every time.</li>
<li><strong>Changes after launch</strong>: some providers charge by the hour for every small edit.</li>
</ul>

<h2 id="monthly">Ongoing monthly costs</h2>
<p>After launch, budget for two things:</p>
<ul>
<li><strong>Website care (maintenance)</strong>: updates, backups, security and small edits. Independent guides put a typical small business plan at about $75-$150 a month (<a href="https://fatlabwebsupport.com/blog/why-website-maintenance-matters-protecting-your-investment-with-fatlab/" rel="noopener" target="_blank">FatLab</a>). Floruv care plans start at ${CARE_P}/month (<a href="{CARE}">see what’s included</a>).</li>
<li><strong>Local SEO (optional)</strong>: ongoing work to climb Google Maps. Small business local SEO commonly runs from a few hundred dollars a month upward (<a href="https://hurrdatmarketing.com/seo-news/how-much-does-local-seo-cost" rel="noopener" target="_blank">Hurrdat</a>). Ours starts at ${SEO_P}/month (<a href="{LOCAL_SEO}">see Local SEO</a>).</li>
</ul>

<h2 id="budget">How much should you budget?</h2>
<p>For most local service businesses (contractors, cleaners, salons, clinics, restaurants), a sensible plan looks like this:</p>
<ol>
<li><strong>Build:</strong> a focused, custom 5-10 page website with real service pages and a clear way to call or book.</li>
<li><strong>Launch extras:</strong> Google Business Profile set up properly, Google Analytics and Search Console connected.</li>
<li><strong>Monthly:</strong> a care plan so the site stays fast and secure, and local SEO if you’re in a competitive area.</li>
</ol>
<p>Floruv’s Booked-Job System starts at ${STARTER} setup for Launch and ${GROWTH} setup for Growth, including website, Google profile, reviews and lead follow-up (<a href="{PRICING}">see full pricing</a>).</p>

<h2 id="red-flags">Red flags in a website quote</h2>
<ul>
<li><strong>You don’t own the website or domain.</strong> If you leave, you should be able to take everything with you.</li>
<li><strong>Long lock-in contracts</strong> for a simple brochure site.</li>
<li><strong>No mention of mobile speed or SEO basics</strong> like page titles, headings and a sitemap.</li>
<li><strong>Hourly billing with no cap</strong>: ask for a fixed price for a defined scope.</li>
<li><strong>No plan for after launch</strong>: who updates, backs up and secures the site?</li>
</ul>
<p>Not sure what your current website is costing you? <a href="{AUDIT}">Get a free Lead Leak Audit</a> and we’ll show you exactly what to fix first.</p>
""",
        faqs=[("How much does a basic small business website cost?", "A basic 5-page professional website typically costs from a few hundred dollars with a freelancer to several thousand with an agency. Floruv’s Launch Booked-Job System begins at ${STARTER} setup."),
              ("Is a website builder cheaper than hiring a designer?", "The monthly fee is lower, but you pay with your own time, and template sites often convert fewer visitors. For a business that relies on local leads, a professionally built site usually pays for itself faster."),
              ("What monthly costs should I expect?", "Hosting, domain renewal and, ideally, a care plan for updates, backups and security. Local SEO is an optional extra for competitive areas."),
              ("Why do website quotes vary so much?", "Quotes differ on page count, who writes the content, custom vs template design, features and whether ongoing support is included. Compare what’s included, not just the headline price.")],
        sources=[("WP Engine: How much does a small business website cost in 2026?", "https://wpengine.com/blog/how-much-does-a-small-business-website-cost-in-2026/"),
                 ("Clutch: DIY website vs agency web design", "https://clutch.co/resources/diy-website-versus-agency-web-design-outsourcing"),
                 ("Jobber: Roofing website design examples and costs", "https://www.getjobber.com/academy/roofing/roofing-website-design/"),
                 ("Wix: Website builder vs web developer", "https://www.wix.com/blog/website-builder-vs-web-developer"),
                 ("Hostinger: Small business website cost", "https://www.hostinger.com/uk/tutorials/how-much-small-business-website-cost/"),
                 ("FatLab: WordPress care plans: what they cost", "https://fatlabwebsupport.com/blog/why-website-maintenance-matters-protecting-your-investment-with-fatlab/"),
                 ("Hurrdat: How much does local SEO cost?", "https://hurrdatmarketing.com/seo-news/how-much-does-local-seo-cost")],
        related=["pricing/", "website-cost-calculator/", "services/custom-website-design/"],
    ),
    # ------------------------------------------------------------------ 2
    dict(
        slug="website-vs-google-business-profile",
        title="Website vs Google Business Profile: Do You Need Both?",
        seo_title="Website vs Google Business Profile: Do You Need Both? | Floruv",
        desc="Can a local business rely on a Google Business Profile alone? What each one does, where a profile falls short, and why the best local businesses use both.",
        date="2026-12-10", read_min=7, category="Local SEO",
        excerpt="Your Google Business Profile gets you found. Your website gets you chosen. Here’s what each one does, and why you need both.",
        toc=[("short-answer", "The short answer"), ("what-gbp-does", "What a Google Business Profile does well"), ("where-it-falls-short", "Where a profile alone falls short"), ("how-they-work-together", "How they work together"), ("ai-search", "What about AI search?"), ("checklist", "A simple setup checklist")],
        body="""
<h2 id="short-answer">The short answer</h2>
<p><strong>Yes, you need both.</strong> A free Google Business Profile (GBP) puts you on Google Maps and in the local results. Your website is where people decide to call you, and it feeds Google the detail it needs to rank you for more searches. You <em>can</em> create a profile without a website. The website field is optional (<a href="https://biziq.com/blog/can-you-use-google-business-without-a-website/" rel="noopener" target="_blank">BizIQ</a>), but relying on it alone leaves leads on the table.</p>

<h2 id="what-gbp-does">What a Google Business Profile does well</h2>
<ul>
<li>Shows your business on <strong>Google Maps</strong> and in the local “map pack”.</li>
<li>Displays your <strong>reviews</strong>, hours, phone number, photos and directions.</li>
<li>Lets customers call or get directions in one tap.</li>
<li>It’s <strong>free</strong>.</li>
</ul>
<p>Reviews on your profile carry real weight: Shopify, citing BrightLocal’s 2026 consumer survey, reports that 41% of consumers say they always read reviews when choosing a local business (<a href="https://www.shopify.com/ae/blog/google-reviews" rel="noopener" target="_blank">Shopify</a>).</p>

<h2 id="where-it-falls-short">Where a profile alone falls short</h2>
<h3>You don’t own it</h3>
<p>Your profile lives on Google’s platform. If it’s suspended or edited by mistake, your business can disappear from search overnight with no backup you control (<a href="https://biziq.com/blog/can-you-use-google-business-without-a-website/" rel="noopener" target="_blank">BizIQ</a>). Google has also changed what profiles offer before: in 2024 it shut down the free websites it used to provide inside Business Profiles.</p>
<h3>Limited room to sell</h3>
<p>A profile can’t properly explain each service, show a full project gallery, answer detailed questions or take a structured quote request. Customers comparing two or three businesses click through to the website to decide.</p>
<h3>Fewer searches you can rank for</h3>
<p>Your profile ranks mainly for your core category. A website with a page for every service and area you cover can show up for many more specific searches, like “emergency boiler repair [town]”, “deep cleaning [neighbourhood]” and so on.</p>
<h3>Ads need a landing page</h3>
<p>The moment you run Google or social ads, you need a page to send those clicks to (<a href="https://biziq.com/blog/can-you-use-google-business-without-a-website/" rel="noopener" target="_blank">BizIQ</a>).</p>

<h2 id="how-they-work-together">How they work together</h2>
<div class="table-wrap"><table class="compare-table">
<thead><tr><th scope="col"></th><th scope="col">Google Business Profile</th><th scope="col">Your website</th></tr></thead>
<tbody>
<tr><td>Main job</td><td>Get found on Maps</td><td>Get chosen and contacted</td></tr>
<tr><td>Who controls it</td><td>Google</td><td>You</td></tr>
<tr><td>Service detail</td><td>Short lists</td><td>A full page per service</td></tr>
<tr><td>Searches covered</td><td>Mostly your main category</td><td>Every service and area you target</td></tr>
<tr><td>Lead capture</td><td>Calls and messages</td><td>Calls, quote forms, bookings</td></tr>
</tbody></table></div>
<p>The two also reinforce each other: Google says local ranking is based on relevance, distance and prominence, and consistent information across your profile and website strengthens all three. Link your profile to your website, keep your name, address and phone identical on both, and make sure your services match.</p>

<h2 id="ai-search">What about AI search?</h2>
<p>More customers now ask ChatGPT or Google’s AI features to recommend a local business. Your website matters here too: in BrightLocal’s study of AI local search results, business websites made up 42% of all citations the AI tools used (<a href="https://www.brightlocal.com/research/local-ai-visibility-study/" rel="noopener" target="_blank">BrightLocal</a>). Clear service pages that plainly explain what you do, where and for whom are easier for these tools to understand and quote.</p>

<h2 id="checklist">A simple setup checklist</h2>
<ol>
<li>Claim and verify your Google Business Profile.</li>
<li>Choose the most accurate primary category, then add secondary ones.</li>
<li>Add your services, hours, photos and service area.</li>
<li>Build a website with a page for each main service and area.</li>
<li>Use the exact same business name, address and phone everywhere.</li>
<li>Link your profile to your website, ideally to the most relevant page.</li>
<li>Ask every happy customer for a review, and reply to every review.</li>
</ol>
<p>Want this handled for you? Our <a href="{LOCAL_SEO}">Local SEO service</a> covers Google Business Profile setup and management, and every <a href="{CUSTOM}">website we build</a> is structured for local search from day one.</p>
""",
        faqs=[("Can I have a Google Business Profile without a website?", "Yes. The website field is optional. But a profile alone limits how many searches you can rank for and how well you can convince customers to choose you."),
              ("Does having a website help my Google Maps ranking?", "A well-structured website that matches your profile’s services and contact details strengthens the relevance and prominence signals Google uses for local ranking."),
              ("Is a Facebook page enough instead of a website?", "No. Like a Business Profile, a social page is on someone else’s platform, ranks for few searches and gives you little room to explain services or capture quotes."),
              ("What should I link my Google Business Profile to?", "Usually your home page or, for a business with one main service, that service page. Make sure the page loads fast and has a clear call or booking button.")],
        sources=[("BizIQ: Can you use Google Business without a website?", "https://biziq.com/blog/can-you-use-google-business-without-a-website/"),
                 ("Shopify: How to get Google reviews (citing BrightLocal 2026)", "https://www.shopify.com/ae/blog/google-reviews"),
                 ("BrightLocal: Local AI visibility study", "https://www.brightlocal.com/research/local-ai-visibility-study/")],
        related=["services/local-seo/", "services/custom-website-design/", "free-website-audit/"],
    ),
    # ------------------------------------------------------------------ 3
    dict(
        slug="website-not-getting-leads",
        title="Why Your Small Business Website Isn’t Getting Leads (12 Fixes)",
        seo_title="Website Not Getting Leads? 12 Proven Fixes | Floruv",
        desc="Getting visits but no calls? The 12 most common reasons small business websites don’t generate leads, and exactly how to fix each one.",
        date="2026-12-10", read_min=10, category="Conversion",
        excerpt="Traffic but no calls? These are the 12 problems we find most often when we audit local business websites, and how to fix each one.",
        toc=[("diagnose", "First: is it traffic or conversion?"), ("found", "Problems that stop people finding you"), ("trust", "Problems that stop people trusting you"), ("action", "Problems that stop people contacting you"), ("follow-up", "The problem after the form"), ("plan", "A 30-day fix plan")],
        body="""
<h2 id="diagnose">First: is it traffic or conversion?</h2>
<p>A website that “doesn’t work” has one of two problems. Either <strong>not enough of the right people find it</strong>, or <strong>the people who visit don’t contact you</strong>. Open Google Search Console and your analytics: if visits are very low, start with fixes 1-4. If people visit but don’t call or fill in forms, jump to fixes 5-11.</p>

<h2 id="found">Problems that stop people finding you</h2>
<h3>1. One “Services” page for everything</h3>
<p>Google ranks pages, not businesses. A single page listing ten services can’t rank well for any of them. Give each main service its own page with its own title, headline and details, like “bathroom remodel in [city]” and “kitchen remodel in [city]” are different searches with different buyers.</p>
<h3>2. No pages for the areas you serve</h3>
<p>If you cover several towns, a page for each (with genuinely local detail like nearby projects and reviews, not copy-pasted text) helps you show up beyond your own postcode.</p>
<h3>3. Missing SEO basics</h3>
<p>Every page needs a unique title tag, a clear H1 headline, a meta description, descriptive image names and alt text, and the site needs an XML sitemap submitted to Google Search Console. It sounds basic; many small business sites still get it wrong, or are accidentally hidden from Google by a leftover “noindex” setting from the build.</p>
<h3>4. A neglected Google Business Profile</h3>
<p>Your profile and your website work as a pair. Wrong categories, missing services or inconsistent phone numbers weaken both. Read <a href="{POST:website-vs-google-business-profile}">website vs Google Business Profile</a> for the full setup.</p>

<h2 id="trust">Problems that stop people trusting you</h2>
<h3>5. The page talks about you, not them</h3>
<p>“Family-owned since 1998, passionate about quality” tells a visitor nothing they need. Lead with their problem and your solution: what you do, where, how fast, and what it costs or how to get a price. Plain explanations also help AI search tools. LocalIQ notes that AI results favour pages that clearly explain what a business does over pages written to persuade (<a href="https://localiq.com/blog/ai-overviews/" rel="noopener" target="_blank">LocalIQ</a>).</p>
<h3>6. Stock photos everywhere</h3>
<p>Customers recognise stock images instantly. Real photos of your team, vehicles and finished work are one of the cheapest, strongest trust signals you can add.</p>
<h3>7. Reviews hidden or missing</h3>
<p>Put two or three real reviews next to every call to action, not on a separate page nobody visits. Show licences, insurance, certifications and guarantees where people are deciding.</p>
<h3>8. It looks outdated</h3>
<p>An old design makes a good business look small, and it often hides deeper problems like slow speed and broken mobile layouts. If the site is more than five or six years old, a <a href="{REDESIGN}">redesign</a> is usually faster than patching it.</p>

<h2 id="action">Problems that stop people contacting you</h2>
<h3>9. Slow on mobile</h3>
<p>Most local searches happen on phones, often in a hurry. Heavy page builders, huge images and too many plugins make pages crawl. Compress images, remove what you don’t use, and test on a real phone over mobile data.</p>
<h3>10. No obvious next step</h3>
<p>Every page needs one clear action: a tap-to-call button, a short quote form or a “Book now” button, visible without scrolling on a phone. If the only form lives on the contact page, many visitors never find it.</p>
<h3>11. Forms that ask too much</h3>
<p>Name, phone or email, what they need, and where. That’s usually enough for a first contact. Every extra field loses people.</p>
<h3>12. Not accessible</h3>
<p>Low-contrast text, missing labels and buttons that don’t work with a keyboard shut out real customers, and in the US they also create legal risk: Seyfarth Shaw counted 5,006 federal disability-access lawsuits in the first half of 2026, many over websites (<a href="https://stacker.com/stories/small-business/website-accessibility-lawsuits-are-rising-and-smaller-businesses-are" rel="noopener" target="_blank">Stacker / Clym</a>).</p>

<h2 id="follow-up">The problem after the form</h2>
<p>Sometimes the website works and the leads die afterwards. Check that form notifications actually reach an inbox someone reads, that the phone number on the site rings through, and that someone replies the same day. A website can’t fix slow follow-up.</p>

<h2 id="plan">A 30-day fix plan</h2>
<ol>
<li><strong>Week 1:</strong> fix the basics: clickable phone number, a call or quote button on every page, working forms, correct contact details.</li>
<li><strong>Week 2:</strong> replace stock photos with real ones and add reviews next to every call to action.</li>
<li><strong>Week 3:</strong> split your services into separate pages and fix titles, headings and the sitemap.</li>
<li><strong>Week 4:</strong> speed up the mobile site and tidy your Google Business Profile.</li>
</ol>
<p>Prefer a second pair of eyes? <a href="{AUDIT}">Request a free Lead Leak Audit</a>. We’ll check speed, mobile, SEO and conversions and send you a prioritised fix list.</p>
""",
        faqs=[("Why does my website get traffic but no calls?", "Usually the page doesn’t answer the visitor’s question fast enough, doesn’t build trust, or doesn’t make the next step obvious on a phone. Fixes 5-11 in this guide cover the common causes."),
              ("How long does it take to see more leads after fixing my website?", "Conversion fixes like clearer calls to action can help within days. SEO improvements such as new service pages typically take weeks to months to show in search results."),
              ("Do I need a new website or can I fix my current one?", "If the site is reasonably modern and fast, targeted fixes are often enough. If it’s slow, hard to update or more than five or six years old, a redesign is usually more cost-effective."),
              ("What is a good number of fields for a contact form?", "For a first enquiry, three to five: name, phone or email, what they need and where. You can collect more detail once you’re talking.")],
        sources=[("LocalIQ: How AI Overviews are changing local visibility", "https://localiq.com/blog/ai-overviews/"),
                 ("Stacker / Clym: Website accessibility lawsuits are rising", "https://stacker.com/stories/small-business/website-accessibility-lawsuits-are-rising-and-smaller-businesses-are")],
        related=["free-website-audit/", "services/website-redesign/", "services/local-seo/"],
    ),
]
