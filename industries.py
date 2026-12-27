"""Industry landing pages for the Floruv site.

Each entry becomes one page at /industries/<slug>/.  Placeholders in text:
  {STARTER} {GROWTH}            -> starting prices from CONFIG
  {LOCAL_SEO} {REDESIGN} {CUSTOM} {CARE} {WORK} {AUDIT}  -> links to those pages
  {IND:<slug>}                  -> link to another industry page
"""

INDUSTRY_DATA = [
    # ------------------------------------------------------------------ HOME SERVICES
    dict(
        slug="contractor-website-design", label="Contractors & Remodelers", icon="hammer",
        card="Websites for remodelers, electricians, painters and handymen that turn searches into quote requests.",
        title="Contractor Website Design | Remodelers & Electricians | Floruv",
        desc="Contractor website design for remodelers, electricians, painters, handymen and general contractors. Fast, mobile-first sites that generate calls and quotes.",
        h1="Contractor website design",
        lead="Websites for remodelers, electricians, painters, handymen and general contractors, built to win local searches and bring in quote requests.",
        intro="""<h2>Websites that book more jobs</h2>
<p>Homeowners usually search on their phone, compare two or three contractors, and call the one that looks the most trustworthy. A strong <strong>contractor website design</strong> makes that decision easy: a clear phone button, proof of quality work, and service pages for exactly what they need.</p>
<p>We build websites for general contractors, remodelers, kitchen and bath specialists, electricians, painters, handymen and flooring companies. Roofers, plumbers and HVAC companies have their own pages: see <a href="{IND:roofing-website-design}">roofing website design</a>, <a href="{IND:plumbing-website-design}">plumbing website design</a> and <a href="{IND:hvac-website-design}">HVAC website design</a>.</p>
<h2>Built to rank for “service + city” searches</h2>
<p>Each core service gets its own page, for example kitchen remodeling, bathroom remodeling and home additions, plus pages for the towns you serve. Combined with <a href="{LOCAL_SEO}">local SEO</a> and a well-managed Google Business Profile, this is how contractors climb the map results.</p>
<p>Already have a site that isn’t bringing in work? Our <a href="{REDESIGN}">website redesign</a> keeps your rankings while upgrading everything else.</p>""",
        features=[("Click-to-call everywhere", "A sticky call button on mobile so customers reach you in one tap."),
                  ("Quote request forms", "Short forms that capture job type, location and photos."),
                  ("Service pages", "One page per service to rank for specific searches."),
                  ("Service-area pages", "Pages for the towns and neighbourhoods you cover."),
                  ("Project gallery", "Before-and-after photos that prove the quality of your work."),
                  ("Reviews & credentials", "Google reviews, licences, insurance and warranties up front."),
                  ("Financing info", "Explain payment and financing options clearly."),
                  ("Fast mobile speed", "Pages that load quickly even on weak signal.")],
        faqs=[("How much does a contractor website cost?", "Our contractor websites start at ${STARTER}, with most growing businesses choosing the ${GROWTH} package for extra service and area pages."),
              ("Which contractors do you build websites for?", "General contractors, remodelers, electricians, painters, handymen, flooring, decking and other home improvement businesses."),
              ("Will my contractor website help me get more leads?", "It’s designed to. Clear calls to action, quote forms, reviews and local SEO structure all work together to turn searches into enquiries."),
              ("Can I show my past projects?", "Yes. We build an easy-to-update gallery for before-and-after photos and project stories.")],
    ),
    dict(
        slug="roofing-website-design", label="Roofing Companies", icon="roof",
        card="Roofing websites with storm-damage pages, inspection forms and project galleries that win high-value jobs.",
        title="Roofing Website Design for Roofing Companies | Floruv",
        desc="Roofing website design that wins high-value jobs: roof repair and replacement pages, free inspection forms, storm-damage content and local SEO.",
        h1="Roofing website design",
        lead="Websites for roofing companies that turn storm-season searches into inspection bookings, with service pages, project galleries and local SEO.",
        intro="""<h2>Win the homeowner’s trust in seconds</h2>
<p>A new roof is one of the biggest purchases a homeowner makes, so they look hard for proof before they call. Good <strong>roofing website design</strong> shows that proof quickly: real projects, warranties, manufacturer certifications, reviews and a simple way to book a free inspection.</p>
<p>We build roofing websites with dedicated pages for roof repair, roof replacement, storm and hail damage, gutters, siding and commercial roofing, each written to rank in the towns you serve.</p>
<h2>Ready for storm season</h2>
<p>When a storm hits, search demand spikes overnight. Your site should load fast, show an emergency number and make inspection requests effortless. Pair it with <a href="{LOCAL_SEO}">local SEO</a> so you appear in the map results when it matters most.</p>""",
        features=[("Free inspection form", "Collect address, roof type and photos in one short form."),
                  ("Repair & replacement pages", "Separate pages for each roofing service you offer."),
                  ("Storm damage content", "Pages that explain hail, wind and insurance claim help."),
                  ("Project gallery", "Before-and-after photos with materials and location."),
                  ("Certifications", "Manufacturer badges, warranties and licences shown clearly."),
                  ("Service-area pages", "Rank in every town and suburb you cover."),
                  ("Financing options", "Explain payment plans to remove price objections."),
                  ("Emergency call button", "One tap to call for urgent leaks and storm damage.")],
        faqs=[("How much does a roofing website cost?", "Roofing websites start at ${STARTER}; the ${GROWTH} Growth package adds the full system for service-area and storm-damage pages."),
              ("Can you add an inspection booking form?", "Yes. Every roofing site includes a free inspection request form delivered straight to your inbox."),
              ("Will my roofing website rank in my city?", "We structure every page for “roofing + city” searches. For stronger map rankings we recommend adding our Local SEO service."),
              ("Can I show manufacturer certifications?", "Yes. We display certifications, warranties and licences where they build the most trust.")],
    ),
    dict(
        slug="hvac-website-design", label="HVAC Companies", icon="wrench",
        card="HVAC websites built for emergency calls, online booking and maintenance-plan sign-ups, with missed-call text-back.",
        title="HVAC Website Design That Books Jobs | Floruv",
        desc="HVAC website design built for emergency calls, online booking and maintenance-plan sign-ups — with missed-call text-back so no lead is lost. Websites from $995.",
        h1="HVAC website design that turns searches into booked jobs",
        lead="Websites for heating and air conditioning companies, built for emergency calls, online booking and maintenance-plan sign-ups — with a follow-up system behind the site so no lead is lost.",
        intro="""<h2>Built for the moment the AC dies</h2>
<p>When the AC dies in a heatwave or the furnace stops on the coldest night of the year, homeowners don’t compare five websites. They call the first HVAC company that looks reliable, serves their area, and makes calling effortless. Your website has seconds to be that company.</p>
<p>Floruv builds <strong>HVAC websites</strong> around that moment: your number, service area and availability in front of the visitor instantly — and a system behind the site that follows up every lead, even the ones who call after hours. Also run a plumbing division? See our <a href="{IND:plumbing-website-design}">plumbing website design</a> page.</p>
<h2>A website is only half the system</h2>
<p>Most HVAC websites lose jobs after the click: the call comes in during a job, nobody answers, and the homeowner dials the next company. Floruv pairs your website with missed-call text-back and instant lead follow-up, so every enquiry gets a response in seconds — nights, weekends and peak season included. That is the <a href="{BOOKED}">Booked-Job System</a>, and our <a href="{LOCAL_SEO}">local SEO</a> keeps you visible in the map results when it matters most.</p>
<h2>What it costs</h2>
<p>HVAC websites start at <strong>${STARTER}</strong> (Launch), with the full Booked-Job System — website, Google Business Profile foundation, review requests, missed-call text-back and monthly reporting — from <strong>${GROWTH}</strong> setup (Growth). For comparison, established US HVAC web-design firms commonly charge $249–$1,000 a month, or $10,000 and up for a one-time build.</p>""",
        features=[("Emergency-first design", "Sticky click-to-call on mobile, 24/7 availability and service area visible without scrolling."),
                  ("One page per service", "AC repair, AC installation, furnace repair, heat pumps, ductless mini-splits, indoor air quality."),
                  ("Service-area pages", "A real page for every city and suburb you cover, to win “HVAC repair near me” across your territory."),
                  ("Maintenance-plan sign-ups", "Your plan gets its own page with clear benefits and an easy sign-up form."),
                  ("Seasonal offers", "Tune-up specials and coupons you can update before every summer and winter rush."),
                  ("Reviews & licences", "The trust signals customers check before they call, placed where they decide."),
                  ("Missed-call text-back", "Every missed call gets an instant text, so the conversation continues instead of moving on."),
                  ("Online booking", "Booking-request forms, or a connection to your field-service software.")],
        faqs=[("How much does an HVAC website cost?", "Floruv HVAC websites start at ${STARTER}. The ${GROWTH} Growth package adds the full system: service and service-area pages, missed-call text-back, review requests and monthly reporting. Many US HVAC marketing firms charge $249–$1,000/month or $10,000+ one-time for comparable scope."),
              ("Can customers book a service call online?", "Yes. We add a booking-request form, or connect your field-service software if it offers online booking, so requests land straight in your system."),
              ("We also do plumbing. Should it be one website?", "If you offer both under one brand, one website with clearly separated HVAC and plumbing sections usually works best. We build both structures."),
              ("Can you promote our maintenance plans?", "Yes — a dedicated maintenance-plan page with benefits and a simple sign-up form, linked from every service page."),
              ("How do we rank in more than one town?", "Service-area pages with real local details, plus a well-managed Google Business Profile, are the core of ranking across a service area."),
              ("What happens when we miss a call?", "With missed-call text-back, the caller instantly receives a text from your business, so the conversation continues instead of moving to a competitor.")],
    ),
    dict(
        slug="plumbing-website-design", label="Plumbing Companies", icon="wrench",
        card="Plumbing websites built for emergency calls, service bookings and maintenance plans, with missed-call text-back.",
        title="Plumbing Website Design That Books Jobs | Floruv",
        desc="Plumbing website design built for emergency calls, online booking and quote requests — with missed-call text-back so no job is lost. Websites from $995.",
        h1="Plumbing website design that turns searches into booked jobs",
        lead="Websites for plumbing companies, built for emergency calls, online booking and quote requests — with a follow-up system behind the site so no job is lost.",
        intro="""<h2>Built for the burst-pipe moment</h2>
<p>A burst pipe does not wait for office hours. When water is coming through the ceiling, a homeowner calls the first plumber who looks trustworthy, serves their area, and answers. If your website is slow, hard to use on a phone, or buries your number, that job goes to the next company on the list.</p>
<p>Floruv builds <strong>plumbing websites</strong> around that moment: your number, service area and availability in front of the visitor instantly — and a system behind the site that follows up every lead, even the ones who call while your team is under a sink. Heating and cooling as well? See our <a href="{IND:hvac-website-design}">HVAC website design</a> page.</p>
<h2>A website is only half the system</h2>
<p>Most plumbing websites lose jobs after the click: the call comes in during a job, nobody answers, and the homeowner dials the next plumber. Floruv pairs your website with missed-call text-back and instant lead follow-up, so every enquiry gets a response in seconds — nights, weekends and busy season included. Quote follow-up is built in too, so estimates you have already sent do not go quiet. That is the <a href="{BOOKED}">Booked-Job System</a>, and our <a href="{LOCAL_SEO}">local SEO</a> keeps you visible in the map results.</p>
<h2>What it costs</h2>
<p>Plumbing websites start at <strong>${STARTER}</strong> (Launch), with the full Booked-Job System — website, Google Business Profile foundation, review requests, missed-call text-back and monthly reporting — from <strong>${GROWTH}</strong> setup (Growth). No hourly billing and no surprise invoices: the price is fixed before we start, and you own your website, domain and accounts.</p>""",
        features=[("24/7 call button", "Sticky click-to-call for emergency jobs on mobile."),
                  ("Quote requests with photos", "Short forms with photo upload, so customers can show you the problem before you call back."),
                  ("One page per service", "Drain cleaning, water heaters, leak detection, repiping, sewer lines, bathroom plumbing."),
                  ("Maintenance plans", "A dedicated page that sells recurring service agreements."),
                  ("Service-area pages", "Rank across every city and suburb you cover."),
                  ("Offers you can update", "Drain specials, water-heater deals and seasonal checks you can change without a developer."),
                  ("Reviews & licences", "Trust signals customers check before calling."),
                  ("Fast mobile speed", "Quick pages for customers searching in a hurry.")],
        faqs=[("How much does a plumbing website cost?", "Floruv plumbing websites start at ${STARTER}. The ${GROWTH} Growth package adds the full system: service and service-area pages, missed-call text-back, review requests, quote follow-up and monthly reporting. Monthly plans start at $149 and cover care, updates and reporting."),
              ("Can customers book a plumber online?", "Yes. We add a booking-request form with photo upload, or connect your field-service software if it offers online booking, so requests land straight in your system."),
              ("We also do HVAC. Should it be one website?", "If you offer both under one brand, one website with clearly separated plumbing and HVAC sections usually works best. We build both structures."),
              ("How do we rank in more than one town?", "Service-area pages with real local details, plus a well-managed Google Business Profile, are the core of ranking across a service area. We set up both."),
              ("What happens when we miss a call?", "With missed-call text-back, the caller instantly receives a text from your business, so the conversation continues instead of moving to a competitor."),
              ("How long does it take to build?", "Most small business websites go live in 2 to 4 weeks, depending on the number of pages and how quickly content and approvals come in.")],
    ),
    dict(
        slug="cleaning-company-website-design", label="Cleaning Services", icon="sparkle",
        card="Cleaning company websites with instant quote forms, service pages and recurring booking options.",
        title="Cleaning Company Website Design | Floruv",
        desc="Cleaning company website design for residential, commercial and move-out cleaners: quote forms, recurring bookings, service pages and local SEO.",
        h1="Cleaning company website design",
        lead="Websites for residential, commercial and specialist cleaning companies, with quick quote forms, recurring bookings and pages that rank locally.",
        intro="""<h2>Make booking a clean effortless</h2>
<p>Most cleaning customers want three answers fast: what do you clean, how much does it cost, and when can you come? Smart <strong>cleaning company website design</strong> answers all three on the first screen and makes requesting a quote take less than a minute.</p>
<p>We build websites for house cleaners, maid services, commercial and office cleaners, carpet cleaners, window cleaners and move-in/move-out specialists.</p>
<h2>Built for recurring revenue</h2>
<p>Weekly and fortnightly clients are the heart of a cleaning business. We highlight recurring plans, trust signals like background checks and insurance, and real reviews. Pair your site with <a href="{LOCAL_SEO}">local SEO</a> to appear in “cleaners near me” searches.</p>""",
        features=[("Instant quote form", "Home size, cleaning type and frequency in one short form."),
                  ("Service pages", "Regular, deep, move-out, office and carpet cleaning."),
                  ("Recurring plans", "Weekly and fortnightly options presented clearly."),
                  ("Trust signals", "Insurance, background checks and satisfaction guarantee."),
                  ("Reviews", "Real customer reviews near every call to action."),
                  ("Service-area pages", "Pages for every neighbourhood you serve."),
                  ("Booking integration", "Connect your scheduling tool if you use one."),
                  ("Mobile-first", "Easy to read and book on any phone.")],
        faqs=[("How much does a cleaning company website cost?", "Cleaning websites start at ${STARTER}; companies covering many areas usually choose the ${GROWTH} package."),
              ("Can customers get a quote online?", "Yes. We add a short quote form, and can connect online booking if your scheduling tool supports it."),
              ("Do you build websites for commercial cleaners?", "Yes. Residential, commercial, office, carpet, window and specialist cleaning businesses."),
              ("Can you help me rank for “cleaners near me”?", "Our sites are built SEO-ready, and our Local SEO service focuses on exactly those searches.")],
    ),
    dict(
        slug="landscaping-website-design", label="Landscaping & Lawn Care", icon="leaf",
        card="Landscaping and lawn care websites with project galleries, seasonal services and estimate forms.",
        title="Landscaping & Lawn Care Website Design | Floruv",
        desc="Landscaping website design for landscapers and lawn care companies: project galleries, seasonal service pages, estimate forms and local SEO.",
        h1="Landscaping website design",
        lead="Websites for landscapers, lawn care and tree service companies, with stunning project galleries, seasonal services and easy estimate requests.",
        intro="""<h2>Let your work sell itself</h2>
<p>Landscaping is visual. Homeowners want to see what you’ve built before they invite you round for an estimate. Great <strong>landscaping website design</strong> puts your best projects front and centre and makes requesting a quote simple.</p>
<p>We build websites for landscape designers, lawn care and mowing companies, hardscaping and patio specialists, tree services, irrigation installers and snow removal businesses.</p>
<h2>Seasonal services, all year round</h2>
<p>From spring clean-ups to autumn leaf removal and winter snow clearing, we make it easy to update seasonal offers. Combined with <a href="{LOCAL_SEO}">local SEO</a>, your business shows up whenever homeowners in your area start planning.</p>""",
        features=[("Project gallery", "Large, fast-loading photos of your best work."),
                  ("Estimate request form", "Collect property size, service and photos."),
                  ("Service pages", "Design, maintenance, hardscaping, trees and more."),
                  ("Seasonal offers", "Easy-to-update promotions for every season."),
                  ("Maintenance plans", "Recurring lawn care packages explained clearly."),
                  ("Service-area pages", "Rank in each town and suburb you cover."),
                  ("Reviews", "Customer reviews and before-and-after stories."),
                  ("Mobile-first", "Looks great on phones, where most visitors browse.")],
        faqs=[("How much does a landscaping website cost?", "Landscaping websites start at ${STARTER}; companies with many services or areas usually choose the ${GROWTH} package."),
              ("Can I show before-and-after photos?", "Yes. We build a gallery designed for before-and-after project photos."),
              ("Do you build websites for lawn care companies?", "Yes. Lawn care, landscape design, hardscaping, tree services, irrigation and snow removal."),
              ("Can I update seasonal offers myself?", "Yes, or send changes to us through a care plan and we’ll update them for you.")],
    ),
    dict(
        slug="auto-repair-website-design", label="Auto Repair Shops", icon="car",
        card="Auto repair and mechanic websites with service pages, appointment requests and trust-building reviews.",
        title="Auto Repair Shop Website Design | Floruv",
        desc="Auto repair website design for mechanics, body shops and tire centers: service pages, appointment requests, reviews and local SEO that bring in cars.",
        h1="Auto repair shop website design",
        lead="Websites for mechanics, auto body shops and tire centers, with clear service pages, appointment requests and the reviews drivers look for.",
        intro="""<h2>Earn trust before the car arrives</h2>
<p>Drivers are wary of being overcharged, so they choose the shop that feels honest and professional online. Solid <strong>auto repair website design</strong> shows your certifications, warranties, real reviews and transparent services, and makes booking an appointment easy.</p>
<p>We build websites for independent mechanics, auto body and collision shops, tire and brake centers, transmission specialists and mobile mechanics.</p>
<h2>Found when the check-engine light comes on</h2>
<p>Most auto repair searches are local and urgent. We create pages for each service (brakes, oil changes, diagnostics, AC repair) and connect them to your Google Business Profile with <a href="{LOCAL_SEO}">local SEO</a>.</p>""",
        features=[("Appointment requests", "Vehicle, service and preferred time in one form."),
                  ("Service pages", "Brakes, diagnostics, oil changes, tires and more."),
                  ("Certifications", "ASE or equivalent badges and warranties shown clearly."),
                  ("Reviews", "Driver reviews placed where they help people decide."),
                  ("Hours & directions", "Opening hours, map and directions always up to date."),
                  ("Coupons", "Easy-to-update service specials and offers."),
                  ("Click-to-call", "One tap to call from any page on mobile."),
                  ("Fleet services", "A page for local business and fleet customers.")],
        faqs=[("How much does an auto repair website cost?", "Auto repair websites start at ${STARTER}; shops with many services usually choose the ${GROWTH} package."),
              ("Can customers book an appointment online?", "Yes. We add an appointment request form or link to your shop management software’s booking page."),
              ("Do you build websites for body shops?", "Yes. Mechanics, body and collision shops, tire centers and specialist repair shops."),
              ("Can I add service coupons?", "Yes. We set up a coupons section that’s easy to update.")],
    ),
    # ------------------------------------------------------------------ HEALTH & WELLNESS
    dict(
        slug="dental-website-design", label="Dentists", icon="tooth",
        card="Patient-friendly dental websites with online booking and treatment pages that rank locally.",
        title="Dental Website Design for Dentists & Practices | Floruv",
        desc="Dental website design that helps practices attract new patients: online booking, treatment pages, reviews and local SEO. Fast, modern and mobile-first.",
        h1="Dental website design",
        lead="Modern, welcoming websites for dental practices, with online booking, treatment pages and local SEO that bring in new patients.",
        intro="""<h2>A website that makes patients feel at ease</h2>
<p>Choosing a dentist is personal. Patients look for a practice that feels welcoming, explains treatments clearly and makes booking simple. Good <strong>dental website design</strong> does all three, and helps you appear when people search for a dentist nearby.</p>
<p>We design calm, modern websites for general, family and cosmetic dental practices, with clear treatment pages, team introductions and a booking path that works perfectly on a phone.</p>
<h2>Treatment pages that rank locally</h2>
<p>We create dedicated pages for your key treatments, such as implants, Invisalign, whitening and emergency dentistry, written for patients and structured for search. Combined with <a href="{LOCAL_SEO}">local SEO</a>, this helps your practice show up for the treatments that matter most to your business.</p>""",
        features=[("Online booking", "Link to your booking system or a simple appointment request form."),
                  ("Treatment pages", "Clear, reassuring pages for each service you offer."),
                  ("Meet the team", "Friendly profiles that build trust before the first visit."),
                  ("New patient info", "Insurance, payment options and what to expect."),
                  ("Reviews", "Patient reviews shown where they help people decide."),
                  ("Emergency contact", "A clear path for urgent dental care."),
                  ("Accessibility", "Readable text, good contrast and keyboard-friendly navigation."),
                  ("Local schema", "Structured data that helps Google show your practice.")],
        faqs=[("How much does a dental website cost?", "Dental websites start at ${STARTER}; the ${GROWTH} Growth package adds the full system for full treatment pages and local SEO setup."),
              ("Can you add online booking to my dental website?", "Yes. We can link to your existing practice booking software or add an appointment request form."),
              ("Do you write content for dental treatment pages?", "Yes. We help write clear, patient-friendly treatment content that you review before it goes live."),
              ("Can you redesign my existing dental website?", "Yes. Our redesign process keeps your search rankings while giving your practice a fresh, modern site.")],
    ),
    dict(
        slug="medical-clinic-website-design", label="Clinics & Chiropractors", icon="pulse",
        card="Websites for medical clinics, chiropractors and physical therapists with online booking and condition pages.",
        title="Medical Clinic & Chiropractor Website Design | Floruv",
        desc="Website design for medical clinics, chiropractors, physical therapists and med spas: online booking, treatment pages, patient info and local SEO.",
        h1="Medical clinic & chiropractor website design",
        lead="Websites for private clinics, chiropractors, physical therapists and med spas, with online booking, treatment pages and clear patient information.",
        intro="""<h2>Clear, calm and easy to book</h2>
<p>Patients researching care want reassurance: who will treat them, what to expect, and how quickly they can be seen. Thoughtful <strong>medical clinic website design</strong> answers those questions in plain language and makes booking the obvious next step.</p>
<p>We build websites for chiropractors, physical therapists and physiotherapists, private GP and family clinics, med spas, optometrists and other independent practices.</p>
<h2>Condition and treatment pages that rank</h2>
<p>Patients often search by symptom (“back pain treatment near me”) rather than by clinic name. We create pages for the conditions you treat and the services you offer, then support them with <a href="{LOCAL_SEO}">local SEO</a>. Medical content is always reviewed and approved by your team.</p>""",
        features=[("Online booking", "Connect your practice software or add a request form."),
                  ("Treatment pages", "Plain-language pages for every service you offer."),
                  ("Condition pages", "Content that matches how patients actually search."),
                  ("Practitioner profiles", "Qualifications and a friendly introduction."),
                  ("New patient info", "Insurance, pricing, forms and what to expect."),
                  ("Reviews", "Patient testimonials shown where they help."),
                  ("Accessibility", "High contrast, readable fonts and keyboard-friendly pages."),
                  ("Privacy-first forms", "Enquiry forms that ask only what’s needed.")],
        faqs=[("How much does a clinic website cost?", "Clinic websites start at ${STARTER}; the ${GROWTH} Growth package adds the full system for full treatment and condition pages."),
              ("Do you build websites for chiropractors?", "Yes. Chiropractors, physical therapists, private clinics, med spas and other independent practices."),
              ("Can patients book online?", "Yes. We connect your existing booking software or add an appointment request form."),
              ("Who writes the medical content?", "We help draft clear, patient-friendly copy. Your clinical team reviews and approves everything before it goes live.")],
    ),
    dict(
        slug="salon-spa-website-design", label="Salons, Barbers & Spas", icon="scissors",
        card="Stylish salon, barber and spa websites with online booking, price lists and Instagram-worthy galleries.",
        title="Salon, Barber & Spa Website Design | Floruv",
        desc="Salon and spa website design for hair salons, barbershops, nail studios and day spas: online booking, price lists, galleries and local SEO.",
        h1="Salon & spa website design",
        lead="Stylish websites for hair salons, barbershops, nail and beauty studios and day spas, with online booking, clear price lists and beautiful galleries.",
        intro="""<h2>Look as good online as your work does</h2>
<p>Beauty is a visual business, and clients judge your style before they ever sit in the chair. Polished <strong>salon website design</strong> showcases your work, shows prices clearly and lets clients book in a couple of taps, day or night.</p>
<p>We build websites for hair salons, barbershops, nail studios, lash and brow bars, beauty salons, massage therapists and day spas.</p>
<h2>Booked out, even while you sleep</h2>
<p>We connect the booking platform you already use, display your services and prices clearly, and feature your team’s portfolios. With <a href="{LOCAL_SEO}">local SEO</a>, you’ll show up when people search for a salon or spa nearby.</p>""",
        features=[("Online booking", "Connect your existing booking app in one click."),
                  ("Price list", "Clear services and prices, easy to update."),
                  ("Gallery", "Fast-loading portfolio of your best work."),
                  ("Team profiles", "Stylists and therapists with their specialities."),
                  ("Gift cards & offers", "Promote vouchers, packages and seasonal deals."),
                  ("Instagram feel", "A modern look that matches your social media."),
                  ("Reviews", "Client reviews that build confidence to book."),
                  ("Hours & location", "Opening hours, map and parking info.")],
        faqs=[("How much does a salon website cost?", "Salon and spa websites start at ${STARTER}; multi-location or larger spas usually choose the ${GROWTH} package."),
              ("Can you connect my booking app?", "Yes. We link or embed the booking platform you already use so clients can book directly."),
              ("Do you build websites for barbershops?", "Yes. Barbershops, hair salons, nail studios, lash bars, massage therapists and day spas."),
              ("Can I update prices and photos myself?", "Yes, or send changes to us through a care plan and we’ll update them.")],
    ),
    # ------------------------------------------------------------------ OTHER LOCAL
    dict(
        slug="restaurant-website-design", label="Restaurants & Cafés", icon="utensils",
        card="Restaurant websites with menus, online ordering links and reservations that work on phones.",
        title="Restaurant Website Design | Menus & Bookings | Floruv",
        desc="Restaurant website design with mobile-friendly menus, reservations and online ordering links. Fast, beautiful sites that help diners find and choose you.",
        h1="Restaurant website design",
        lead="Beautiful, fast restaurant websites with mobile menus, reservations and ordering links, built to turn hungry searchers into guests.",
        intro="""<h2>Make diners hungry before they arrive</h2>
<p>Most people check a restaurant’s website on their phone minutes before deciding where to eat. They want the menu, opening hours, location and a way to book or order, fast. A great <strong>restaurant website design</strong> puts all of that one tap away.</p>
<p>We build fast, mobile-friendly restaurant and café websites with easy-to-update menus, reservation and ordering links, and photography that does your food justice.</p>
<h2>Found on Google and Maps</h2>
<p>With correct opening hours, menu schema and a well-managed Google Business Profile, your restaurant appears for “near me” searches and on Google Maps. Our <a href="{LOCAL_SEO}">local SEO service</a> keeps your listing accurate and your reviews growing.</p>""",
        features=[("Mobile menu", "A real, searchable menu, not a slow PDF."),
                  ("Reservations", "Connect your booking platform or a simple request form."),
                  ("Online ordering", "Links to your ordering or delivery partners."),
                  ("Hours & location", "Opening hours, map and directions always up to date."),
                  ("Photo gallery", "Fast-loading images of your food and space."),
                  ("Events & offers", "Easy updates for specials, events and seasonal menus."),
                  ("Menu schema", "Structured data that helps search engines read your menu."),
                  ("Care plan edits", "Send us menu or price changes and we’ll update them.")],
        faqs=[("How much does a restaurant website cost?", "Restaurant websites start at ${STARTER}. Sites with multiple menus, locations or event pages usually fit the ${GROWTH} package."),
              ("Can I update my menu myself?", "Yes. We can set up simple menu editing, or update it for you through a care plan."),
              ("Can you connect online ordering and reservations?", "Yes. We link to the reservation and ordering platforms you already use."),
              ("Do you build websites for cafés and bars too?", "Yes. Cafés, bakeries, bars, food trucks and other hospitality businesses.")],
    ),
    dict(
        slug="real-estate-website-design", label="Real Estate Agents", icon="key",
        card="Real estate websites for agents and small brokerages with listings, area guides and valuation forms.",
        title="Real Estate Website Design for Agents | Floruv",
        desc="Real estate website design for agents and small brokerages: listings links, neighbourhood guides, home valuation forms and local SEO that win clients.",
        h1="Real estate website design",
        lead="Websites for real estate agents, teams and small brokerages, with listings, neighbourhood guides and home valuation forms that capture leads.",
        intro="""<h2>Your personal brand, not a portal’s</h2>
<p>Buyers and sellers research agents online before they pick up the phone. A professional <strong>real estate website design</strong> builds your personal brand, shows your local expertise and captures leads you own, instead of paying for them on portals.</p>
<p>We build websites for independent agents, real estate teams, small brokerages and property managers.</p>
<h2>Local expertise that ranks</h2>
<p>Neighbourhood and area guides are some of the best content an agent can publish. We create guide pages for the areas you sell in, add a home valuation request form for sellers, and support it all with <a href="{LOCAL_SEO}">local SEO</a>.</p>""",
        features=[("Home valuation form", "Capture seller leads with a “what’s my home worth?” form."),
                  ("Listings", "Link or embed your listings feed where available."),
                  ("Area guides", "Neighbourhood pages that show your local expertise."),
                  ("Agent profile", "Your story, results and credentials up front."),
                  ("Buyer & seller pages", "Clear guides to working with you."),
                  ("Testimonials", "Client stories that build trust."),
                  ("Lead capture", "Contact forms on every page, delivered to your inbox."),
                  ("Fast & mobile", "Quick pages for buyers browsing on the go.")],
        faqs=[("How much does a real estate website cost?", "Real estate websites start at ${STARTER}; agents who want area guides and more pages usually choose the ${GROWTH} package."),
              ("Can you show my property listings?", "Yes. We link to or embed your listings where your MLS or brokerage allows it."),
              ("Do you build websites for property managers?", "Yes. Agents, teams, small brokerages and property management companies."),
              ("Will I own my leads?", "Yes. Every enquiry from your website goes straight to your inbox.")],
    ),
    dict(
        slug="law-firm-website-design", label="Law Firms", icon="scale",
        card="Professional law firm websites that build trust and turn visitors into consultations.",
        title="Law Firm Website Design for Small Firms | Floruv",
        desc="Law firm website design for solo attorneys and small firms: professional, trustworthy sites with practice area pages and local SEO that bring in consultations.",
        h1="Law firm website design",
        lead="Professional websites for solo attorneys and small law firms, built to earn trust and turn visitors into consultations.",
        intro="""<h2>Build trust before the first consultation</h2>
<p>People looking for a lawyer are often stressed and comparing several firms. They decide based on credibility, clarity and how easy it is to get in touch. Professional <strong>law firm website design</strong> answers their questions and makes booking a consultation simple.</p>
<p>We design clean, authoritative websites for solo attorneys and small firms, with clear practice area pages, attorney profiles and consultation forms that respect your clients’ privacy.</p>
<h2>Practice area pages that rank</h2>
<p>Each practice area, such as family law, personal injury or immigration, gets its own page, written in plain language and structured for local search. With <a href="{LOCAL_SEO}">local SEO</a>, your firm can appear when people search for help in your city. We’ve also built a full recruiting platform for the legal sector. See <a href="{WORK}">our work</a>.</p>""",
        features=[("Practice area pages", "Clear explanations of each area you handle."),
                  ("Attorney profiles", "Credentials, experience and a human introduction."),
                  ("Consultation forms", "Simple, secure enquiry forms with clear expectations."),
                  ("Trust signals", "Bar memberships, results disclaimers and reviews."),
                  ("Plain-language FAQs", "Answers to common questions in each practice area."),
                  ("Accessibility", "Readable, keyboard-friendly pages for every visitor."),
                  ("Fast & secure", "HTTPS, quick load times and regular updates."),
                  ("Local SEO", "Optimised for “lawyer + city” searches.")],
        faqs=[("How much does a law firm website cost?", "Law firm websites start at ${STARTER}; the ${GROWTH} Growth package adds the full system for full practice area pages and local SEO setup."),
              ("Do you build websites for solo attorneys?", "Yes. We work with solo practitioners and small firms in the US and UK."),
              ("Can you write practice area content?", "We can help draft clear, plain-language content for your review. You approve everything, and legal accuracy stays with your firm."),
              ("Will my website include a consultation form?", "Yes. Every law firm site includes a consultation request form delivered to your inbox.")],
    ),
]


