import json, os, html
import pathlib; ROOT = str(pathlib.Path(__file__).resolve().parent.parent / "work")
WA = "https://wa.me/2349069288459?text="
from urllib.parse import quote

def page(c):
    facts = "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c["facts"])
    issues = "".join(f'<li><b>{b}</b> {t}</li>' for b, t in c["problems"])
    steps = "".join(f'<article><h3>{h}</h3><p>{p}</p></article>' for h, p in c["steps"])
    result = f'''
    <section class="cs-section wrap">
      <div class="cs-result"><p class="eyebrow">The result</p><h2>{c["result_title"]}</h2><p>{c["result"]}</p></div>
    </section>''' if c.get("result") else ""
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": c["h1_seo"], "description": c["meta"],
                     "author": {"@type": "Person", "name": "Clinton Nnoshiri"}, "datePublished": "2026-12-28",
                     "about": {"@type": "LocalBusiness", "name": c["client"], "address": {"@type": "PostalAddress", "addressLocality": c["city"], "addressCountry": c["country"]}}}, indent=2)
    wa = WA + quote(f"Hi Clinton, I saw your {c['wa_topic']} case study and I'd like to talk about my website.")
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{c["title"]}</title>
  <meta name="description" content="{html.escape(c["meta"])}" />
  <meta property="og:title" content="{html.escape(c["og_title"])}" />
  <meta property="og:description" content="{html.escape(c["og_desc"])}" />
  <meta property="og:type" content="article" />
  <meta property="og:image" content="/assets/clinton-team-cloud.jpg?v=4" />
  <meta name="theme-color" content="#0F2231" />
  <link rel="icon" href="/assets/favicon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&family=Hanken+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="/styles.css" />
  <script type="application/ld+json">
{ld}
  </script>
</head>
<body class="cs-page">
  <header class="nav scrolled">
    <a href="/" class="brand"><img src="/assets/mark.png" alt="" width="44" height="30" /><span>Clinton<b>.</b></span></a>
    <nav class="nav-links" id="navLinks">
      <a href="/#work">Work</a><a href="/#services">Services</a><a href="/#pricing">Pricing</a><a href="/#about">About</a>
      <a href="/#contact" class="btn btn-sm">Hire me</a>
    </nav>
    <button class="burger" id="burger" aria-label="Open menu"><span></span><span></span></button>
  </header>

  <main>
    <section class="cs-hero">
      <div class="wrap">
        <a href="/#work" class="cs-back">Back to all work</a>
        <p class="eyebrow">{c["eyebrow"]}</p>
        <h1>{c["h1"]}</h1>
        <p class="cs-lead">{c["lead"]}</p>
        <dl class="cs-facts">{facts}</dl>
        <div class="cta-row"><a href="{c["url"]}" target="_blank" rel="noopener" class="btn">Visit the live site</a></div>
      </div>
    </section>

    <section class="cs-compare cs-single wrap" aria-label="The finished website">
      <figure class="cs-shot">
        <figcaption><span class="cs-badge after">Live site</span> {c["host"]}</figcaption>
        <div class="cs-frame"><img data-shot="{c["url"]}" alt="The {c["client"]} homepage" /></div>
      </figure>
    </section>

    <section class="cs-section wrap">
      <div class="cs-cols">
        <div><h2>{c["problem_title"]}</h2><p>{c["problem"]}</p></div>
        <ul class="cs-list cs-issues">{issues}</ul>
      </div>
    </section>

    <section class="cs-section wrap">
      <h2>{c["did_title"]}</h2>
      <p class="cs-intro">{c["did_intro"]}</p>
      <div class="cs-steps">{steps}</div>
    </section>
{result}
    <section class="cs-section wrap cs-mobile">
      <div class="cs-cols">
        <div><h2>{c["mobile_title"]}</h2><p>{c["mobile"]}</p></div>
        <div class="cs-phone"><img data-shot="{c["url"]}" data-mobile alt="The {c["client"]} website on a phone" /></div>
      </div>
    </section>

    <section class="cs-section wrap">
      <div class="cs-cta">
        <div><h2>{c["cta_title"]}</h2><p>{c["cta"]}</p></div>
        <div class="cta-row">
          <a href="https://calendly.com/nnoshiriclinton10/30min" target="_blank" rel="noopener" class="btn">Book a free call</a>
          <a href="{wa}" target="_blank" rel="noopener" class="btn btn-ghost">Message me on WhatsApp</a>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer cs-footer">
    <div class="wrap ft-bottom">
      <p>© <span id="year">2026</span> Clinton Nnoshiri · WordPress & Elementor developer</p>
      <a href="/" class="to-top" aria-label="Back to the homepage">↑</a>
    </div>
  </footer>

  <script>
    const burger = document.getElementById("burger"), links = document.getElementById("navLinks");
    burger.addEventListener("click", () => {{ burger.classList.toggle("open"); links.classList.toggle("open"); }});
    document.getElementById("year").textContent = new Date().getFullYear();
    document.querySelectorAll("img[data-shot]").forEach(img => {{
      const src = "/api/shot?u=" + encodeURIComponent(img.dataset.shot) + (img.hasAttribute("data-mobile") ? "&m=1" : "&w=1280&h=960");
      let tries = 0;
      (function load() {{
        fetch(src).then(r => r.status === 200 ? r.blob() : Promise.reject())
          .then(b => {{ img.src = URL.createObjectURL(b); img.closest(".cs-frame, .cs-phone").classList.add("loaded"); }})
          .catch(() => {{ if (++tries < 12) setTimeout(load, 5000); }});
      }})();
    }});
  </script>
