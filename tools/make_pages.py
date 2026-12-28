import re, os, html
import pathlib; R = str(pathlib.Path(__file__).resolve().parent.parent)
src = open(f"{R}/index.html").read()
lines = src.split("\n")
def between(a, b):
    i = src.index(a); j = src.index(b, i + len(a)); return src[i:j]
head = src[:src.index("</head>")]
top = src[src.index("<body>"):src.index("  <main id=\"top\">")]
sec = {}
marks = ["<!-- STATS -->","<!-- WORK -->","<!-- PROBLEMS -->","<!-- SERVICES -->","<!-- INDUSTRIES -->","<!-- PRICING -->","<!-- ABOUT -->","<!-- REVIEWS -->","<!-- CONTACT -->"]
for k, m in enumerate(marks):
    a = src.index("    " + m)
    b = src.index("    " + marks[k+1]) if k + 1 < len(marks) else src.index("  </main>")
    sec[m.strip("<!- >").strip()] = src[a:b]
footer = src[src.index("  <footer class=\"site-footer\">"):src.index("  </footer>") + len("  </footer>")]
scripts = '  <script src="/main.js"></script>\n  <script src="/widgets.js"></script>\n</body>\n</html>\n'

LINKMAP = {"#contact":"/contact/","#work":"/work/","#pricing":"/pricing/","#services":"/services/","#about":"/about/",
           "#marketing":"/services/#marketing","#industries":"/services/#industries","#reviews":"/about/#reviews","#top":"/","#offer":"/pricing/"}
def relink(s, keep=()):
    for a, b in LINKMAP.items():
        if a in keep: continue
        s = s.replace(f'href="{a}"', f'href="{b}"')
    return s

NAV_OLD = re.search(r'<nav class="nav-links" id="navLinks">.*?</nav>', top, re.S).group(0)
def nav(active):
    items = [("/work/","Work"),("/services/","Services"),("/pricing/","Pricing"),("/about/","About"),("/about/#reviews","Reviews")]
    a = "".join(f'\n      <a href="{h}"{" aria-current=\"page\"" if active==t else ""}>{t}</a>' for h, t in items)
    return f'<nav class="nav-links" id="navLinks">{a}\n      <a href="/contact/" class="btn btn-sm magnetic">Hire me</a>\n    </nav>'

def page_head(title, desc):
    h = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", head)
    h = re.sub(r'<meta name="description" content="[^"]*" />', f'<meta name="description" content="{html.escape(desc)}" />', h)
    h = re.sub(r'<meta property="og:title" content="[^"]*" />', f'<meta property="og:title" content="{html.escape(title)}" />', h)
    h = re.sub(r'<meta property="og:description" content="[^"]*" />', f'<meta property="og:description" content="{html.escape(desc)}" />', h)
    return h + "</head>\n"

def hero(eyebrow, h1, lead):
    return f'''    <section class="page-hero">
      <div class="wrap">
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
      </div>
    </section>
'''
CTA = '''    <section class="wrap page-cta">
      <div class="cs-cta">
        <div><h2>Ready to talk about your website?</h2><p>Tell me what you need, or book a free 30-minute call and we’ll work out the quickest wins together.</p></div>
        <div class="cta-row">
          <a href="/contact/" class="btn">Start a project</a>
          <a href="/contact/" class="btn btn-ghost" data-calendly>Book a free call</a>
        </div>
      </div>
    </section>
'''
CASES = '''    <section class="wrap cases" id="case-studies">
      <div class="section-head reveal">
        <p class="eyebrow">Case studies</p>
        <h2>How I solved real problems for real businesses</h2>
      </div>
      <div class="case-grid">
        <a class="case-card reveal" href="/work/garage-door-repair-minnesota/"><span>Garage door repair · Rogers, MN</span><h3>A garage door repair website that makes the phone ring</h3><p>Redesign, service and town pages, clear pricing and Google Business Profile.</p><b>Read the case study</b></a>
        <a class="case-card reveal" href="/work/cleaning-company-website-london/"><span>Cleaning company · London</span><h3>Turning a cleaning company’s website into a booking machine</h3><p>Redesign and local SEO that brought noticeably more enquiries.</p><b>Read the case study</b></a>
        <a class="case-card reveal" href="/work/painting-contractor-san-francisco/"><span>Painting contractor · San Francisco</span><h3>A painting contractor website built to win local quotes</h3><p>WordPress and Elementor build with reviews, projects and service areas.</p><b>Read the case study</b></a>
      </div>
    </section>
'''
def strip_head(s):  # drop a section's own heading block (the page hero replaces it)
    return re.sub(r'\s*<div class="section-head reveal">.*?</div>\n', "\n", s, count=1, flags=re.S)