# ---------------------------------------------------------------------------
# Extra depth for each industry page (v3, competitor research, Dec 2026).
#   asks      : what customers check before they call (answer these on the page)
#   pages     : the pages a site in this industry should have
#   mistakes  : common website mistakes we fix (title, why it hurts)
#   searches  : example searches real customers type
#   faqs      : extra FAQs appended to the base FAQs
# ---------------------------------------------------------------------------
INDUSTRY_EXTRA = {
    "contractor-website-design": dict(
        asks=["Do they do my kind of project, and have they done it before?", "Are they licensed and insured where I live?", "Roughly what will it cost, and do they offer financing?", "How fast can they start?"],
        pages=["Home with click-to-call and quote form", "One page per service (kitchens, bathrooms, additions…)", "Project gallery with before-and-after photos", "Service-area pages for your main towns", "About page with licences, insurance and team", "Reviews page", "Financing page", "Contact / request a quote"],
        mistakes=[("One “Services” page for everything", "Google can’t rank a single page for kitchens, decks and roofing at once. Each service needs its own page."), ("Stock photos instead of real jobs", "Homeowners can spot stock images instantly. Real before-and-after photos are the strongest trust signal you have."), ("Quote form buried on the contact page", "If the form isn’t on every service page, mobile visitors give up and call the next contractor.")],
        searches=["kitchen remodeler near me", "bathroom remodel your city", "licensed electrician your city", "deck builder near me", "handyman services your city"],
        faqs=[("Do I need a separate page for each service?", "Yes. Each service page can rank for its own searches, like “bathroom remodel in your city” and “kitchen remodel in your city” are different searches with different buyers."), ("Should I show prices on my contractor website?", "Starting prices or typical ranges help qualify leads and reduce tyre-kickers. We help you decide what to show based on how you quote."), ("Can you add a financing page?", "Yes. If you offer financing through a partner, we add a clear page and link it from every service page."), ("What if I don’t have good project photos?", "Start with your best phone photos. Real beats stock. We optimise them for speed and give you a simple checklist for shooting future jobs.")],
    ),
    "roofing-website-design": dict(
        asks=["Can they inspect my roof soon, ideally free?", "Do they handle storm damage and insurance claims?", "Which shingle or metal brands are they certified for?", "What warranty do I get on labour and materials?"],
        pages=["Home with inspection booking above the fold", "Roof repair", "Roof replacement", "Storm & hail damage / insurance claims", "Gutters, siding and other services", "Commercial roofing (if offered)", "Service-area pages", "Gallery, warranties & certifications"],
        mistakes=[("No storm-damage page", "Storm searches spike overnight. Without a dedicated page you miss the most urgent, highest-value leads."), ("Certifications hidden in the footer", "Manufacturer certifications and warranties are a deciding factor on a big purchase, so they belong near the top."), ("Slow image-heavy pages", "Big uncompressed roof photos make pages crawl on mobile; we compress and lazy-load every image.")],
        searches=["roof repair near me", "roof replacement cost your city", "hail damage roof inspection", "roofing company your city", "emergency roof leak repair"],
        faqs=[("Should I have separate pages for repair and replacement?", "Yes. People searching for a quick leak fix and people planning a full replacement use different words and need different information."), ("Can you add a roof replacement cost estimator?", "Yes. We can build a simple estimator that gives a rough range and captures the lead for your exact quote."), ("Do you build websites for commercial roofers?", "Yes. Commercial roofing sites need project case studies, capability statements and a different quote flow. We build for both."), ("How do service-area pages work for roofers?", "Each page targets one town with genuinely local content (local projects, reviews and weather issues) rather than copy-pasted text.")],
    ),
    "hvac-website-design": dict(
        asks=["Can someone come today, and is there a 24/7 number?", "Do they service my area?", "What will the call-out cost?", "Are they licensed, insured and well reviewed?"],
        pages=["Home with 24/7 call button and service area", "Emergency AC repair / emergency heating", "One page per service (AC repair, AC install, furnace repair, heat pumps, ductless…)", "Maintenance plan page", "Service-area pages", "Seasonal tune-up offers", "Reviews", "Book service / contact"],
        mistakes=[("Phone number not clickable", "On a phone, an unclickable number costs you the call. Every number should be a one-tap call button."), ("No emergency page", "“Emergency AC repair near me” is one of the most valuable searches in the trade and deserves its own page."), ("Maintenance plans not explained", "Recurring plans are steady revenue, but most sites mention them in one line. A dedicated page sells them.")],
        searches=["AC repair near me", "emergency HVAC repair your city", "furnace installation cost", "HVAC company your city", "heat pump repair your city"],
        faqs=[("Should HVAC and plumbing be on one website?", "If you offer both under one brand, one website with clearly separated service sections usually works best, as it builds authority under one brand."), ("Can you show seasonal tune-up offers?", "Yes. We set up an offers section you can update for summer AC tune-ups, winter furnace checks and more."), ("Can the site connect to my field-service software?", "If your software offers online booking or a web form, we can link or embed it so requests land straight in your system."), ("How do I rank in more than one town?", "Service-area pages with real local details, plus a well-managed Google Business Profile, are the core of ranking across a service area.")],
    ),
    "plumbing-website-design": dict(
        asks=["Can someone come today, and is there a 24/7 number?", "What will the call-out cost?", "Do they service my area?", "Are they licensed, insured and well reviewed?"],
        pages=["Home with 24/7 call button and service area", "Emergency plumbing", "One page per service (drains, water heaters, leak repair, repiping…)", "Maintenance plan page", "Service-area pages", "Coupons & seasonal offers", "Reviews", "Book service / contact"],
        mistakes=[("Phone number not clickable", "On a phone, an unclickable number costs you the call. Every number should be a one-tap call button."), ("No emergency page", "“Emergency plumber near me” is one of the most valuable searches in the trade and deserves its own page."), ("Maintenance plans not explained", "Recurring plans are steady revenue, but most sites mention them in one line. A dedicated page sells them.")],
        searches=["emergency plumber near me", "water heater repair your city", "plumber your city", "blocked drain your city", "leak detection your city"],
        faqs=[("Should plumbing and HVAC be on one website?", "If you offer both under one brand, one website with clearly separated service sections usually works best, as it builds authority under one brand."), ("Can you show seasonal coupons?", "Yes. We set up a coupons section you can update for summer AC tune-ups, winter furnace checks and more."), ("Can the site connect to my field-service software?", "If your software offers online booking or a web form, we can link or embed it so requests land straight in your system."), ("How do I rank in more than one town?", "Service-area pages with real local details, plus a well-managed Google Business Profile, are the core of ranking across a service area.")],
    ),
    "cleaning-company-website-design": dict(
        asks=["How much will it cost for my home or office?", "Are the cleaners vetted and insured?", "Can I book regular weekly or fortnightly cleans?", "What exactly is included in a deep clean?"],
        pages=["Home with instant quote form", "Regular / recurring cleaning", "Deep cleaning", "Move-in / move-out cleaning", "Office & commercial cleaning", "What’s included checklists", "Service-area pages", "Reviews & trust (insurance, vetting, guarantee)"],
        mistakes=[("No pricing guidance at all", "Cleaning customers want a ballpark fast. Even “from” prices or a quick quote form stops them bouncing."), ("Vague service descriptions", "Checklists of what each clean includes answer the #1 question and cut back-and-forth."), ("Nothing about trust", "People are letting you into their home. Insurance, vetting and guarantees need to be obvious.")],
        searches=["house cleaning near me", "deep cleaning service your city", "move out cleaning cost", "office cleaning company your city", "maid service near me"],
        faqs=[("Should I show cleaning prices online?", "Starting prices or an instant quote form usually increase enquiries. We help you choose a format that fits how you price."), ("Can customers book recurring cleans online?", "Yes. Through your scheduling tool or a request form that captures frequency, home size and preferred days."), ("Do I need separate pages for residential and commercial?", "Yes. Homeowners and office managers search differently and care about different things."), ("Can you add a ‘what’s included’ checklist?", "Yes. Clear checklists for each type of clean are one of the most useful sections on a cleaning website.")],
    ),
    "landscaping-website-design": dict(
        asks=["What does their finished work actually look like?", "Do they do design, maintenance or both?", "Do they cover my area, and when can they start?", "Roughly what does a project or monthly plan cost?"],
        pages=["Home with portfolio highlights and estimate form", "Landscape design & installation", "Lawn care & maintenance plans", "Hardscaping (patios, walls, paths)", "Tree, irrigation or snow services", "Project gallery", "Service-area pages", "Seasonal offers"],
        mistakes=[("Tiny gallery images", "Landscaping sells visually. Large, fast-loading project photos do more selling than any paragraph."), ("Design and maintenance mixed together", "Design clients and weekly mowing clients are different buyers. They need different pages and calls to action."), ("Out-of-date seasonal content", "A spring offer still showing in winter makes the business look inactive.")],
        searches=["landscaper near me", "lawn care service your city", "patio installation cost", "landscape design your city", "snow removal service near me"],
        faqs=[("How should I show my projects?", "As a gallery grouped by project type, with before-and-after pairs and a short note on what was done."), ("Can I sell maintenance plans on the website?", "Yes. A plans page with clear tiers and a sign-up form turns one-off visitors into recurring clients."), ("Should I target homeowners and commercial properties?", "If you serve both, give each its own page. The decision-makers and priorities are very different."), ("Can the site handle seasonal services?", "Yes. We set up seasonal sections you can switch on and off as the year changes.")],
    ),
    "auto-repair-website-design": dict(
        asks=["Can they fix my car today or this week?", "Will they be honest about the price?", "Do they work on my make and model?", "What warranty do they give on repairs?"],
        pages=["Home with appointment request and click-to-call", "One page per service (brakes, diagnostics, oil change, AC, transmission…)", "Makes & models serviced", "Warranty & certifications", "Coupons and specials", "Fleet services", "Reviews", "Hours, directions & parking"],
        mistakes=[("Only a phone number and hours", "A business-card website can’t answer price, warranty or make questions, so drivers call a shop that does."), ("No pages per service", "“Brake repair your city” and “check engine light diagnostic” need their own pages to rank."), ("Hiding the warranty", "Drivers worry about being overcharged. A clear warranty and honest pricing language build trust fast.")],
        searches=["auto repair near me", "brake repair your city", "check engine light diagnostic", "mechanic open saturday near me", "car AC repair cost"],
        faqs=[("Should I list the car makes I work on?", "Yes. A makes-and-models section reassures drivers and helps you rank for searches like “BMW repair your city”."), ("Can I show prices for common services?", "Showing starting prices for oil changes, brakes or diagnostics builds trust. We help you decide what to publish."), ("Can customers drop off a request after hours?", "Yes. An appointment request form works 24/7 and lands in your inbox for the morning."), ("Do you build sites for body shops and tyre centres?", "Yes. Mechanics, collision shops, tyre and brake centres, and mobile mechanics.")],
    ),
    "dental-website-design": dict(
        asks=["Do they take my insurance, and what if I don’t have any?", "Can I book an appointment online?", "Who is the dentist, and will they be gentle?", "Do they offer the treatment I need (implants, Invisalign, emergency)?"],
        pages=["Home with booking button and insurance info", "New patients page", "One page per key treatment", "Emergency dentistry", "Meet the team", "Insurance & payment plans", "Reviews", "Contact, hours & parking"],
        mistakes=[("Insurance information missing", "It’s one of the first questions patients have. Make it easy to find."), ("All treatments on one page", "Implants, Invisalign and whitening each have their own searches and their own patients."), ("No real photos of the practice", "Real photos of your team and rooms calm nervous patients far better than stock smiles.")],
        searches=["dentist near me accepting new patients", "emergency dentist your city", "dental implants cost your city", "Invisalign dentist near me", "family dentist your city"],
        faqs=[("What pages does a dental website need?", "At minimum: home, new patients, a page per key treatment, emergency dentistry, team, insurance and payment, reviews and contact."), ("Is a dental website HIPAA-compliant?", "Marketing pages don’t hold patient health data. Forms that collect health details should go through a HIPAA-compliant tool. We connect one or keep forms to basic contact details."), ("Can you show insurance and payment plans?", "Yes. A clear insurance and payment page answers the question patients most often call about."), ("Should I add before-and-after photos?", "For cosmetic treatments, yes, with patient consent. They are some of the most persuasive content on a dental site.")],
    ),
    "medical-clinic-website-design": dict(
        asks=["Can they treat my specific problem?", "Do they accept my insurance, or what does it cost?", "How soon can I be seen?", "Where are they, and is there parking?"],
        pages=["Home with booking and conditions treated", "One page per condition (back pain, sciatica, sports injuries…)", "One page per treatment or service", "New patient information & forms", "Practitioner profiles", "Insurance & pricing", "Reviews", "Contact, hours & directions"],
        mistakes=[("Writing for doctors, not patients", "Patients search by symptom in plain words. Pages full of clinical terms miss those searches."), ("No condition pages", "Condition pages are how clinics show up for “sciatica treatment near me” and similar searches."), ("Health details collected in a basic form", "Collecting medical information through an ordinary form creates privacy risk. Use the right tool.")],
        searches=["chiropractor near me", "back pain treatment your city", "physical therapy near me", "sports injury clinic your city", "med spa near me"],
        faqs=[("Do clinic websites need condition pages?", "Yes. Many patients search by symptom rather than treatment name, and condition pages are how you reach them."), ("Can patients book online?", "Yes. We connect your practice booking software or add a simple appointment request form."), ("What about patient privacy?", "We keep marketing forms to basic contact details and connect a HIPAA-compliant tool for anything clinical."), ("Do you build websites for med spas?", "Yes. Med spas, chiropractors, physical therapists, optometrists and independent clinics.")],
    ),
    "salon-spa-website-design": dict(
        asks=["What does their work look like?", "How much does it cost?", "Can I book right now, online?", "Which stylist or therapist is right for me?"],
        pages=["Home with ‘Book now’ in the header", "Services & price list", "Gallery / portfolio", "Team profiles", "Gift cards & packages", "New client information", "Reviews", "Location, hours & parking"],
        mistakes=[("Booking hidden behind a contact form", "Clients expect to book instantly. A form that needs a reply loses bookings to salons with a ‘Book now’ button."), ("Price list as a PDF", "PDFs are slow on phones and invisible to Google. A real price list page works better for both."), ("Instagram only, no website", "Instagram is great for inspiration, but a website ranks on Google, shows prices and takes bookings 24/7.")],
        searches=["hair salon near me", "balayage your city", "barber near me open now", "nail salon your city", "day spa near me"],
        faqs=[("Which booking systems can you connect?", "We link or embed the booking platform you already use so clients can book directly from your website."), ("Should I show prices on my salon website?", "Yes, even “from” prices. Clients want to know before they book, and it reduces awkward conversations."), ("Can my Instagram show on the website?", "We can feature your latest work, but we keep the site fast, because your website should load quickly even on mobile data."), ("Can you sell gift cards online?", "Yes, through your booking platform or a simple gift card page.")],
    ),
    "restaurant-website-design": dict(
        asks=["What’s on the menu, and roughly how much?", "Are they open now?", "Can I book a table or order online?", "Is there parking, and do they cater for dietary needs?"],
        pages=["Home with menu, hours and ‘Book a table’", "Menu (real text, not a PDF)", "Reservations", "Order online / delivery links", "Private events & catering", "Gallery", "About / story", "Location, hours & contact"],
        mistakes=[("PDF-only menus", "PDF menus load slowly on phones, can’t be read by search engines and are hard for screen readers."), ("Out-of-date opening hours", "Wrong hours on your site or Google profile cost covers and reviews."), ("Ordering links hard to find", "If ordering takes more than one tap from the home page, hungry customers go elsewhere.")],
        searches=["restaurants near me", "best pizza your city", "brunch near me", "restaurant private dining your city", "takeaway open now"],
        faqs=[("Why shouldn’t my menu be a PDF?", "PDFs are slow on phones, hard to read and invisible to search engines. A real menu page is faster and can rank for dish searches."), ("Can you add allergy and dietary information?", "Yes. We mark vegetarian, vegan, gluten-free and allergen information clearly on the menu."), ("Do you build pages for private events and catering?", "Yes. Events and catering pages often bring in the highest-value enquiries."), ("Can the site show different menus by time of day?", "Yes. Lunch, dinner, brunch and seasonal menus can each have their own section.")],
    ),
    "real-estate-website-design": dict(
        asks=["Does this agent know my neighbourhood?", "What have they sold recently?", "What’s my home worth?", "Can I search listings easily?"],
        pages=["Home with search and valuation CTA", "Listings / property search", "Home valuation (seller leads)", "Neighbourhood & area guides", "Buyers guide", "Sellers guide", "About / track record", "Testimonials & contact"],
        mistakes=[("Relying only on a brokerage profile", "Brokerage and portal pages build their brand, not yours, and you don’t own the leads."), ("No area guides", "Area guides show local expertise and rank for “living in your neighbourhood” searches."), ("No reason for sellers to call", "Without a valuation form, most seller leads go to agents who offer one.")],
        searches=["real estate agent your city", "homes for sale in your neighbourhood", "what is my home worth your city", "best realtor near me", "property management company your city"],
        faqs=[("Will I own the leads from my website?", "Yes. Every enquiry goes straight to your inbox or CRM, not to a portal."), ("Can you add a home valuation form?", "Yes. A “what’s my home worth?” form is one of the best ways to capture seller leads."), ("Can my listings show on my website?", "We link to or embed your listings where your MLS or brokerage allows."), ("Do area guides really help?", "Yes. They show local knowledge and rank for neighbourhood searches that buyers and sellers make.")],
    ),
    "law-firm-website-design": dict(
        asks=["Do they handle my type of case?", "How much will it cost, and is the first consultation free?", "Who will actually work on my case?", "How quickly will they get back to me?"],
        pages=["Home with consultation CTA", "One page per practice area", "Attorney profiles", "Results / case types (with disclaimers)", "Fees & free consultation info", "Plain-language FAQs", "Reviews", "Contact & office locations"],
        mistakes=[("Legal jargon everywhere", "People search in plain words. Pages written for other lawyers miss the clients you want."), ("One page for all practice areas", "Family law, personal injury and immigration clients search differently and need separate pages."), ("No clear next step", "A stressed visitor needs to know exactly how to book a consultation and what happens next.")],
        searches=["family lawyer near me", "personal injury attorney your city", "immigration lawyer free consultation", "estate planning lawyer your city", "solicitor near me"],
        faqs=[("What pages does a small law firm website need?", "Home, a page per practice area, attorney profiles, fees and consultation info, FAQs, reviews and contact."), ("Can I publish case results?", "Where your bar rules allow, yes, with the required disclaimers. We follow your guidance on what can be published."), ("Do you write in plain language?", "Yes. We help draft clear, plain-English content that you review and approve before launch."), ("Do you build websites for UK solicitors?", "Yes. We work with small firms and solo practitioners in both the US and UK.")],
    ),
}
