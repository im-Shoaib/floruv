# Photo slots for the site. Real stock photos from Unsplash (free Unsplash License), cropped to 3:2 and
# saved as src/assets/img/photos/<key>.webp (1600px) and <key>-800.webp. A slot with no file is simply not shown.
# Photographer credits are listed in PHOTO-CREDITS.md.

LAND = "3:2"
PORT = "2:3"

PHOTOS = {
    # optional: a photo behind the home hero (otherwise the moving collage of real projects is shown)
    "home-hero-bg": dict(ratio=LAND, alt="Independent shops on a small-town main street"),
    "home-hero": dict(ratio=PORT, alt="Owner of a local business"),
    "contractor-website-design": dict(ratio=LAND, alt="Contractor using a power tool on a job site", credit="Jeriden Villegas", unsplash="1589939705384-5185137a7f0f"),
    "roofing-website-design": dict(ratio=LAND, alt="Roofer in a safety harness working on a shingle roof", credit="Raze Solar", unsplash="1635424709961-f3a150459ad4"),
    "plumber-hvac-website-design": dict(ratio=LAND, alt="Plumber fixing the pipes under a sink", credit="Timur Shakerzianov", unsplash="1676210134188-4c05dd172f89"),
    "cleaning-company-website-design": dict(ratio=LAND, alt="Cleaner mopping the floor of a bright living room", credit="Vitaly Gariev", unsplash="1758273238415-01ec03d9ef27"),
    "landscaping-website-design": dict(ratio=LAND, alt="Landscapers mowing and trimming a front lawn", credit="Kenny Perez", unsplash="1779636489740-6077a4198be6"),
    "auto-repair-website-design": dict(ratio=LAND, alt="Mechanic working on a car engine", credit="Sten Rademaker", unsplash="1615906655593-ad0386982a0f"),
    "dental-website-design": dict(ratio=LAND, alt="Dentist examining a smiling patient", credit="D Dental Office", unsplash="1663755489920-5e09f66d011a"),
    "medical-clinic-website-design": dict(ratio=LAND, alt="Physical therapist treating a patient’s knee", credit="yury kirillov", unsplash="1649751361457-01d3a696c7e6"),
    "salon-spa-website-design": dict(ratio=LAND, alt="Barber styling a client’s hair in a salon", credit="delfina pan", unsplash="1605497788044-5a32c7078486"),
    "restaurant-website-design": dict(ratio=LAND, alt="Chef cooking over a flame in a restaurant kitchen", credit="Johnathan Macedo", unsplash="1600565193348-f74bd3c7ccdf"),
    "real-estate-website-design": dict(ratio=LAND, alt="Real estate agent shaking hands over a house model and keys", credit="Tuấn 123", unsplash="1781229771042-2a859f8f8022"),
    "law-firm-website-design": dict(ratio=LAND, alt="Lawyers meeting a client to sign documents", credit="Vitaly Gariev", unsplash="1758518731462-d091b0b4ed0d"),
    "custom-website-design": dict(ratio=LAND, alt="Designer sketching on a tablet at a desk with a monitor", credit="Mahmudul Hasan", unsplash="1761122827167-159d1d272313"),
    "website-redesign": dict(ratio=LAND, alt="Laptop and monitor on a tidy web designer’s desk", credit="Domenico Loia", unsplash="1499951360447-b19be8fe80f5"),
    "local-seo": dict(ratio=LAND, alt="Person searching a local business on a map app", credit="henry perks", unsplash="1548345680-f5475ea5df84"),
    "website-maintenance": dict(ratio=LAND, alt="Laptop showing website analytics dashboard", credit="Carlos Muza", unsplash="1460925895917-afdab827c52f"),
    "ai-chatbots": dict(ratio=LAND, alt="Customer chatting with a business on a smartphone", credit="Brett Wharton", unsplash="1776797391265-01a0490d4c99"),
    "ai-automation": dict(ratio=LAND, alt="Business owner reviewing automated reports on a laptop", credit="Apex Virtual Education", unsplash="1763038311036-6d18805537e5"),
    "web-app-development": dict(ratio=LAND, alt="Laptop screen showing application code", credit="Mohammad Rahmani", unsplash="1607799279861-4dd421887fb3"),
    "laravel-php-development": dict(ratio=LAND, alt="MacBook with lines of code on a developer’s desk", credit="Christopher Gower", unsplash="1498050108023-c5249f4df085"),
    "small-business-website-cost": dict(ratio=LAND, alt="Small business owner on the phone while working on a laptop", credit="Vitaly Gariev", unsplash="1753164597612-5e71b83fda91"),
    "website-vs-google-business-profile": dict(ratio=LAND, alt="Local shop front with a bicycle parked outside", credit="Tem Rysh", unsplash="1528698827591-e19ccd7bc23d"),
    "website-not-getting-leads": dict(ratio=LAND, alt="Shop owner standing in his store", credit="Centre for Ageing Better", unsplash="1764173039192-2bbd508d5211"),
    "about": dict(ratio=LAND, alt="Web development workspace with computer screens", credit="Lee Campbell", unsplash="1467232004584-a241de8bcf5d"),
}
