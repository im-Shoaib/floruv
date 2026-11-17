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
        lead="Websites for remodelers, electricians, painters, handymen and general contractors — built to win local searches and bring in quote requests.",
        intro="""<h2>Websites that book more jobs</h2>
<p>Homeowners usually search on their phone, compare two or three contractors, and call the one that looks the most trustworthy. A strong <strong>contractor website design</strong> makes that decision easy: a clear phone button, proof of quality work, and service pages for exactly what they need.</p>
<p>We build websites for general contractors, remodelers, kitchen and bath specialists, electricians, painters, handymen and flooring companies. Roofers and plumbers have their own pages: see <a href="{IND:roofing-website-design}">roofing website design</a> and <a href="{IND:plumber-hvac-website-design}">plumber &amp; HVAC website design</a>.</p>
<h2>Built to rank for “service + city” searches</h2>
<p>Each core service gets its own page — for example kitchen remodeling, bathroom remodeling and home additions — plus pages for the towns you serve. Combined with <a href="{LOCAL_SEO}">local SEO</a> and a well-managed Google Business Profile, this is how contractors climb the map results.</p>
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
        lead="Websites for roofing companies that turn storm-season searches into inspection bookings — with service pages, project galleries and local SEO.",
        intro="""<h2>Win the homeowner’s trust in seconds</h2>