PAGES = {
 "work": dict(title="Work — WordPress Websites I’ve Built | Clinton Nnoshiri", active="Work",
   desc="Selected WordPress and Elementor websites I’ve built and redesigned for businesses in the UK, US, Canada and Australia, with case studies.",
   hero=("Selected work","Websites I’ve built for real businesses","Live sites for trades, clinics, cleaners, salons, stores and more. Click any project to open it, or read the case studies to see how I solved each client’s problem."),
   body=lambda: strip_head(sec["WORK"]) + CASES + sec["STATS"]),
 "services": dict(title="WordPress Website Services & Digital Marketing | Clinton Nnoshiri", active="Services",
   desc="WordPress design and development, landing pages, Elementor builds, WooCommerce, redesigns, fixes, migrations, speed, security, SEO and digital marketing.",
   hero=("Services","Everything your website needs, from build to growth","New WordPress sites, redesigns, fixes and ongoing care, plus the marketing that brings customers to your door."),
   body=lambda: strip_head(sec["SERVICES"]) + sec["PROBLEMS"] + sec["INDUSTRIES"]),
 "pricing": dict(title="Website Pricing — Landing Pages, Business Websites & Care Plans | Clinton Nnoshiri", active="Pricing",
   desc="Simple, upfront website pricing: landing pages, business websites, e-commerce builds and a monthly website care plan. Fixed-scope quote before any work.",
   hero=("Pricing","Simple packages. No surprises.","Prices are starting points. Every project gets a fixed-scope quote before any work begins, and you can pay in milestones."),
   body=lambda: strip_head(sec["PRICING"])),
 "about": dict(title="About Clinton Nnoshiri — WordPress & Elementor Developer", active="About",
   desc="I’m Clinton Nnoshiri, a WordPress and Elementor developer working remotely with businesses in 7 countries. Read client reviews and how I work.",
   hero=("About me","Hi, I’m Clinton","A WordPress developer who builds websites that look great, load fast and bring in customers, for businesses in the UK, US, Canada, Australia and beyond."),
   body=lambda: sec["ABOUT"] + sec["STATS"] + sec["REVIEWS"]),
 "contact": dict(title="Contact Clinton Nnoshiri — Start a Website Project or Book a Call", active="",
   desc="Send a project brief, book a free 30-minute call, or message me on WhatsApp. I usually reply within a few hours.",
   hero=("Contact","Let’s talk about your website","Fill in the form, book a free call, or message me directly. I usually reply within a few hours."),
   body=lambda: sec["CONTACT"]),
}
for slug, p in PAGES.items():
    t = top.replace(NAV_OLD, nav(p["active"])).replace('<a href="#top" class="brand">', '<a href="/" class="brand">')
    body = relink(p["body"](), keep=("#contact",) if slug == "contact" else ())
    if slug == "about": body = relink(body)  # about's own CTA goes to /contact/
    out = page_head(p["title"], p["desc"]) + t + '  <main id="top" class="subpage">\n' + hero(*p["hero"]) + body + (CTA if slug != "contact" else "") + "  </main>\n\n" + relink(footer) + "\n\n" + scripts
    os.makedirs(f"{R}/{slug}", exist_ok=True)
    open(f"{R}/{slug}/index.html", "w").write(out)
    print("wrote /%s/" % slug, len(out))

# homepage: nav + footer point at the new pages
home = src.replace(NAV_OLD, nav(""))
home = home.replace(footer, relink(footer))
open(f"{R}/index.html", "w").write(home)
print("homepage nav/footer updated")
