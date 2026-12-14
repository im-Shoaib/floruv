# Photo slots for the site.
# Put the final image at src/assets/img/photos/<key>.webp (1600px wide) and, optionally,
# <key>-800.webp (800px wide). Run tools/prepare_photos.py to make both from a PNG/JPG.
# A slot with no file is simply not shown, so the layout never breaks.

STYLE = ("Photorealistic documentary-style photo, shot on a full-frame camera with a 35mm lens, natural light, "
         "real textures and small everyday imperfections, candid moment (people not posing or looking at the camera), "
         "true-to-life colours, shallow depth of field. No text, no logos, no brand names, no watermarks, "
         "no readable screens.")

LAND = "Landscape 3:2 (1536 x 1024)."
PORT = "Portrait 2:3 (1024 x 1536)."

PHOTOS = {
    # ---------------- home
    "home-hero": dict(ratio=PORT, alt="Owner of a small neighbourhood bakery checking a new online order on her phone behind the counter",
        prompt="The owner of a small independent neighbourhood bakery in the United States, a woman in her late 30s with an apron, "
               "standing behind her wooden counter and smiling at her smartphone as if a new order just came in. Fresh bread and pastries "
               "on shelves behind her, warm morning sunlight through the shop window, a few soft out-of-focus details of the café."),
    "home-hero-bg": dict(ratio=LAND, alt="Independent shops on a small-town main street at dusk",
        prompt="Wide cinematic photo of a small-town main street in the United States at blue hour, a row of independent local "
               "businesses (bakery, barber shop, hardware store, café) with warm lights glowing in their windows, a few people walking, "
               "soft bokeh, calm and slightly dark overall with the brightest details at the sides and a quiet, simple area in the "
               "middle of the frame where large white text can sit."),
    # ---------------- industries
    "contractor-website-design": dict(ratio=LAND, alt="General contractor walking a homeowner through plans in a kitchen under renovation",
        prompt="A general contractor in his 40s wearing a work shirt and tool belt, showing printed renovation plans to a homeowner couple "
               "in a half-finished kitchen remodel. Exposed studs, new cabinets partly installed, sawdust, daylight from a large window. Suburban US home."),
    "roofing-website-design": dict(ratio=LAND, alt="Roofer in a safety harness installing new asphalt shingles on a suburban house",
        prompt="A roofer wearing a safety harness and work gloves nailing new dark grey asphalt shingles on the roof of a two-storey suburban "
               "American house. Clear blue sky with a few clouds, neighbouring rooftops and trees in the background, bundles of shingles beside him."),
    "plumber-hvac-website-design": dict(ratio=LAND, alt="HVAC technician checking an outdoor air conditioning unit beside a house",
        prompt="An HVAC technician in a plain navy work uniform kneeling beside an outdoor air conditioning condenser unit next to a brick "
               "house, connecting pressure gauges, tool bag open on the grass. Late-afternoon summer light, a garden hedge behind."),
    "cleaning-company-website-design": dict(ratio=LAND, alt="Professional house cleaner wiping a kitchen counter in a bright home",
        prompt="A professional house cleaner in a plain teal polo shirt and gloves wiping down a white quartz kitchen counter in a bright, "
               "modern family home. Cleaning caddy with spray bottles on the counter, sunlight through the window, sparkling clean surfaces."),
    "landscaping-website-design": dict(ratio=LAND, alt="Landscaping crew planting shrubs and laying mulch in a front garden",
        prompt="Two landscapers in work clothes planting shrubs and spreading fresh mulch along a curved garden bed in front of a suburban "
               "house. Freshly cut green lawn, wheelbarrow and tools nearby, soft morning light."),
    "auto-repair-website-design": dict(ratio=LAND, alt="Mechanic inspecting the engine of a car in a clean auto repair shop",
        prompt="A mechanic in a grey work shirt leaning over the open hood of a mid-size sedan, checking the engine with a flashlight in a "
               "clean, well-organised independent auto repair shop. Car lift and tool chests in the background, overhead shop lighting."),
    "dental-website-design": dict(ratio=LAND, alt="Dentist talking with a smiling patient in a modern dental clinic",
        prompt="A friendly dentist in light blue scrubs sitting on a stool and talking with a smiling adult patient in the dental chair "
               "before a check-up. Bright, modern, calm treatment room with soft daylight, dental equipment softly out of focus."),
    "medical-clinic-website-design": dict(ratio=LAND, alt="Physical therapist helping a patient with a shoulder exercise in a clinic",
        prompt="A physical therapist guiding a middle-aged patient through a shoulder exercise with a resistance band in a bright "
               "outpatient clinic. Treatment table, exercise equipment and plants in the background, warm natural light."),
    "salon-spa-website-design": dict(ratio=LAND, alt="Hairstylist styling a client's hair in a modern salon",
        prompt="A hairstylist blow-drying and styling a client's shoulder-length hair in a modern independent hair salon. Large round "
               "mirrors, warm lighting, plants and product shelves softly blurred in the background, relaxed atmosphere."),
    "restaurant-website-design": dict(ratio=LAND, alt="Chef plating a dish in the open kitchen of a small restaurant",
        prompt="A chef in a dark apron carefully plating a pasta dish at the pass of a small, busy neighbourhood restaurant with an open "
               "kitchen. Warm evening light, diners softly blurred at tables in the background, steam rising from pans."),
    "real-estate-website-design": dict(ratio=LAND, alt="Real estate agent handing house keys to a happy couple outside their new home",
        prompt="A real estate agent in smart casual clothes handing a set of house keys to a happy young couple on the front path of a "
               "detached suburban house with a porch. Sunny afternoon, green lawn, natural candid moment."),
    "law-firm-website-design": dict(ratio=LAND, alt="Attorney meeting a client across a desk in a small law office",
        prompt="An attorney in a suit jacket listening to a client across a wooden desk in a small, warm law office. Bookshelves with legal "
               "books, a notepad and documents on the desk, daylight from a window, calm and trustworthy mood."),
    # ---------------- services
    "custom-website-design": dict(ratio=LAND, alt="Web designer sketching website layouts next to a large monitor",
        prompt="A web designer at a tidy desk sketching website wireframes in a notebook next to a large monitor showing a colourful, "
               "out-of-focus web page design. Studio with plants and daylight, coffee cup, focused creative mood."),
    "website-redesign": dict(ratio=LAND, alt="Designer comparing an old and a new website layout on a laptop and a tablet",
        prompt="Close view of a designer's hands at a desk comparing two website layouts, one on a laptop and one on a tablet, both screens "
               "softly out of focus. Printed page mockups with sticky notes spread on the desk, natural light."),
    "local-seo": dict(ratio=LAND, alt="Customer looking up local businesses on a map app while walking down a high street",
        prompt="A young woman standing on a small-town high street holding her phone with a generic map app showing location pins "
               "(no logos, screen slightly blurred), independent shop fronts behind her, late afternoon light."),
    "website-maintenance": dict(ratio=LAND, alt="Web developer checking website performance charts on a monitor",
        prompt="A web developer sitting at a desk reviewing simple performance charts on a monitor (screen out of focus, no readable text), "
               "a second laptop open beside it, calm, organised home office with daylight and a plant."),
    # ---------------- guides
    "small-business-website-cost": dict(ratio=LAND, alt="Small business owner planning a website budget with a laptop and notebook",
        prompt="A small business owner in his 40s at a kitchen table planning a budget with an open laptop, a notebook with handwritten "
               "numbers, a calculator and a mug of coffee. Morning light, focused and thoughtful expression."),
    "website-vs-google-business-profile": dict(ratio=LAND, alt="Person searching for a nearby business on their phone outside a row of local shops",
        prompt="Over-the-shoulder view of a person on a city sidewalk looking at a phone showing a generic map with business pins "
               "(screen softly blurred, no logos), a row of local shops and cafés in front of them, golden-hour light."),
    "website-not-getting-leads": dict(ratio=LAND, alt="Shop owner looking at a laptop with a quiet phone on the counter",
        prompt="The owner of a small hardware or gift shop leaning on the counter, looking at a laptop with a puzzled, thoughtful "
               "expression, phone lying silent next to it. Empty shop, late afternoon light through the window."),
    # ---------------- about
    "about": dict(ratio=LAND, alt="Web design workspace with a laptop, sketches and notes",
        prompt="A clean, modern web design workspace with no people: laptop showing an out-of-focus website, a notebook with layout "
               "sketches, colour swatches in violet and black, a coffee cup and a small plant on a light wooden desk, soft daylight."),
}