<p>A new roof is one of the biggest purchases a homeowner makes, so they look hard for proof before they call. Good <strong>roofing website design</strong> shows that proof quickly: real projects, warranties, manufacturer certifications, reviews and a simple way to book a free inspection.</p>
<p>We build roofing websites with dedicated pages for roof repair, roof replacement, storm and hail damage, gutters, siding and commercial roofing — each written to rank in the towns you serve.</p>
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
        faqs=[("How much does a roofing website cost?", "Roofing websites start at ${STARTER}; most roofers choose the ${GROWTH} package for service-area and storm-damage pages."),
              ("Can you add an inspection booking form?", "Yes. Every roofing site includes a free inspection request form delivered straight to your inbox."),
              ("Will my roofing website rank in my city?", "We structure every page for “roofing + city” searches. For stronger map rankings we recommend adding our Local SEO service."),
              ("Can I show manufacturer certifications?", "Yes. We display certifications, warranties and licences where they build the most trust.")],
    ),
    dict(
        slug="plumber-hvac-website-design", label="Plumbers & HVAC", icon="wrench",
        card="Plumbing and HVAC websites built for emergency calls, service bookings and maintenance plans.",
        title="Plumber & HVAC Website Design | Floruv",
        desc="Plumber and HVAC website design built for emergency calls and service bookings: click-to-call, service pages, maintenance plans and local SEO.",
        h1="Plumber & HVAC website design",
        lead="Websites for plumbers, heating and air conditioning companies — built for emergency calls, online bookings and recurring maintenance plans.",
        intro="""<h2>Built for the 2 a.m. emergency call</h2>
<p>When a pipe bursts or the AC dies in a heatwave, customers don’t browse — they call the first company that looks reliable. Effective <strong>plumber and HVAC website design</strong> puts your number, service area and availability in front of them instantly.</p>
<p>We build websites for plumbers, drain specialists, water heater installers and heating, ventilation and air conditioning companies, with clear pages for every service from leak repair to furnace installation.</p>
<h2>Turn one-off jobs into maintenance plans</h2>
<p>Recurring maintenance agreements are where HVAC and plumbing businesses grow. We give them their own page with clear benefits and an easy sign-up form. Add <a href="{LOCAL_SEO}">local SEO</a> to win more “near me” searches.</p>""",
        features=[("24/7 call button", "Sticky click-to-call for emergency jobs on mobile."),
                  ("Online booking", "Let customers request a service slot in a few taps."),
                  ("Service pages", "Leak repair, drains, water heaters, AC, furnaces and more."),
                  ("Maintenance plans", "A dedicated page that sells recurring service agreements."),
                  ("Service-area pages", "Rank across every city and suburb you cover."),
                  ("Coupons & offers", "Seasonal tune-up deals that are easy to update."),
                  ("Reviews & licences", "Trust signals customers check before calling."),
                  ("Fast mobile speed", "Quick pages for customers searching in a hurry.")],
        faqs=[("How much does a plumbing or HVAC website cost?", "Websites start at ${STARTER}; most plumbing and HVAC companies choose the ${GROWTH} package for full service and area pages."),
              ("Can customers book a service online?", "Yes. We add a booking request form or connect your field-service software if it offers online booking."),
              ("Do you build websites for HVAC-only companies?", "Yes — heating and cooling companies, plumbers, or businesses that offer both."),
              ("Can you promote my maintenance plans?", "Yes. We create a dedicated page for maintenance agreements with a simple sign-up form.")],
    ),
    dict(
        slug="cleaning-company-website-design", label="Cleaning Services", icon="sparkle",
        card="Cleaning company websites with instant quote forms, service pages and recurring booking options.",
        title="Cleaning Company Website Design | Floruv",
        desc="Cleaning company website design for residential, commercial and move-out cleaners: quote forms, recurring bookings, service pages and local SEO.",
        h1="Cleaning company website design",
        lead="Websites for residential, commercial and specialist cleaning companies — with quick quote forms, recurring bookings and pages that rank locally.",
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
              ("Do you build websites for commercial cleaners?", "Yes — residential, commercial, office, carpet, window and specialist cleaning businesses."),
              ("Can you help me rank for “cleaners near me”?", "Our sites are built SEO-ready, and our Local SEO service focuses on exactly those searches.")],
    ),
    dict(
        slug="landscaping-website-design", label="Landscaping & Lawn Care", icon="leaf",
        card="Landscaping and lawn care websites with project galleries, seasonal services and estimate forms.",
        title="Landscaping & Lawn Care Website Design | Floruv",
        desc="Landscaping website design for landscapers and lawn care companies: project galleries, seasonal service pages, estimate forms and local SEO.",
        h1="Landscaping website design",
        lead="Websites for landscapers, lawn care and tree service companies — with stunning project galleries, seasonal services and easy estimate requests.",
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
              ("Do you build websites for lawn care companies?", "Yes — lawn care, landscape design, hardscaping, tree services, irrigation and snow removal."),
              ("Can I update seasonal offers myself?", "Yes, or send changes to us through a care plan and we’ll update them for you.")],
    ),
    dict(
        slug="auto-repair-website-design", label="Auto Repair Shops", icon="car",
        card="Auto repair and mechanic websites with service pages, appointment requests and trust-building reviews.",
        title="Auto Repair Shop Website Design | Floruv",
        desc="Auto repair website design for mechanics, body shops and tire centers: service pages, appointment requests, reviews and local SEO that bring in cars.",
        h1="Auto repair shop website design",
        lead="Websites for mechanics, auto body shops and tire centers — with clear service pages, appointment requests and the reviews drivers look for.",
        intro="""<h2>Earn trust before the car arrives</h2>
<p>Drivers are wary of being overcharged, so they choose the shop that feels honest and professional online. Solid <strong>auto repair website design</strong> shows your certifications, warranties, real reviews and transparent services — and makes booking an appointment easy.</p>
<p>We build websites for independent mechanics, auto body and collision shops, tire and brake centers, transmission specialists and mobile mechanics.</p>
<h2>Found when the check-engine light comes on</h2>
<p>Most auto repair searches are local and urgent. We create pages for each service — brakes, oil changes, diagnostics, AC repair — and connect them to your Google Business Profile with <a href="{LOCAL_SEO}">local SEO</a>.</p>""",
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
              ("Do you build websites for body shops?", "Yes — mechanics, body and collision shops, tire centers and specialist repair shops."),
              ("Can I add service coupons?", "Yes. We set up a coupons section that’s easy to update.")],
    ),
    # ------------------------------------------------------------------ HEALTH & WELLNESS
    dict(
        slug="dental-website-design", label="Dentists", icon="tooth",
        card="Patient-friendly dental websites with online booking and treatment pages that rank locally.",
        title="Dental Website Design for Dentists & Practices | Floruv",
        desc="Dental website design that helps practices attract new patients: online booking, treatment pages, reviews and local SEO. Fast, modern and mobile-first.",
        h1="Dental website design",
        lead="Modern, welcoming websites for dental practices — with online booking, treatment pages and local SEO that bring in new patients.",
        intro="""<h2>A website that makes patients feel at ease</h2>
<p>Choosing a dentist is personal. Patients look for a practice that feels welcoming, explains treatments clearly and makes booking simple. Good <strong>dental website design</strong> does all three — and helps you appear when people search for a dentist nearby.</p>
<p>We design calm, modern websites for general, family and cosmetic dental practices, with clear treatment pages, team introductions and a booking path that works perfectly on a phone.</p>
<h2>Treatment pages that rank locally</h2>
<p>We create dedicated pages for your key treatments — such as implants, Invisalign, whitening and emergency dentistry — written for patients and structured for search. Combined with <a href="{LOCAL_SEO}">local SEO</a>, this helps your practice show up for the treatments that matter most to your business.</p>""",
        features=[("Online booking", "Link to your booking system or a simple appointment request form."),
                  ("Treatment pages", "Clear, reassuring pages for each service you offer."),
                  ("Meet the team", "Friendly profiles that build trust before the first visit."),
                  ("New patient info", "Insurance, payment options and what to expect."),
                  ("Reviews", "Patient reviews shown where they help people decide."),
                  ("Emergency contact", "A clear path for urgent dental care."),
                  ("Accessibility", "Readable text, good contrast and keyboard-friendly navigation."),
                  ("Local schema", "Structured data that helps Google show your practice.")],
        faqs=[("How much does a dental website cost?", "Dental websites start at ${STARTER}; most practices choose the ${GROWTH} package for full treatment pages and local SEO setup."),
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
        lead="Websites for private clinics, chiropractors, physical therapists and med spas — with online booking, treatment pages and clear patient information.",
        intro="""<h2>Clear, calm and easy to book</h2>
<p>Patients researching care want reassurance: who will treat them, what to expect, and how quickly they can be seen. Thoughtful <strong>medical clinic website design</strong> answers those questions in plain language and makes booking the obvious next step.</p>
<p>We build websites for chiropractors, physical therapists and physiotherapists, private GP and family clinics, med spas, optometrists and other independent practices.</p>
<h2>Condition and treatment pages that rank</h2>
<p>Patients often search by symptom — “back pain treatment near me” — rather than by clinic name. We create pages for the conditions you treat and the services you offer, then support them with <a href="{LOCAL_SEO}">local SEO</a>. Medical content is always reviewed and approved by your team.</p>""",
        features=[("Online booking", "Connect your practice software or add a request form."),
                  ("Treatment pages", "Plain-language pages for every service you offer."),
                  ("Condition pages", "Content that matches how patients actually search."),
                  ("Practitioner profiles", "Qualifications and a friendly introduction."),
                  ("New patient info", "Insurance, pricing, forms and what to expect."),
                  ("Reviews", "Patient testimonials shown where they help."),
                  ("Accessibility", "High contrast, readable fonts and keyboard-friendly pages."),
                  ("Privacy-first forms", "Enquiry forms that ask only what’s needed.")],
        faqs=[("How much does a clinic website cost?", "Clinic websites start at ${STARTER}; most practices choose the ${GROWTH} package for full treatment and condition pages."),
              ("Do you build websites for chiropractors?", "Yes — chiropractors, physical therapists, private clinics, med spas and other independent practices."),
              ("Can patients book online?", "Yes. We connect your existing booking software or add an appointment request form."),
              ("Who writes the medical content?", "We help draft clear, patient-friendly copy. Your clinical team reviews and approves everything before it goes live.")],
    ),
    dict(
        slug="salon-spa-website-design", label="Salons, Barbers & Spas", icon="scissors",
        card="Stylish salon, barber and spa websites with online booking, price lists and Instagram-worthy galleries.",
        title="Salon, Barber & Spa Website Design | Floruv",
        desc="Salon and spa website design for hair salons, barbershops, nail studios and day spas: online booking, price lists, galleries and local SEO.",
        h1="Salon & spa website design",
        lead="Stylish websites for hair salons, barbershops, nail and beauty studios and day spas — with online booking, clear price lists and beautiful galleries.",
        intro="""<h2>Look as good online as your work does</h2>
<p>Beauty is a visual business, and clients judge your style before they ever sit in the chair. Polished <strong>salon website design</strong> showcases your work, shows prices clearly and lets clients book in a couple of taps — day or night.</p>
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
              ("Do you build websites for barbershops?", "Yes — barbershops, hair salons, nail studios, lash bars, massage therapists and day spas."),
              ("Can I update prices and photos myself?", "Yes, or send changes to us through a care plan and we’ll update them.")],
    ),
    # ------------------------------------------------------------------ OTHER LOCAL
    dict(
        slug="restaurant-website-design", label="Restaurants & Cafés", icon="utensils",
        card="Restaurant websites with menus, online ordering links and reservations that work on phones.",
        title="Restaurant Website Design | Menus & Bookings | Floruv",
        desc="Restaurant website design with mobile-friendly menus, reservations and online ordering links. Fast, beautiful sites that help diners find and choose you.",
        h1="Restaurant website design",
        lead="Beautiful, fast restaurant websites with mobile menus, reservations and ordering links — built to turn hungry searchers into guests.",
        intro="""<h2>Make diners hungry before they arrive</h2>
<p>Most people check a restaurant’s website on their phone minutes before deciding where to eat. They want the menu, opening hours, location and a way to book or order — fast. A great <strong>restaurant website design</strong> puts all of that one tap away.</p>
<p>We build fast, mobile-friendly restaurant and café websites with easy-to-update menus, reservation and ordering links, and photography that does your food justice.</p>
<h2>Found on Google and Maps</h2>
<p>With correct opening hours, menu schema and a well-managed Google Business Profile, your restaurant appears for “near me” searches and on Google Maps. Our <a href="{LOCAL_SEO}">local SEO service</a> keeps your listing accurate and your reviews growing.</p>""",
        features=[("Mobile menu", "A real, searchable menu — not a slow PDF."),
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
              ("Do you build websites for cafés and bars too?", "Yes — cafés, bakeries, bars, food trucks and other hospitality businesses.")],
    ),
    dict(
        slug="real-estate-website-design", label="Real Estate Agents", icon="key",
        card="Real estate websites for agents and small brokerages with listings, area guides and valuation forms.",
        title="Real Estate Website Design for Agents | Floruv",
        desc="Real estate website design for agents and small brokerages: listings links, neighbourhood guides, home valuation forms and local SEO that win clients.",
        h1="Real estate website design",
        lead="Websites for real estate agents, teams and small brokerages — with listings, neighbourhood guides and home valuation forms that capture leads.",
        intro="""<h2>Your personal brand, not a portal’s</h2>
<p>Buyers and sellers research agents online before they pick up the phone. A professional <strong>real estate website design</strong> builds your personal brand, shows your local expertise and captures leads you own — instead of paying for them on portals.</p>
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
              ("Do you build websites for property managers?", "Yes — agents, teams, small brokerages and property management companies."),
              ("Will I own my leads?", "Yes. Every enquiry from your website goes straight to your inbox.")],
    ),
    dict(
        slug="law-firm-website-design", label="Law Firms", icon="scale",
        card="Professional law firm websites that build trust and turn visitors into consultations.",
        title="Law Firm Website Design for Small Firms | Floruv",
        desc="Law firm website design for solo attorneys and small firms: professional, trustworthy sites with practice area pages and local SEO that bring in consultations.",
        h1="Law firm website design",
        lead="Professional websites for solo attorneys and small law firms — built to earn trust and turn visitors into consultations.",
        intro="""<h2>Build trust before the first consultation</h2>
<p>People looking for a lawyer are often stressed and comparing several firms. They decide based on credibility, clarity and how easy it is to get in touch. Professional <strong>law firm website design</strong> answers their questions and makes booking a consultation simple.</p>
<p>We design clean, authoritative websites for solo attorneys and small firms, with clear practice area pages, attorney profiles and consultation forms that respect your clients’ privacy.</p>
<h2>Practice area pages that rank</h2>
<p>Each practice area — such as family law, personal injury or immigration — gets its own page, written in plain language and structured for local search. With <a href="{LOCAL_SEO}">local SEO</a>, your firm can appear when people search for help in your city. We’ve also built a full recruiting platform for the legal sector — see <a href="{WORK}">our work</a>.</p>""",
        features=[("Practice area pages", "Clear explanations of each area you handle."),
                  ("Attorney profiles", "Credentials, experience and a human introduction."),
                  ("Consultation forms", "Simple, secure enquiry forms with clear expectations."),
                  ("Trust signals", "Bar memberships, results disclaimers and reviews."),
                  ("Plain-language FAQs", "Answers to common questions in each practice area."),
                  ("Accessibility", "Readable, keyboard-friendly pages for every visitor."),
                  ("Fast & secure", "HTTPS, quick load times and regular updates."),
                  ("Local SEO", "Optimised for “lawyer + city” searches.")],
        faqs=[("How much does a law firm website cost?", "Law firm websites start at ${STARTER}; most firms choose the ${GROWTH} package for full practice area pages and local SEO setup."),
              ("Do you build websites for solo attorneys?", "Yes. We work with solo practitioners and small firms in the US and UK."),
              ("Can you write practice area content?", "We can help draft clear, plain-language content for your review. You approve everything, and legal accuracy stays with your firm."),
              ("Will my website include a consultation form?", "Yes. Every law firm site includes a consultation request form delivered to your inbox.")],
    ),
]
