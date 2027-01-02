# Photo slots for the site. Real stock photos from Unsplash (free Unsplash License), cropped to 3:2 and
# saved as src/assets/img/photos/<key>.webp (1600px) and <key>-800.webp. A slot with no file is simply not shown.
# Photographer credits are listed in PHOTO-CREDITS.md.

LAND = "3:2"
PORT = "2:3"

PHOTOS = {
    # optional: a photo behind the home hero (otherwise the moving collage of real projects is shown)
    "home-hero-bg": dict(ratio=LAND, alt="Independent shops on a small-town main street"),
    "home-hero": dict(ratio=PORT, alt="Owner of a local business"),
    "contractor-website-design": dict(ratio=LAND, alt="Remodeling tools laid out on timber decking", unsplash="1567361809206-74b0d6338bac"),
    "roofing-website-design": dict(ratio=LAND, alt="Roofer in a safety harness working on a shingle roof", credit="Raze Solar", unsplash="1635424709961-f3a150459ad4"),
    "plumber-hvac-website-design": dict(ratio=LAND, alt="Plumber fixing the pipes under a sink", credit="Timur Shakerzianov", unsplash="1676210134188-4c05dd172f89"),
    "cleaning-company-website-design": dict(ratio=LAND, alt="Cleaner mopping the floor of a bright living room", credit="Vitaly Gariev", unsplash="1758273238415-01ec03d9ef27"),
    "landscaping-website-design": dict(ratio=LAND, alt="Landscapers mowing and trimming a front lawn", credit="Kenny Perez", unsplash="1779636489740-6077a4198be6"),
    "auto-repair-website-design": dict(ratio=LAND, alt="Mechanic working on a car engine", credit="Sten Rademaker", unsplash="1615906655593-ad0386982a0f"),
    "dental-website-design": dict(ratio=LAND, alt="Dentist examining a smiling patient", credit="D Dental Office", unsplash="1663755489920-5e09f66d011a"),
    "medical-clinic-website-design": dict(ratio=LAND, alt="Clinician talking with a patient in a bright clinic room", unsplash="1631217868264-e5b90bb7e133"),
    "salon-spa-website-design": dict(ratio=LAND, alt="Stylist blow-drying a client’s hair in a bright salon", unsplash="1562322140-8baeececf3df"),
    "restaurant-website-design": dict(ratio=LAND, alt="Chef cooking over a flame in a restaurant kitchen", credit="Johnathan Macedo", unsplash="1600565193348-f74bd3c7ccdf"),
    "real-estate-website-design": dict(ratio=LAND, alt="Real estate agent shaking hands over a house model and keys", credit="Tuấn 123", unsplash="1781229771042-2a859f8f8022"),
    "law-firm-website-design": dict(ratio=LAND, alt="Lawyers meeting a client to sign documents", credit="Vitaly Gariev", unsplash="1758518731462-d091b0b4ed0d"),
    "custom-website-design": dict(ratio=LAND, alt="Custom roofing company website shown on desktop and phone"),
    "website-redesign": dict(ratio=LAND, alt="Travel website rebuilt from WordPress to custom Laravel, desktop and phone"),
    "conversion-landing-pages": dict(ratio=LAND, alt="Solar quote landing page on desktop and phone with lead form"),
    "local-seo": dict(ratio=LAND, alt="Local business ranking first in the Google Map Pack with call button"),
    "website-maintenance": dict(ratio=LAND, alt="Monthly website care report with uptime, backups and health score"),
    "ai-chatbots": dict(ratio=LAND, alt="AI assistant chat booking an AC repair appointment"),
    "ai-automation": dict(ratio=LAND, alt="Lead follow-up automation workflow with missed-call text-back"),
    "web-app-development": dict(ratio=LAND, alt="Rental web app with tenant portal on phone and listings map"),
    "laravel-php-development": dict(ratio=LAND, alt="Custom Laravel operations dashboard with orders and revenue"),
    "small-business-website-cost": dict(ratio=LAND, alt="Small business owner on the phone while working on a laptop", credit="Vitaly Gariev", unsplash="1753164597612-5e71b83fda91"),
    "website-vs-google-business-profile": dict(ratio=LAND, alt="Local shop front with a bicycle parked outside", credit="Tem Rysh", unsplash="1528698827591-e19ccd7bc23d"),
    "website-not-getting-leads": dict(ratio=LAND, alt="Shop owner standing in his store", credit="Centre for Ageing Better", unsplash="1764173039192-2bbd508d5211"),
    "booked-job-system": dict(ratio=LAND, alt="Booked-Job System dashboard with leads, bookings and missed-call text-back"),
    "missed-call-text-back": dict(ratio=LAND, alt="Missed-call text-back workflow: missed call detected, then an SMS follow-up is sent"),
    "hvac-website-design": dict(ratio=LAND, alt="Outdoor air-conditioning unit beside a house wall in bright sun", unsplash="1724488751821-1415f5cf4960"),
    "services-hub": dict(ratio=LAND, alt="Tradesperson using a pipe cutter in a workshop with tools on the wall", unsplash="1673870861507-d72aa6855d89"),
    "guides-hub": dict(ratio=LAND, alt="Laptop and open notebook on a desk by a window", unsplash="1501504905252-473c47e087f8"),
    "electrician-website-design": dict(ratio=LAND, alt="Electrician working inside an open residential breaker panel", unsplash="1660330590022-9f4ff56b63f6"),
    "white-label-development": dict(ratio=LAND, alt="White-label website projects delivered for agency partners"),
    "about": dict(ratio=LAND, alt="Small team working together on laptops around a table", unsplash="1522202176988-66273c2fd55f"),
    # guide-specific covers (generated for Floruv guides; distinct from service card images)
    "guide-white-label-web-development-for-agencies": dict(ratio=LAND, alt="Two agency professionals reviewing a website design together at a desk"),
    "guide-white-label-web-development-cost-agencies": dict(ratio=LAND, alt="Agency owner working through a development budget with a calculator and laptop"),
    "guide-ai-chatbot-for-hvac-companies": dict(ratio=LAND, alt="HVAC technician checking his phone beside an air-conditioning unit at dusk"),
    "guide-missed-call-text-back-cost-home-service": dict(ratio=LAND, alt="Plumber repairing pipes under a kitchen sink while his phone rests on the counter"),
    "guide-speed-to-lead-missed-call-text-back-contractors": dict(ratio=LAND, alt="Contractor in his work van quickly reaching for his ringing phone"),
    "guide-missed-lead-problem-home-service-companies": dict(ratio=LAND, alt="Unanswered phone lighting up on an empty home-service office desk in the evening"),
    "guide-ai-chatbot-vs-live-chat-vs-receptionist": dict(ratio=LAND, alt="Receptionist with a headset working at a laptop at a front desk"),
    "guide-hvac-website-design": dict(ratio=LAND, alt="Example HVAC website layout with call and booking buttons and a missed-call text-back conversation"),
}