</body>
</html>
'''

cases = {
"cleaning-company-website-london": dict(
  title="Cleaning Company Website Redesign & Local SEO, London | Case Study | Clinton Nnoshiri",
  meta="How I redesigned the website for Unite Clean, a home and office cleaning company in South London, and set up local SEO so more nearby customers find and book them.",
  og_title="Cleaning Company Website & Local SEO, London | Case Study",
  og_desc="A clearer website and local SEO for a South London cleaning company that wasn't getting enough bookings.",
  h1_seo="Cleaning Company Website Redesign & Local SEO in London",
  eyebrow="Case study · Redesign and local SEO",
  h1="Turning a cleaning company’s website into a booking machine",
  lead="Unite Clean is a home and small-office cleaning company covering South-East and South-West London. They had a website, but it wasn’t bringing in many bookings. I redesigned it to make booking simple and set up local SEO so people searching for cleaners nearby can find them.",
  facts=[("Client","Unite Clean"),("Location","South London, UK"),("What I did","Website redesign, local SEO"),("Result","More enquiries than before")],
  client="Unite Clean", city="London", country="GB", url="https://uniteclean.co.uk/", host="uniteclean.co.uk",
  problem_title="The problem",
  problem="Cleaning is a crowded, local market. When someone in Lewisham or Wandsworth searches for a cleaner, they compare a few websites in seconds and book whoever looks trustworthy and makes it easy. Unite Clean was losing those moments.",
  problems=[("Not enough bookings.","Visitors were arriving, but too few of them turned into enquiries."),
            ("Hard to compare.","Services and prices weren’t laid out in a way that let people decide quickly."),
            ("Weak local visibility.","The site wasn’t set up to show up for local searches in the areas they actually cover.")],
  did_title="What I did",
  did_intro="I rebuilt the site around how people actually choose a cleaner: what you offer, where you cover, what it costs and how to book.",
  steps=[("Made booking the obvious next step","A clear Book Now button and a quick-call phone number sit at the top of the homepage, so a ready customer never has to hunt for how to get in touch."),
         ("Laid out every service clearly","Regular cleaning, one-off cleans, deep cleaning and end-of-tenancy/Airbnb cleaning each have their own section and their own page."),
         ("Put prices up front","Simple hourly pricing cards for regular and one-off cleaning, with a link to the full pricing page, so customers know what to expect before they call."),
         ("Built trust","Vetted, insured and trained cleaners, flexible scheduling and client reviews, all shown on the homepage where people decide."),
         ("Set up local SEO","Page titles, descriptions and content written around London cleaning searches and the South-East and South-West London areas they serve, with Google tools connected to track it."),
         ("Kept it easy to grow","Built so new services, like the upcoming carpet and upholstery cleaning, can be added without a redesign.")],
  result_title="More enquiries",
  result="Before the redesign, Unite Clean wasn’t getting many bookings through their website. Since the new site and local SEO went live, they’ve been getting noticeably more enquiries.",
  mobile_title="Easy to book from a phone",
  mobile="Most people look for a cleaner on their phone. On mobile, the booking button and phone number stay easy to reach, and services and prices are quick to scan.",
  cta_title="Run a cleaning or home-service business?",
  cta="I can do the same for you: a website that makes booking easy and local SEO that helps nearby customers find you.",
  wa_topic="cleaning company"),
"painting-contractor-san-francisco": dict(
  title="Painting Contractor Website, San Francisco | Case Study | Clinton Nnoshiri",
  meta="How I built the website for Sean Daly Painting, a licensed painting contractor in San Francisco: services, Bay Area service areas, before-and-after projects, Google reviews and free-quote requests.",
  og_title="Painting Contractor Website, San Francisco | Case Study",
  og_desc="A WordPress and Elementor website for a licensed San Francisco painting contractor, built to win local quotes.",
  h1_seo="Painting Contractor Website in San Francisco",
  eyebrow="Case study · Website build",
  h1="A painting contractor website built to win local quotes",
  lead="Sean Daly Painting is a licensed painting contractor working on homes and businesses across the San Francisco Bay Area since 2004. I built their website in WordPress and Elementor to show the quality of their work and make it easy for local homeowners to ask for a free quote.",
  facts=[("Client","Sean Daly Painting Inc"),("Location","San Francisco, CA, USA"),("What I did","WordPress & Elementor website build"),("Built with","WordPress, Elementor")],
  client="Sean Daly Painting Inc", city="San Francisco", country="US", url="https://seandalypaintingsf.com/", host="seandalypaintingsf.com",
  problem_title="The brief",
  problem="Homeowners in San Francisco are careful about who they let paint their homes, especially older Victorian properties. The website had to prove three things quickly: this team is licensed and experienced, their work looks great, and getting a quote is easy.",
  problems=[("Show credibility fast.","Licensing, years of experience and real reviews needed to be visible straight away."),
            ("Show the work.","Painting is visual, so projects and before-and-after results had to be front and centre."),
            ("Win local searches.","The site needed to speak to San Francisco neighbourhoods and nearby Bay Area cities.")],
  did_title="What I built",
  did_intro="A clean, professional Elementor site that leads with trust and makes the next step obvious on every page.",
  steps=[("A hero that converts","A clear headline, a Book Appointment button and a click-to-call number, with the founder, his licence number and working hours right beside it."),
         ("Trust on every scroll","CSLB licence, 20+ years’ experience, local team and a “since 2004” story, plus live Google reviews pulled onto the page."),
         ("Services and preparation explained","Interior, exterior and commercial painting, plus the surface preparation behind a lasting finish: drywall repair, caulking, pressure washing and priming."),
         ("Before-and-after projects","A before-and-after section and an image gallery let the work speak for itself."),
         ("Local service areas","Content for San Francisco neighbourhoods like Pacific Heights, Noe Valley and the Mission, and service-area links for San Mateo, Oakland, Marin County, the East Bay and more."),
         ("A clear process and FAQ","A five-step painting process and answers to the questions homeowners ask before hiring, from licensing to paint brands and timelines.")],
  result=None,
  mobile_title="Built for homeowners on their phones",
  mobile="Most quote requests start on a phone. The booking and call buttons stay easy to reach, and the reviews and project photos look sharp on small screens.",
  cta_title="Run a painting or contracting business?",
  cta="I can build you a website that shows off your work, builds trust fast and brings in quote requests from your area.",
  wa_topic="painting contractor"),
}
for slug, c in cases.items():
    os.makedirs(f"{ROOT}/{slug}", exist_ok=True)
    open(f"{ROOT}/{slug}/index.html", "w").write(page(c))
    print("wrote", slug)
