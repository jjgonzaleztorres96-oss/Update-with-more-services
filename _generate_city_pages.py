#!/usr/bin/env python3
"""Generate 8 local SEO city landing pages for Cornerstone Painting."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# ── City data ────────────────────────────────────────────────────────────────

CITIES = [
  {
    "slug": "toronto",
    "name": "Toronto",
    "region": "Toronto, ON",
    "title": "Painters in Toronto, ON | Cornerstone Painting",
    "meta": "Toronto's trusted painting company since 2009. Interior, exterior, and cabinet painting across all neighbourhoods — Forest Hill, Rosedale, Annex, Leslieville and beyond. Free written estimate within 12 hours.",
    "h1": "Toronto's Trusted<br>Painting Company",
    "hero_sub": "Professional interior, exterior, and cabinet painting across all Toronto neighbourhoods — from Forest Hill to Leslieville, The Annex to Scarborough.",
    "intro_h2": "Local painters who know Toronto.",
    "intro_p1": "Toronto is one of Canada's most architecturally diverse cities. Painting it properly means knowing the difference between century-old plaster walls in a Cabbagetown Victorian, poured concrete in a downtown condo, and modern drywall in a North York new build. We've been working across the city since 2009 and have seen every surface type it has.",
    "intro_p2": "We serve all Toronto neighbourhoods — including Forest Hill, Rosedale, Leaside, The Annex, High Park, Leslieville, The Beaches, North York, Scarborough, and Etobicoke. Every project gets a written estimate, a dedicated crew, and a final walkthrough before we consider the job complete.",
    "svc_interior": "From plaster walls in the Annex to open-concept condos downtown — walls, ceilings, trim, and doors with full surface prep and furniture protection on every job.",
    "svc_exterior": "Toronto's wet winters and hot summers are hard on exterior paint. We use premium Sherwin-Williams and Benjamin Moore coatings designed to outlast the climate.",
    "svc_cabinet": "A kitchen refresh without the renovation cost. Cabinet doors are removed, sanded, primed, and spray-finished for a factory-smooth result that lasts.",
    "faqs": [
      ("Do you paint condos in downtown Toronto?",
       "Yes — we handle condo painting regularly. We're experienced working within building requirements, elevator bookings, and noise restrictions. We'll coordinate with your property manager as needed."),
      ("Can you paint heritage or older homes with plaster walls?",
       "Yes. Many Toronto homes — especially in The Annex, Cabbagetown, and Rosedale — have original plaster that requires different preparation than drywall. We're comfortable with both."),
      ("Do you offer free estimates in Toronto?",
       "All estimates are free, written, and itemized. We aim to have yours ready within 12 hours of an on-site visit or photo review."),
      ("What areas of Toronto do you cover?",
       "All Toronto neighbourhoods: Forest Hill, Rosedale, Leaside, Midtown, The Annex, High Park, Leslieville, The Beaches, Scarborough, North York, and Etobicoke, among others."),
    ],
    "nearby": ["richmond-hill", "vaughan", "markham", "aurora"],
  },
  {
    "slug": "richmond-hill",
    "name": "Richmond Hill",
    "region": "Richmond Hill, ON",
    "title": "Painters in Richmond Hill, ON | Cornerstone Painting",
    "meta": "Professional painting services in Richmond Hill — interior, exterior, and cabinet painting for Richmond Hill homeowners. Bayview Hill, Oak Ridges, Mill Pond and beyond. Free written estimates.",
    "h1": "Painters in<br>Richmond Hill",
    "hero_sub": "Premium painting services across Richmond Hill — from Bayview Hill estates to Oak Ridges homes. Interior, exterior, and cabinet painting with a written estimate within 12 hours.",
    "intro_h2": "Quality painting for Richmond Hill homes.",
    "intro_p1": "Richmond Hill homeowners have high standards — and so do we. Whether it's a newly built home along the Yonge Street corridor, an established property in Bayview Hill or Mill Pond, or a custom build in Oak Ridges, we bring the same level of preparation and craftsmanship to every job.",
    "intro_p2": "Our Richmond Hill clients value reliability: a crew that shows up when scheduled, prep work that's actually done thoroughly, and a result that looks finished in every corner and along every trim line. All estimates are written and clear — no surprises.",
    "svc_interior": "Walls, ceilings, trim, doors, and accent features. We protect your furniture and floors, do thorough surface prep, and leave your home cleaner than we found it.",
    "svc_exterior": "From brick-clad Richmond Hill homes to stucco and siding, we use premium coatings rated for Ontario's climate — with thorough masking, prep, and cleanup.",
    "svc_cabinet": "Transform your kitchen or bathroom without a full renovation. We use professional spray equipment for a smooth, durable, factory-quality cabinet finish.",
    "faqs": [
      ("Do you serve all areas of Richmond Hill?",
       "Yes — we cover all Richmond Hill neighbourhoods including Oak Ridges, Bayview Hill, Mill Pond, Crosby, Langstaff, and the Yonge Street corridor."),
      ("How long does interior painting take for a Richmond Hill home?",
       "A typical 3–4 bedroom home takes 2–4 days depending on condition and scope. We'll give you a clear timeline in your written estimate."),
      ("What paint brands do you use?",
       "We work exclusively with Sherwin-Williams and Benjamin Moore — two of the most durable and colour-accurate brands available. We'll recommend the right sheen and formula for each surface."),
      ("How far in advance should I book?",
       "We recommend 2–4 weeks in advance for interior work and 4–6 weeks for exterior projects. Our schedule fills quickly in spring and summer."),
    ],
    "nearby": ["toronto", "vaughan", "aurora", "markham"],
  },
  {
    "slug": "vaughan",
    "name": "Vaughan",
    "region": "Vaughan, ON",
    "title": "Painters in Vaughan, ON | Cornerstone Painting",
    "meta": "Professional painting services in Vaughan — interior, exterior, and cabinet painting in Kleinburg, Maple, Thornhill, Woodbridge, and Concord. Free estimates within 12 hours.",
    "h1": "Painters in Vaughan",
    "hero_sub": "Trusted painting services across Vaughan — from Kleinburg estates to Maple townhomes. Interior, exterior, and cabinet painting done with care and precision.",
    "intro_h2": "Serving Vaughan's growing community.",
    "intro_p1": "Vaughan is one of the fastest-growing cities in Canada, and its housing stock reflects that diversity — everything from custom-built estates in Kleinburg to newer townhomes in Maple and master-planned communities in Concord. We've been serving Vaughan homeowners throughout this growth and know what each neighbourhood's homes require.",
    "intro_p2": "No matter the project, we approach every Vaughan home the same way: a thorough walkthrough, a detailed written estimate, proper surface preparation, and a clean finish. We don't rush, and we don't cut corners on prep — which is what separates a paint job that lasts from one that doesn't.",
    "svc_interior": "Walls, ceilings, trim, doors, and feature walls throughout your Vaughan home. We match colours precisely and leave every surface clean, smooth, and consistent.",
    "svc_exterior": "Siding, brick, stucco, soffit, and trim. We use premium coatings that stand up to Vaughan's winters and summer humidity — with full prep and masking.",
    "svc_cabinet": "Kitchen and bathroom cabinet refinishing for Vaughan homes. Doors removed, sanded, primed, and spray-finished for a result that looks and feels brand new.",
    "faqs": [
      ("Do you paint new construction homes in Vaughan?",
       "Yes — we work with both homeowners and builders on new construction. We're familiar with the preparation new builds require and can work within builder timelines."),
      ("Which Vaughan neighbourhoods do you serve?",
       "All of Vaughan including Kleinburg, Maple, Woodbridge, Thornhill (Vaughan), Concord, and Carrville."),
      ("Can you match my current wall colour exactly?",
       "In most cases, yes. We use a spectrophotometer to match existing colours precisely. We always provide a test swatch for your approval before proceeding."),
      ("How soon can I get an estimate?",
       "We aim to have a written estimate ready within 12 hours of an on-site visit or photo review. Call or use the estimate form and we'll arrange a convenient time."),
    ],
    "nearby": ["woodbridge", "toronto", "richmond-hill", "king-city"],
  },
  {
    "slug": "markham",
    "name": "Markham",
    "region": "Markham, ON",
    "title": "Painters in Markham, ON | Cornerstone Painting",
    "meta": "Expert painting services in Markham — interior, exterior, and cabinet painting in Unionville, Cornell, Milliken, and across the city. Free estimates. Cornerstone Painting.",
    "h1": "Painters in Markham",
    "hero_sub": "Premium painting for Markham's diverse homes — from Unionville heritage properties to Cornell new builds. Interior, exterior, and cabinet painting done properly.",
    "intro_h2": "Markham painting you can count on.",
    "intro_p1": "Markham's housing is as varied as its community — from the 19th-century streetscapes of Old Unionville to the modern planned developments of Cornell and Cathedraltown. Each requires a different understanding of surfaces, preparation, and finish. We've worked across Markham for years and know how to deliver results that hold up.",
    "intro_p2": "We work with Markham homeowners who expect a professional experience: a written estimate with a clear scope, a crew that arrives on time, and a finished product that's been properly walked through. We carry full insurance and use only premium paints from Sherwin-Williams and Benjamin Moore.",
    "svc_interior": "From heritage Unionville interiors to modern open-plan homes in Cornell — walls, ceilings, trim, and doors with full prep and thorough cleanup on every job.",
    "svc_exterior": "Markham's diverse housing stock includes brick, stucco, vinyl siding, and wood. We're experienced with all surface types and use coatings rated for Ontario's climate.",
    "svc_cabinet": "A kitchen that looks brand new without a full renovation. We handle the sanding, priming, and spray finishing — you get a flawless, durable result.",
    "faqs": [
      ("Do you paint heritage homes in Unionville?",
       "Yes. Heritage homes often have specific surface challenges — older plaster, wood panelling, or multi-layered paint. We know how to prepare and finish these surfaces properly."),
      ("Which Markham neighbourhoods do you cover?",
       "All of Markham, including Unionville, Old Markham Village, Cornell, Cathedraltown, Milliken, Thornhill (Markham side), and Angus Glen."),
      ("What should I do to prepare my home for the painters?",
       "We'll advise you during the estimate walkthrough. Generally: clear walls of pictures, move small items away from walls, and ensure our crew has access to all areas being painted."),
      ("Are you fully insured for work in Markham?",
       "Yes — we carry full general liability insurance. You'll receive a copy of our insurance certificate before any work begins."),
    ],
    "nearby": ["toronto", "richmond-hill", "aurora", "newmarket"],
  },
  {
    "slug": "woodbridge",
    "name": "Woodbridge",
    "region": "Woodbridge (Vaughan), ON",
    "title": "Painters in Woodbridge, ON | Cornerstone Painting",
    "meta": "Professional painting services in Woodbridge — interior, exterior, and cabinet painting for a community that values craftsmanship. Cornerstone Painting has served Woodbridge since 2009.",
    "h1": "Painters in Woodbridge",
    "hero_sub": "Woodbridge painting specialists — interior, exterior, and cabinet painting for a community that values craftsmanship. Written estimates within 12 hours.",
    "intro_h2": "Woodbridge's community painters.",
    "intro_p1": "Woodbridge is a community with high expectations for quality, and we've been proud to meet them. From established custom homes along Islington Avenue to newer builds throughout the area, we bring precise surface prep, premium materials, and meticulous finishing to every project.",
    "intro_p2": "We know Woodbridge homeowners take their homes seriously. That's why we don't rush preparation, don't skip priming, and don't consider a job finished until the client has walked through the completed space and is satisfied. Every estimate is free, written, and detailed.",
    "svc_interior": "Walls, ceilings, trim, doors, and custom feature walls throughout your Woodbridge home. Thorough prep, premium paints, and a clean finish on every job.",
    "svc_exterior": "From brick to stucco to siding — we protect and refinish Woodbridge exteriors using high-durability coatings that stand up to Ontario's seasons.",
    "svc_cabinet": "Transform your kitchen or bathroom cabinets with a factory-smooth spray finish. Doors removed and finished individually — the result is as good as new cabinetry.",
    "faqs": [
      ("How long has Cornerstone served Woodbridge?",
       "We've been serving Woodbridge and the greater Vaughan area since 2009. We have a strong history of work in the community and many repeat clients in the area."),
      ("Do you offer cabinet painting in Woodbridge?",
       "Yes — kitchen and bathroom cabinet painting is one of our most popular services. It's a cost-effective way to dramatically improve the look of your kitchen."),
      ("What exterior paints do you recommend for our climate?",
       "We use Sherwin-Williams Emerald Exterior and Benjamin Moore Aura Exterior — both rated for Ontario's freeze-thaw cycles and UV exposure."),
      ("Do you provide a warranty on your work?",
       "Yes — we offer a 2-year workmanship warranty on all painting services. If something isn't right, we'll come back and fix it at no charge."),
    ],
    "nearby": ["vaughan", "toronto", "richmond-hill", "king-city"],
  },
  {
    "slug": "king-city",
    "name": "King City",
    "region": "King City, ON",
    "title": "Painters in King City, ON | Cornerstone Painting",
    "meta": "Premium painting services in King City — estate and luxury home painting, interior and exterior. Cornerstone Painting brings precision and care to King City's exceptional properties.",
    "h1": "Painters in King City",
    "hero_sub": "Estate and luxury painting services in King City — meticulous preparation, premium paints, and flawless results for homes that deserve nothing less.",
    "intro_h2": "Premium painting for King City's exceptional homes.",
    "intro_p1": "King City is home to some of the most beautiful properties in the GTA — large estate homes, custom builds on generous lots, and properties where painting needs to match the surrounding craftsmanship. We specialize in exactly that kind of careful, unhurried work.",
    "intro_p2": "Every King City project gets our full attention: proper surface preparation (never rushed), premium paints from Sherwin-Williams and Benjamin Moore, and a thorough final walkthrough. We're comfortable with large exteriors, high-end interiors, and occupied homes where careful work matters.",
    "svc_interior": "Walls, ceilings, trim, custom millwork, built-ins, and doors. We work carefully in high-end interiors with full protection of floors, furniture, and existing finishes throughout.",
    "svc_exterior": "Large-scale exterior painting for King City's estate properties. All surface types — brick, stone, stucco, board-and-batten, and wood — handled with full prep and care.",
    "svc_cabinet": "Luxury kitchen cabinetry deserves a finish that matches. We use professional spray equipment and premium topcoats for a durable, flawless result.",
    "faqs": [
      ("Do you paint large estate homes in King City?",
       "Yes — estate homes are a core part of what we do. We're experienced with large-scale projects, multi-week timelines, and working carefully in occupied luxury homes."),
      ("What exterior paint systems are best for King City's climate?",
       "We typically recommend Sherwin-Williams Emerald or Benjamin Moore Aura Exterior — both provide excellent coverage, durability, and UV resistance for Ontario's conditions."),
      ("How far in advance should I book?",
       "For larger projects, 4–8 weeks in advance is ideal. We schedule carefully to ensure the right crew and ample timeline for each job."),
      ("Do you paint millwork and built-ins?",
       "Yes — built-ins, wainscoting, coffered ceilings, and decorative millwork are all within our scope. We use the appropriate primers and topcoats for each surface type."),
    ],
    "nearby": ["vaughan", "woodbridge", "aurora", "newmarket"],
  },
  {
    "slug": "aurora",
    "name": "Aurora",
    "region": "Aurora, ON",
    "title": "Painters in Aurora, ON | Cornerstone Painting",
    "meta": "Professional painting services in Aurora, ON — interior, exterior, and cabinet painting for Aurora homeowners. Heritage homes, new builds, and everything in between. Free estimates.",
    "h1": "Painters in Aurora",
    "hero_sub": "Expert painting services across Aurora — from heritage homes along Yonge Street to growing residential communities. Quality you can see from every angle.",
    "intro_h2": "Serving Aurora with care and precision.",
    "intro_p1": "Aurora is a town of character — 19th-century homes along Yonge Street, mid-century neighbourhoods, and growing residential communities on the edges of the city. We've been working in Aurora for years and appreciate the variety of homes and surfaces the town presents.",
    "intro_p2": "Our Aurora clients value the same things we do: a crew that shows up when scheduled, prep work done properly, and a finished result that holds up over time. All estimates are free and written — we'll have yours ready within 12 hours.",
    "svc_interior": "Aurora's homes range from heritage plaster interiors to modern open-plan layouts — we're comfortable with both. Walls, ceilings, trim, and doors with thorough prep every time.",
    "svc_exterior": "Whether your Aurora home is brick, siding, or stucco, we use premium coatings designed to handle Ontario's temperature swings and humidity.",
    "svc_cabinet": "A kitchen update with lasting results. Our spray-finished cabinets are smooth, durable, and look exactly like new cabinetry at a fraction of the replacement cost.",
    "faqs": [
      ("Do you paint heritage homes in Aurora?",
       "Yes. Older Aurora homes — particularly along Yonge Street and in the historic core — often have original wood trim, plaster walls, and layered paint requiring specific preparation. We handle all of it."),
      ("How do I know if my exterior needs repainting?",
       "Signs include peeling, chalking, fading, cracking, or visible wood exposure. We can assess your exterior during a free on-site visit and give you an honest recommendation."),
      ("How long does a typical interior project take?",
       "A standard 3-bedroom Aurora home takes 2–3 days for interior painting. We'll give you a clear timeline in your written estimate before we begin."),
      ("Which Aurora neighbourhoods do you serve?",
       "All of Aurora — including the historic Yonge Street corridor, Aurora Heights, Bayview Wellington, Aurora Grove, and Vandorf-Springhill."),
    ],
    "nearby": ["richmond-hill", "newmarket", "king-city", "markham"],
  },
  {
    "slug": "newmarket",
    "name": "Newmarket",
    "region": "Newmarket, ON",
    "title": "Painters in Newmarket, ON | Cornerstone Painting",
    "meta": "Professional painting services in Newmarket, ON — interior, exterior, and cabinet painting. Serving Newmarket homeowners with quality and reliability since 2009. Free estimates within 12 hours.",
    "h1": "Painters in Newmarket",
    "hero_sub": "Trusted painting services across Newmarket — reliable, clean, and done right. Interior, exterior, and cabinet painting with a free written estimate.",
    "intro_h2": "Newmarket's painting professionals.",
    "intro_p1": "Newmarket is a growing city with a strong community feel and a mix of housing — from older homes in the central core to newer developments in Stonehaven, Summerhill, and Gorham-College. We've been serving GTA homeowners for over 15 years, and Newmarket is a community we're proud to work in.",
    "intro_p2": "We believe every Newmarket home deserves the same care and quality regardless of size or budget. Our quotes are detailed and transparent, our preparation is thorough, and our team is reliable. You'll always know what to expect — from estimate to final walkthrough.",
    "svc_interior": "Walls, ceilings, trim, and doors throughout your Newmarket home. We protect your furnishings, prepare surfaces properly, and clean up completely when we're done.",
    "svc_exterior": "Newmarket homes face the same Ontario climate challenges as the rest of the GTA. We use premium paints tested for durability in freeze-thaw conditions.",
    "svc_cabinet": "Update your kitchen or bathroom cabinets with a spray finish that looks professional and lasts. No full renovation required — just a fresh, clean result.",
    "faqs": [
      ("Do you serve all of Newmarket?",
       "Yes — we cover all Newmarket neighbourhoods including the Historic Downtown, Stonehaven, Summerhill Estates, Gorham-College, and Glenway."),
      ("What should I expect from an interior painting project?",
       "We start with a walkthrough and written estimate. On the job day, we arrive on time, protect your floors and furniture, prep surfaces properly, apply paint, and do a final walkthrough with you before leaving."),
      ("How do I get a free estimate in Newmarket?",
       "Call us at 437-242-3829 or use the estimate form on this page. We'll arrange an on-site visit or review photos, and have a written estimate ready within 12 hours."),
      ("Do you offer exterior painting in Newmarket?",
       "Yes — exterior painting is a core service. We work on siding, brick, stucco, soffit, fascia, and trim. Best booked in spring or early fall for ideal temperature and humidity conditions."),
    ],
    "nearby": ["aurora", "king-city", "richmond-hill", "markham"],
  },
]

CITY_NAMES = {c["slug"]: c["name"] for c in CITIES}

# ── SVG icons ─────────────────────────────────────────────────────────────────

ICONS = {
  "interior": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
  "exterior": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/></svg>',
  "cabinet":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="8" rx="2"/><rect x="2" y="13" width="20" height="8" rx="2"/><line x1="9" y1="7" x2="15" y2="7"/><line x1="9" y1="17" x2="15" y2="17"/></svg>',
}

# ── Shared blocks ──────────────────────────────────────────────────────────────

NAV = """\
  <nav>
    <div class="nav-inner">
      <button class="nav-estimate-btn" id="open-estimate" type="button" aria-label="Get a free estimate">Estimate</button>
      <a href="index.html" class="logo"><img src="logo.webp" alt="Cornerstone Painting" class="logo-img"></a>
      <ul class="nav-links">
        <li><a href="services.html">Services</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="gallery.html">Gallery</a></li>
        <li><a href="areas.html" class="active">Areas</a></li>
        <li><a href="blog.html">Blog</a></li>
      </ul>
      <div class="nav-right">
        <a href="tel:+14372423829" class="nav-phone">437-242-3829</a>
        <div class="nav-sep"></div>
        <div class="nav-socials">
          <a href="https://www.facebook.com/people/Cornerstone-Pro-Painting/61587458210448/" aria-label="Facebook" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg></a>
          <a href="https://www.instagram.com/cornerstonepropainting/" aria-label="Instagram" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
        </div>
        <div class="nav-sep"></div>
        <a href="index.html#contact" class="nav-cta">Free Quote</a>
      </div>
      <label class="hamburger" for="menu-toggle"><span></span><span></span><span></span></label>
    </div>
  </nav>
  <input type="checkbox" id="menu-toggle" />
  <div class="mobile-menu">
    <a href="services.html">Services</a>
    <a href="about.html">About</a>
    <a href="gallery.html">Gallery</a>
    <a href="areas.html">Areas</a>
    <a href="blog.html">Blog</a>
    <a href="index.html#contact" class="m-cta">Free Quote</a>
  </div>"""

FLOAT_CTA = """\
  <a href="tel:+14372423829" class="float-cta" aria-label="Call us">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 1.27h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L7.91 8.91a16 16 0 0 0 6 6l.96-.96a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7a2 2 0 0 1 1.72 2.02z"/></svg>
  </a>"""

FOOTER = """\
  <footer class="site-footer">
    <div class="site-footer-inner">
      <div class="footer-brand">
        <div class="footer-brand-name">
          <span class="footer-brand-main">CORNERSTONE</span>
          <span class="footer-brand-sub">PAINTING</span>
        </div>
        <p class="footer-tagline">Premium painters trusted across<br>Toronto &amp; the GTA since 2009.</p>
        <div class="footer-socials">
          <a href="https://www.facebook.com/people/Cornerstone-Pro-Painting/61587458210448/" aria-label="Facebook" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg></a>
          <a href="https://www.instagram.com/cornerstonepropainting/" aria-label="Instagram" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg></a>
        </div>
      </div>
      <div class="footer-col">
        <h5 class="footer-col-head">Services</h5>
        <ul>
          <li><a href="services.html#interior">Interior Painting</a></li>
          <li><a href="services.html#exterior">Exterior Painting</a></li>
          <li><a href="services.html">Cabinet Painting</a></li>
          <li><a href="services.html">Expert Spray Finishes</a></li>
          <li><a href="services.html#commercial">Commercial Painting</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h5 class="footer-col-head">Company</h5>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="gallery.html">Gallery</a></li>
          <li><a href="blog.html">Blog</a></li>
          <li><a href="areas.html">Areas Served</a></li>
        </ul>
      </div>
      <div class="footer-col footer-col-contact">
        <h5 class="footer-col-head">Contact</h5>
        <a href="tel:+14372423829" class="footer-phone">437-242-3829</a>
        <ul class="footer-areas">
          <li>Toronto, ON</li>
          <li>Richmond Hill</li>
          <li>Vaughan</li>
          <li>Markham</li>
          <li>Aurora &amp; Newmarket</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-bottom-inner">
        <span>&#169; 2026 Cornerstone Painting. All rights reserved.</span>
        <span>Toronto &amp; GTA Professional Painters</span>
      </div>
    </div>
  </footer>"""

ESTIMATE_DRAWER = """\
  <!-- Estimate Drawer -->
  <div class="est-overlay" id="est-overlay" role="dialog" aria-modal="true" aria-label="Get a free estimate">
    <div class="est-drawer">
      <span class="est-handle"></span>
      <div class="est-header">
        <div class="est-header-text">
          <span class="est-title">Get Your Free Estimate</span>
          <span class="est-sub">2 min form &#x2014; we reply within 12 hours</span>
        </div>
        <button class="est-close" id="est-close" aria-label="Close estimate form">&#x2715;</button>
      </div>
      <div class="est-steps">
        <div class="est-step est-step--active" data-step="1"><span class="est-step-dot">1</span><span class="est-step-label">The Job</span></div>
        <div class="est-step-line"></div>
        <div class="est-step" data-step="2"><span class="est-step-dot">2</span><span class="est-step-label">Details</span></div>
        <div class="est-step-line"></div>
        <div class="est-step" data-step="3"><span class="est-step-dot">3</span><span class="est-step-label">Contact</span></div>
      </div>
      <form id="est-form" novalidate>
        <div class="est-panel" data-panel="1">
          <p class="est-q">What would you like painted?</p>
          <div class="est-cards" id="est-service">
            <label class="est-card"><input type="radio" name="service" value="Interior Painting" /><div class="est-card-face"><span class="est-card-icon">&#x1F3E0;</span><span>Interior</span></div></label>
            <label class="est-card"><input type="radio" name="service" value="Exterior Painting" /><div class="est-card-face"><span class="est-card-icon">&#x1F3E1;</span><span>Exterior</span></div></label>
            <label class="est-card"><input type="radio" name="service" value="Cabinet Painting" /><div class="est-card-face"><span class="est-card-icon">&#x1FA9F;</span><span>Cabinets</span></div></label>
            <label class="est-card"><input type="radio" name="service" value="Commercial Painting" /><div class="est-card-face"><span class="est-card-icon">&#x1F3E2;</span><span>Commercial</span></div></label>
          </div>
          <div class="est-rooms-wrap" id="est-rooms-wrap" style="display:none">
            <p class="est-q">How many rooms?</p>
            <div class="est-pills" id="est-rooms">
              <label class="est-pill"><input type="radio" name="rooms" value="1" /><span>1</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="2" /><span>2</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="3" /><span>3</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="4" /><span>4</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="5+" /><span>5+</span></label>
              <label class="est-pill"><input type="radio" name="rooms" value="Whole house" /><span>Whole house</span></label>
            </div>
          </div>
          <p class="est-q">When are you looking to start?</p>
          <div class="est-pills" id="est-timeline">
            <label class="est-pill"><input type="radio" name="timeline" value="ASAP" /><span>ASAP</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="Within 1 month" /><span>Within 1 month</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="1&#x2013;3 months" /><span>1&#x2013;3 months</span></label>
            <label class="est-pill"><input type="radio" name="timeline" value="Just planning" /><span>Just planning</span></label>
          </div>
          <button type="button" class="btn btn-accent est-next" data-target="2" style="width:100%;justify-content:center">Next &#x2192;</button>
        </div>
        <div class="est-panel" data-panel="2" style="display:none">
          <label class="est-label">Current wall / surface colour</label>
          <input type="text" class="est-input" name="current_color" placeholder="e.g. Builder white, beige, not sure" />
          <label class="est-label">Wall / surface condition</label>
          <div class="est-pills">
            <label class="est-pill"><input type="radio" name="condition" value="Good" /><span>Good</span></label>
            <label class="est-pill"><input type="radio" name="condition" value="Minor repairs needed" /><span>Minor repairs</span></label>
            <label class="est-pill"><input type="radio" name="condition" value="Major repairs needed" /><span>Major repairs</span></label>
          </div>
          <label class="est-label">Your area / neighbourhood</label>
          <input type="text" class="est-input" name="area" placeholder="e.g. North York, Mississauga, Toronto" />
          <label class="est-label">Add photos (optional, up to 3)</label>
          <div class="est-upload" id="est-upload-zone">
            <input type="file" id="est-photos" name="photos" accept="image/*" multiple />
            <div class="est-upload-label">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" width="28" height="28"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
              <span>Tap to add photos</span>
              <span class="est-upload-hint">JPG or PNG, max 5 MB each</span>
            </div>
            <div class="est-previews" id="est-previews"></div>
          </div>
          <label class="est-label">Additional notes (optional)</label>
          <textarea class="est-input" name="notes" rows="3" placeholder="Anything else we should know&#x2026;"></textarea>
          <div class="est-nav-row">
            <button type="button" class="est-back" data-target="1">&#x2190; Back</button>
            <button type="button" class="btn btn-accent est-next" data-target="3">Next &#x2192;</button>
          </div>
        </div>
        <div class="est-panel" data-panel="3" style="display:none">
          <p class="est-q">Almost done &#x2014; where should we send your estimate?</p>
          <div class="est-row-2">
            <div><label class="est-label">First name *</label><input type="text" class="est-input" name="first_name" placeholder="Jay" required /></div>
            <div><label class="est-label">Last name</label><input type="text" class="est-input" name="last_name" placeholder="Gonzalez" /></div>
          </div>
          <label class="est-label">Phone number *</label>
          <input type="tel" class="est-input" name="phone" placeholder="416-555-1234" />
          <label class="est-label">Email address</label>
          <input type="email" class="est-input" name="email" placeholder="you@email.com" />
          <div class="est-nav-row">
            <button type="button" class="est-back" data-target="2">&#x2190; Back</button>
            <button type="submit" class="btn btn-accent est-submit-btn" id="est-submit">Send Request</button>
          </div>
          <p class="est-fine">Free estimate &#x2014; no obligation. We reply within 12 hours.</p>
          <div id="est-status"></div>
        </div>
      </form>
      <div class="est-success" id="est-success" style="display:none">
        <div class="est-success-icon">&#x2713;</div>
        <h3>Request Sent!</h3>
        <p>We&#x2019;ll reach out within 12 hours with your free written estimate.</p>
        <a href="tel:+14372423829" class="btn btn-accent" style="display:inline-flex;margin:0 auto">Call Us: 437-242-3829</a>
      </div>
    </div>
  </div>
  <script src="estimate.js"></script>
  <script src="animations.js"></script>"""

# ── Page generator ─────────────────────────────────────────────────────────────

def service_card(title, desc, icon_key):
    return f"""\
          <div class="city-svc-card">
            <div class="city-svc-icon">{ICONS[icon_key]}</div>
            <h3>{title}</h3>
            <p>{desc}</p>
            <a href="index.html#contact" class="city-svc-link">Get a Free Estimate &nbsp;&#x2192;</a>
          </div>"""

def faq_item(q, a):
    return f"""\
        <details class="faq-item">
          <summary>{q}</summary>
          <p style="padding:0 0 20px;font-size:.9rem;color:var(--text);line-height:1.75;">{a}</p>
        </details>"""

def nearby_link(slug, current_slug):
    if slug == current_slug:
        return ""
    name = CITY_NAMES.get(slug, slug.replace("-", " ").title())
    return f'<a href="painters-{slug}.html" class="city-nearby-link">Painters in {name} &nbsp;&#x2192;</a>'

def schema_json(city):
    return f"""\
    {{
      "@context": "https://schema.org",
      "@type": ["LocalBusiness", "ProfessionalService"],
      "name": "Cornerstone Painting",
      "@id": "https://cornerstonepainting.ca/painters-{city['slug']}.html",
      "url": "https://cornerstonepainting.ca",
      "telephone": "+14372423829",
      "email": "hello@cornerstonepainting.ca",
      "image": "https://cornerstonepainting.ca/logo.webp",
      "priceRange": "$$",
      "description": "{city['meta']}",
      "areaServed": {{"@type": "City", "name": "{city['name']}", "containedInPlace": {{"@type": "AdministrativeArea", "name": "Ontario, Canada"}}}},
      "aggregateRating": {{"@type": "AggregateRating", "ratingValue": "5.0", "reviewCount": "47", "bestRating": "5"}},
      "hasOfferCatalog": {{
        "@type": "OfferCatalog",
        "name": "Painting Services in {city['name']}",
        "itemListElement": [
          {{"@type": "Offer", "itemOffered": {{"@type": "Service", "name": "Interior Painting"}}}},
          {{"@type": "Offer", "itemOffered": {{"@type": "Service", "name": "Exterior Painting"}}}},
          {{"@type": "Offer", "itemOffered": {{"@type": "Service", "name": "Cabinet Painting"}}}}
        ]
      }}
    }}"""

def generate_page(city):
    nearby_links = "\n        ".join(
        nearby_link(s, city["slug"]) for s in city["nearby"]
    )
    faqs_html = "\n".join(faq_item(q, a) for q, a in city["faqs"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <link rel="icon" type="image/x-icon" href="favicon.ico" />
  <link rel="icon" type="image/png" sizes="32x32" href="favicon.png" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="{city['meta']}" />
  <title>{city['title']}</title>
  <link rel="canonical" href="https://cornerstonepainting.ca/painters-{city['slug']}.html" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,800;1,700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="styles.css?v=20" />
  <script type="application/ld+json">
{schema_json(city)}
  </script>
</head>
<body>

{NAV}

{FLOAT_CTA}

  <!-- City Hero -->
  <section class="city-hero-section">
    <div class="city-hero-inner">
      <span class="city-hero-eyebrow">{city['region']}</span>
      <h1>{city['h1']}</h1>
      <p class="city-hero-sub">{city['hero_sub']}</p>
      <div class="city-hero-actions">
        <a href="index.html#contact" class="btn btn-accent">Get a Free Estimate &nbsp;&#x2192;</a>
        <a href="tel:+14372423829" class="btn btn-outline-white">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07A19.5 19.5 0 0 1 4.69 12a19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 3.6 1.27h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L7.91 8.91a16 16 0 0 0 6 6l.96-.96a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7a2 2 0 0 1 1.72 2.02z"/></svg>
          437-242-3829
        </a>
      </div>
    </div>
  </section>

  <!-- Local intro -->
  <section class="city-intro-section">
    <div class="city-intro-inner">
      <div class="city-intro-text">
        <span class="city-section-label">About Our Work in {city['name']}</span>
        <h2>{city['intro_h2']}</h2>
        <p>{city['intro_p1']}</p>
        <p>{city['intro_p2']}</p>
        <a href="index.html#contact" class="btn btn-accent" style="margin-top:28px;display:inline-flex">Get a Free Written Estimate &nbsp;&#x2192;</a>
      </div>
      <div class="city-stats">
        <div class="city-stat">
          <strong>15+</strong>
          <span>Years Serving the GTA</span>
        </div>
        <div class="city-stat">
          <strong>500+</strong>
          <span>Projects Completed</span>
        </div>
        <div class="city-stat">
          <strong>5.0 &#x2605;</strong>
          <span>Google Rating</span>
        </div>
        <div class="city-stat">
          <strong>12h</strong>
          <span>Estimate Turnaround</span>
        </div>
      </div>
    </div>
  </section>

  <!-- Services -->
  <section class="city-services-section">
    <div class="city-services-inner">
      <div class="city-section-hd">
        <span class="city-section-label">What We Offer</span>
        <h2>Our Services in {city['name']}</h2>
        <p>Professional painting services for homeowners and businesses throughout {city['name']}.</p>
      </div>
      <div class="city-services-grid">
{service_card("Interior Painting", city['svc_interior'], "interior")}
{service_card("Exterior Painting", city['svc_exterior'], "exterior")}
{service_card("Cabinet Painting",  city['svc_cabinet'],  "cabinet")}
      </div>
    </div>
  </section>

  <!-- FAQ -->
  <section class="faq-section">
    <div class="faq-inner">
      <h2 class="faq-headline">Common Questions<br><em>About Painting in {city['name']}</em></h2>
      <div class="faq-list">
{faqs_html}
      </div>
      <div style="margin-top:48px;text-align:center;">
        <a href="index.html#contact" class="btn btn-accent">Get a Free Written Estimate &nbsp;&#x2192;</a>
      </div>
    </div>
  </section>

  <!-- Nearby areas -->
  <section class="city-nearby-section">
    <div class="city-nearby-inner">
      <span class="city-section-label">Also Serving</span>
      <h2 style="margin-bottom:8px;">Nearby Service Areas</h2>
      <p style="font-size:.9rem;color:var(--muted);margin-bottom:28px;">We cover all of {city['name']} and the surrounding communities.</p>
      <div class="city-nearby-grid">
        {nearby_links}
        <a href="areas.html" class="city-nearby-link">View All Service Areas &nbsp;&#x2192;</a>
      </div>
    </div>
  </section>

  <!-- CTA -->
  <section class="cta-band" id="contact">
    <div class="section-inner">
      <div class="cta-inner">
        <div>
          <h2>Ready to Get Started in {city['name']}?</h2>
          <p>Free written estimate within 12 hours. No obligation, no pressure.</p>
        </div>
        <div class="cta-actions">
          <a href="tel:+14372423829" class="btn btn-dark">Call 437-242-3829</a>
          <a href="mailto:hello@cornerstonepainting.ca" class="btn btn-outline-white">Send an Email</a>
        </div>
      </div>
    </div>
  </section>

{FOOTER}

{ESTIMATE_DRAWER}

</body>
</html>"""

# ── Write files ────────────────────────────────────────────────────────────────

for city in CITIES:
    filename = f"painters-{city['slug']}.html"
    path = os.path.join(ROOT, filename)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(generate_page(city))
    print(f"  Created: {filename}")

print(f"\nDone. {len(CITIES)} city pages generated.")
