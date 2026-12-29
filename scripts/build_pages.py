"""Generate the wedding site's subpages.

usage: python3 scripts/build_pages.py   (writes into the repo root)
Edit page content here, then re-run; the home page (index.html) is hand-written.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)

NAV = [
    ("about", "About Us", "/about-us/"),
    ("schedule", "Schedule", "/schedule-of-events/"),
    ("people", "Our People", "/our-people/"),
    ("stay", "Stay &amp; Play", "/stay-and-play/"),
    ("wear", "What to Wear", "/what-to-wear/"),
    ("registry", "Registry", "/registry/"),
    ("faq", "FAQ", "/faq/"),
    ("contact", "Contact", "/contact/"),
]

LINKS = [
    ("stay", "✈️", "Where to Stay &amp; What to Do", "Room block, travel tips &amp; our San Diego favorites", "/stay-and-play/", True),
    ("home", "💍", "Home", "Back to the main page", "/", False),
    ("schedule", "🗓️", "Schedule of Events", "What’s happening and when", "/schedule-of-events/", False),
    ("about", "💑", "About Us", "Our story", "/about-us/", False),
    ("people", "👯", "Our People", "Meet the wedding party", "/our-people/", False),
    ("wear", "👗", "What to Wear", "Dress code &amp; attire", "/what-to-wear/", False),
    ("registry", "🎁", "Registry", "Home, honeymoon &amp; charity gifts", "/registry/", False),
    ("faq", "🙋🏻‍♀️", "FAQ", "Answers to common questions", "/faq/", False),
    ("contact", "✉️", "Contact", "Get in touch with us", "/contact/", False),
]


def nav(active):
    items = []
    for key, label, href in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'        <li><a href="{href}"{cur}>{label}</a></li>')
    return f"""  <nav class="site-nav" aria-label="Main">
    <div class="nav-inner">
      <a class="brand" href="/">R &amp; J • 10.16.27</a>
      <button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav-links">
        <span></span>
      </button>
      <ul class="nav-links" id="nav-links">
{chr(10).join(items)}
      </ul>
    </div>
  </nav>"""


def quick_links(active):
    cards = []
    for key, emoji, title, desc, href, featured in LINKS:
        if key == active:
            continue
        cls = "link-card featured" if featured else "link-card"
        cards.append(f"""        <a class="{cls}" href="{href}">
          <span class="link-emoji" aria-hidden="true">{emoji}</span>
          <span class="link-text"><span class="link-title">{title}</span><span class="link-desc">{desc}</span></span>
          <span class="link-arrow" aria-hidden="true">→</span>
        </a>""")
    return f"""    <section class="more-links" aria-labelledby="links-heading">
      <div class="section-head">
        <div class="section-kicker">Everything You Need</div>
        <h2 id="links-heading">Quick Links</h2>
      </div>
      <div class="links-grid">
{chr(10).join(cards)}
      </div>
    </section>"""


SCRIPT = """  <script>
    const toggle = document.querySelector(".nav-toggle");
    const links = document.getElementById("nav-links");
    toggle.addEventListener("click", () => {
      const open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
  </script>"""


def page(slug, active, title, description, cover, emoji, heading, lede, body, wide=False,
         head_extra="", script_extra="", cover_pos="center", body_class=""):
    lede_html = f'\n      <p class="lede">{lede}</p>' if lede else ""
    emoji_html = f'\n      <div class="page-emoji" aria-hidden="true">{emoji}</div>' if emoji else ""
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <meta name="theme-color" content="#071226" />
  <title>{title} — Rachael &amp; Jesse • October 16, 2027</title>
  <meta name="description" content="{description}" />
  <link rel="icon" href="/favicon.ico" sizes="32x32" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="stylesheet" href="/assets/site.css" />{head_extra}
</head>
<body>
{nav(active)}

  <header class="page-hero" style="background-image: url('{cover if cover.startswith("/") else "/images/covers/" + cover}'); background-position: {cover_pos}">{emoji_html}
      <span class="tag">Rachael &amp; Jesse • 10.16.27</span>
      <h1>{heading}</h1>{lede_html}
  </header>

  <main class="container">
    <div class="page-body{' wide' if wide else ''}{' ' + body_class if body_class else ''}">
{body}
    </div>

{quick_links(active)}
  </main>

  <footer>
    We can’t wait to celebrate with you in San Diego on <strong>Saturday, October 16, 2027</strong>!
    <span class="built-by">Built by JNG</span>
  </footer>

{SCRIPT}{script_extra}
</body>
</html>
"""
    out = os.path.join(SITE, slug, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(html)
    print("wrote", out)


def redirect(path, target):
    """Old Notion URL -> new page. GitHub Pages serves /foo from foo.html."""
    out = os.path.join(SITE, path + ".html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Redirecting…</title>
  <link rel="icon" href="/favicon.ico" sizes="32x32" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="canonical" href="{target}" />
  <meta http-equiv="refresh" content="0; url={target}" />
  <script>location.replace("{target}" + location.hash);</script>
</head>
<body style="background:#071226;color:#f4f6fa;font-family:sans-serif;padding:40px;text-align:center">
  <p>This page has moved. <a style="color:#00b8c4" href="{target}">Continue →</a></p>
</body>
</html>
""")
    print("redirect", out, "->", target)


# ---------------------------------------------------------------- About Us
page(
    "about-us", "about", "About Us",
    "How Rachael & Jesse met, got engaged in Amsterdam, and chose San Diego.",
    "about.jpg", "💑", "About Us", None,
    """      <div class="stack">
        <div class="facts">
          <div class="fact"><div class="fact-emoji" aria-hidden="true">📱</div><span class="fact-label">First Date</span><span class="fact-value">December 27, 2015</span></div>
          <div class="fact"><div class="fact-emoji" aria-hidden="true">❤️</div><span class="fact-label">Made It Official</span><span class="fact-value">January 12, 2016</span></div>
          <div class="fact"><div class="fact-emoji" aria-hidden="true">💍</div><span class="fact-label">Engaged</span><span class="fact-value">November 10, 2025 • Amsterdam</span></div>
          <div class="fact"><div class="fact-emoji" aria-hidden="true">🌊</div><span class="fact-label">Married</span><span class="fact-value">October 16, 2027 • San Diego</span></div>
        </div>

        <div class="card prose">
          <h2>How it started</h2>
          <p>We met on JSwipe, a free dating app (so take that, JDate), and had our first date on December 27, 2015. We made things official on January 12, 2016, and moved in together in 2017. Since then, we’ve lived in Oakland, San Francisco (shout-out to Hayes Valley), and now Piedmont, California, with our adorable pets: Chai, our 3-year-old half-Doberman rescue, and William, our 11-year-old tabby rescue.</p>
          <p>Our treasured things to do together are seeing our favorite bands/artists live in person, long walks with Chai, annoying our cat William, dipping our toes in the sand, cheering on the Oregon Ducks/Virginia Tech Hokies, and hitting up bars and restaurants all over Oakland/San Francisco.</p>
        </div>

        <div class="card prose">
          <h2>The proposal</h2>
          <p>We got engaged on November 10, 2025, in the dynamic, amazing city of Amsterdam. Rachael was in Dublin, Ireland, for work in late October and early November 2025, so we thought it was the perfect opportunity to get engaged in a city Jesse loved and Rachael knew she would love, too. Amsterdam is one of the coolest cities on the planet, and we had our engagement photos taken there.</p>
          <div class="photo-grid" style="margin-top: 18px">
            <figure><img src="/images/photo-1.jpg" alt="Rachael and Jesse walking hand in hand along an Amsterdam canal" loading="lazy" width="1024" height="1538" /></figure>
            <figure><img src="/images/photo-2.jpg" alt="Jesse hugging Rachael from behind on an Amsterdam street" loading="lazy" width="1024" height="1536" /></figure>
          </div>
        </div>

        <div class="card prose">
          <h2>Why San Diego</h2>
          <p>Why we chose San Diego for our venue: we love the beach, the water, the sunshine, and the laid-back energy.</p>
          <div class="callout aqua" style="margin-top: 16px">
            We’re so excited and honored to celebrate with you in two ways: Welcome Drinks with a cultural mehndi night theme 🇮🇳 and, to round it out, a banger of a wedding party 💃🏽🕺🏽
          </div>
        </div>
      </div>""",
)

# ---------------------------------------------------------------- Schedule
page(
    "schedule-of-events", "schedule", "Schedule of Events",
    "The wedding weekend schedule: Welcome Party on Friday, October 15 and the wedding on Saturday, October 16, 2027.",
    "schedule.jpg", None, "Schedule of Events",
    "We can’t wait to raise a glass, hit the dance floor and party with you! 💃🏻🕺🏻",
    """      <div class="stack">
        <div class="card">
          <div class="event-meta">
            <span class="pill">Friday, October 15</span>
            <span class="pill aqua">Night Before</span>
          </div>
          <h2>Welcome Party 🍻</h2>
          <p style="color: var(--text-muted)">We are planning a Welcome Party the night before the wedding (Friday, October 15). We hope you can join us to set the stage for the big day.</p>
          <div class="btn-row" style="margin-top: 18px">
            <a class="btn" href="/welcome-drinks-mehndi-night/">Welcome Drinks (Mendhi Night) 🥻</a>
            <a class="btn btn-outline" href="/what-to-wear/">What to Wear</a>
          </div>
        </div>

        <div class="card">
          <div class="event-meta">
            <span class="pill">Saturday, October 16, 2027</span>
            <span class="pill aqua">Day Of</span>
          </div>
          <h2>Wedding 💍</h2>
          <p style="color: var(--text-muted)">The wedding will be on October 16, 2027. The venue is at the funky, fun <a class="inline-link" href="https://halfmooninn.com/" target="_blank" rel="noopener">Humphrey’s Half Moon Inn</a> 🛥️.</p>
          <p style="color: var(--text-muted); margin-top: 10px">We will be having a ✡️ Jewish ✡️ wedding to honor our shared background.</p>

          <h3>Schedule is as follows:</h3>
          <ol class="timeline">
            <li><span class="t-time">4:00pm</span><span class="t-text">Guest arrival begins at 4:00pm</span></li>
            <li><span class="t-time">4:30pm</span><span class="t-text">The ceremony will start at 4:30pm 🥰</span></li>
            <li><span class="t-time">5–6pm</span><span class="t-text">Cocktail hour will be from 5-6pm 🍸</span></li>
            <li><span class="t-time later">Then</span><span class="t-text">Dinner, toasts, dancin’ to follow 🥂🕺</span></li>
            <li><span class="t-time later">Late</span><span class="t-text">After party will be the cheeky ending to the evening 🪩 😎</span></li>
          </ol>

          <div class="btn-row" style="margin-top: 18px">
            <a class="btn" href="/stay-and-play/">Hotel &amp; Room Block</a>
            <a class="btn btn-outline" href="https://maps.google.com/?q=2303+Shelter+Island+Dr,+San+Diego,+CA+92106" target="_blank" rel="noopener">Google Maps</a>
          </div>
        </div>
      </div>""",
)

# ---------------------------------------------------------------- Mehndi night
OUTFITS_W = [
    ("lehenga-choli.jpg", "Lehenga Choli", "What Rachael will be wearing",
     "Vibrant multicolored, purple, or pastel-embroidered lehengas work well if you want a high-glam guest look."),
    ("sharara-gharara.jpg", "Sharara &amp; Gharara Sets", None,
     "Flowing pants paired with a short kurta or embroidered crop top are a top pick for mobility and festive charm (such as a green georgette sharara set)"),
    ("jacket-palazzo.jpg", "Jacket &amp; Palazzo Ensembles", None,
     "Open-front embroidered jackets paired with wide-leg palazzo pants or crop tops offer a modern, Indo-western twist."),
]
OUTFITS_M = [
    ("kurta-nehru.jpg", "Kurta Pajama &amp; Nehru Jacket", None,
     "A classic cotton-silk or georgette kurta in pastel or jewel tones, layered with a contrasting Nehru jacket or a lightweight dupatta."),
    ("sherwani.jpg", "Sherwani / Indo-Western Sets", None,
     "Slightly more formal embroidered or textured kurtas with churidar or dhoti pants."),
]


def outfit_cards(items):
    out = []
    for img, name, tag, desc in items:
        tag_html = f'<span class="pill aqua o-tag">{tag}</span>' if tag else ""
        alt = name.replace("&amp;", "and")
        out.append(f"""          <article class="outfit">
            <img src="/images/mehndi/{img}" alt="Example of a {alt} outfit" loading="lazy" />
            <div class="o-body">{tag_html}
              <div class="o-title">{name}</div>
              <p>{desc}</p>
            </div>
          </article>""")
    return "\n".join(out)


page(
    "welcome-drinks-mehndi-night", "schedule", "Welcome Drinks (Mendhi Night)",
    "Welcome Drinks with a Mendhi Night theme the night before the wedding, plus outfit ideas.",
    "mehndi.jpg", "🥻", "Welcome Drinks (Mendhi Night)",
    "Friday, October 15 • The night before the wedding",
    f"""      <div class="stack">
        <div class="card prose">
          <h2>What is Mendhi?</h2>
          <p>The theme of the night is Mendhi.</p>
          <p><span class="hl">Mehndi or mehendi</span> is a form of temporary skin decoration using a paste created with henna. In the West, mehndi is commonly known as henna tattoo, although it is not a permanent tattoo. Mehndi is a popular form of body art in South Asia and resembles similar traditions of henna as body art found in North Africa, East Africa and the Middle East. There are many different names for mehndi across the languages of South Asia.</p>
          <p>For those who are unaware and/or need a refresher - Rachael is super proud to be Indian. We want to honor that heritage with Welcome Drinks and Apps that are focused on Mendhi, a traditional Indian tradition where henna is offered and applied. Not required, but we will have a Henna station set up for those who are interested.</p>
          <div class="callout" style="margin-top: 16px"><em>We encourage you to dress in Indian Culture clothing - but it is no means mandatory. Suggestions are below of how you can strut your stuff, Mendhi style.</em></div>
        </div>
      </div>

      <div class="group-head"><h2>Suggestions on what to wear</h2></div>
      <h3 class="section-kicker" style="margin-bottom: 12px">Self-Identified Women Outfit Styles</h3>
      <div class="outfit-grid">
{outfit_cards(OUTFITS_W)}
      </div>

      <h3 class="section-kicker" style="margin: 28px 0 12px">Self-Identified Men’s Outfit Styles</h3>
      <div class="outfit-grid">
{outfit_cards(OUTFITS_M)}
      </div>

      <div class="card" style="margin-top: 28px">
        <h2>Key Tips for the Night</h2>
        <ul class="bullets">
          <li><strong>Prioritize Comfort:</strong> Opt for breathable fabrics like georgette, chinon silk, or light organza since you will be sitting for extended periods during henna application.</li>
          <li><strong>Accessory Check:</strong> Keep hand jewelry minimal or easy to slide off on the hand/arm getting painted first, and pair your look with comfortable footwear.</li>
        </ul>
        <div class="btn-row" style="margin-top: 18px; justify-content: flex-start">
          <a class="btn btn-outline" href="/schedule-of-events/">← Schedule of Events</a>
        </div>
      </div>""",
    wide=True,
)

# ---------------------------------------------------------------- Our People
def person(img, name, role, note=None, feature=False):
    note_html = f'<span class="p-note">{note}</span>' if note else ""
    cls = "person feature" if feature else "person"
    return f"""          <figure class="{cls}">
            <img src="/images/people/{img}" alt="{name}" loading="lazy" />
            <figcaption><span class="p-name">{name}</span><span class="p-role">{role}</span>{note_html}</figcaption>
          </figure>"""


BRIDE = [
    person("michele-mammen.jpg", "Michele Mammen", "Maid of Honor", "(will be Matron of honor by the Wedding)", True),
    person("sarah-rasmussen.jpg", "Sarah Rasmussen", "Matron of Honor", None, True),
    person("rachel-ginsberg.jpg", "Rachel Ginsberg", "Bridesmaid"),
    person("erin-peltier.jpg", "Erin Peltier", "Bridesmaid"),
    person("jessika-filler.jpg", "Jessika Filler", "Bridesmaid"),
    person("danielle-kaminski.jpg", "Danielle Kaminski", "Bridesmaid"),
    person("jessica-gross.jpg", "Jessica Gross", "Bridesmaid"),
]
GROOM = [
    person("alejandro-correa.jpg", "Alejandro Correa", "Best Man", None, True),
    person("dan-gorin.jpg", "Dan Gorin", "Groomsman"),
    person("adam-engel.jpg", "Adam Engel", "Groomsman"),
    person("danny-hollis.jpg", "Danny Hollis", "Groomsman"),
    person("stephen-homsey.jpg", "Stephen Homsey", "Groomsman"),
    person("tim-stefanou.jpg", "Tim Stefanou", "Groomsman"),
]

page(
    "our-people", "people", "Our People",
    "Meet the people (and pets) standing by Rachael & Jesse's side.",
    "our-people.jpg", "👥", "Our People",
    "We’re so grateful to have our people by our side on our special day.",
    f"""      <div class="group-head"><h2>Non-Humans</h2></div>
      <p class="group-sub">Honorary Bridesdog and Groomscat. Yes, we do love our pets <em>that</em> much.</p>
      <div class="person-grid">
{person("chai.jpg", "Chai", "Honorary Bridesdog", None, True)}
{person("william.jpg", "William", "Honorary Groomscat", None, True)}
      </div>

      <div class="group-head"><h2>Ring Keeper &amp; Ketubah Signer</h2></div>
      <div class="person-grid">
{person("jonathan-mammen.jpg", "Jonathan Mammen", "Ring Keeper &amp; Ketubah Signer", None, True)}
      </div>

      <div class="group-head"><h2>Bride</h2></div>
      <div class="person-grid">
{chr(10).join(BRIDE)}
      </div>

      <div class="group-head"><h2>Groom</h2></div>
      <div class="person-grid">
{chr(10).join(GROOM)}
      </div>""",
    wide=True,
)

# ---------------------------------------------------------------- What to Wear
page(
    "what-to-wear", "wear", "What to Wear",
    "Dress code for the Welcome Drinks (Mendhi Night) and the wedding.",
    "what-to-wear.jpg", "👗", "What to Wear", None,
    """      <div class="stack">
        <div class="card vibe">
          <div class="section-kicker">Overall vibe</div>
          <p class="vibe-quote">Swaggy, celebratory, and you.</p>
        </div>

        <div class="two-col">
          <div class="card">
            <div class="section-kicker">Friday, October 15</div>
            <h2>Welcome Drinks (Mendhi Night)</h2>
            <ul class="bullets">
              <li>Indian attire encouraged (not required)</li>
              <li>Henna available if you want it</li>
              <li>Martha sure always does know best - more info on a <a class="inline-link" href="https://www.marthastewart.com/7892206/traditional-mehndi-party" target="_blank" rel="noopener">Mendhi Night</a> &amp; our <a class="inline-link" href="/welcome-drinks-mehndi-night/">Mendhi Night</a></li>
            </ul>
          </div>

          <div class="card">
            <div class="section-kicker">Saturday, October 16</div>
            <h2>Wedding</h2>
            <ul class="bullets">
              <li>Although not mandatory, we encourage you to bring the heat.
                <ul class="bullets sub">
                  <li>This is not a Black Tie event but if you want to lean that way, go for it.</li>
                </ul>
              </li>
              <li>Main goal is for you to feel like a million bucks, because as a guest of ours, you already are.</li>
            </ul>
          </div>
        </div>
      </div>""",
)

# ---------------------------------------------------------------- FAQ
page(
    "faq", "faq", "FAQ",
    "Quick answers about attire, kids, plus ones, dietary restrictions and arrival time.",
    "faq.jpg", "🙋🏻‍♀️", "FAQ", "Quick answers",
    """      <div class="faq-list">
        <details class="faq-item" open>
          <summary>What should I wear?</summary>
          <div class="faq-answer">See: <a class="inline-link" href="/what-to-wear/">What to Wear</a>.</div>
        </details>
        <details class="faq-item">
          <summary>Will there be physical invitations? How do I RSVP?</summary>
          <div class="faq-answer">Yes! Physical invitations will be mailed out. RSVP collection is still TBD, and the details will be included on your invitation.</div>
        </details>
        <details class="faq-item">
          <summary>Are kids invited?</summary>
          <div class="faq-answer">Unless specified, no. Thanks for understanding.</div>
        </details>
        <details class="faq-item">
          <summary>Can I bring a plus one?</summary>
          <div class="faq-answer">Unless specified, no. A bit of a bold question.</div>
        </details>
        <details class="faq-item">
          <summary>Will there be food options for dietary restrictions?</summary>
          <div class="faq-answer">The invite will list the available options for you to select from. We’re aware of most/all dietary restrictions from the invite list, but please be explicit if you need or hoping for something specific.</div>
        </details>
        <details class="faq-item">
          <summary>What time should I arrive?</summary>
          <div class="faq-answer"><a class="inline-link" href="/schedule-of-events/">Schedule of Events</a></div>
        </details>
      </div>""",
)

# ---------------------------------------------------------------- Contact
page(
    "contact", "contact", "Contact",
    "Questions? Text or email Rachael & Jesse anytime.",
    "contact.jpg", "✉️", "Contact", "Questions? Text/email us anytime.",
    """      <div class="contact-grid">
        <div class="card contact-card">
          <div class="section-kicker">Bride</div>
          <h2>Rachael</h2>
          <p class="contact-line"><strong>Cell:</strong> (925) 683-8931</p>
          <p class="contact-line"><strong>Email:</strong> rachaelmammen@gmail.com</p>
          <div class="btn-row">
            <a class="btn" href="sms:+19256838931">Text Rachael</a>
            <a class="btn btn-outline" href="mailto:rachaelmammen@gmail.com">Email Rachael</a>
          </div>
        </div>
        <div class="card contact-card">
          <div class="section-kicker">Groom</div>
          <h2>Jesse</h2>
          <p class="contact-line"><strong>Cell:</strong> (571) 283-7120</p>
          <p class="contact-line"><strong>Email:</strong> jesse.gorin@gmail.com</p>
          <div class="btn-row">
            <a class="btn" href="sms:+15712837120">Text Jesse</a>
            <a class="btn btn-outline" href="mailto:jesse.gorin@gmail.com">Email Jesse</a>
          </div>
        </div>
      </div>""",
)

# ---------------------------------------------------------------- Stay & Play
# Map + place list live in assets/stay.js (PLACES array); styles in assets/stay.css.
LEAFLET_CSS = """
  <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="" />
  <link rel="stylesheet" href="/assets/stay.css" />"""
LEAFLET_JS = """
  <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>
  <script src="/assets/stay.js"></script>"""

page(
    "stay-and-play", "stay", "Stay &amp; Play",
    "Humphreys Half Moon Inn room block, San Diego travel tips, and Rachael & Jesse's favorite local food, drinks, beaches and things to do.",
    "/images/hero.jpg", "✈️", "Venue, Hotel &amp; Local Favorites",
    "Everything you need for our wedding weekend at Humphreys Half Moon Inn—from our room block discount and airport tips to our personal list of San Diego’s best burritos, burgers, beaches, and bayside spots.",
    """      <section class="venue-grid">
        <div class="card">
          <div class="section-kicker">Ceremony, Reception &amp; Room Block</div>
          <h2>Humphreys Half Moon Inn</h2>
          <div class="address-line">2303 Shelter Island Dr, San Diego, CA 92106 • (619) 224-3411</div>
          <p>
            All wedding festivities take place right on the water at Humphreys Half Moon Inn on Shelter Island.
            Guests are welcome to stay onsite with us—just book early, as the courtesy block closes once the hotel reaches 85% occupancy.
          </p>

          <div class="discount-banner">
            <strong>Mammen / Gorin Wedding Courtesy Discount</strong>
            <span>• <strong>15% Off</strong> Friday &amp; Saturday ("Best Flexible Rate")</span>
            <span>• <strong>25% Off</strong> Sunday – Thursday (honored 2 days pre &amp; post wedding, based on availability)</span>
            <span>• Valid on View Rooms &amp; Suites until the hotel reaches 85% occupancy. <em>Not available via the standard hotel website.</em></span>
          </div>

          <div class="btn-row">
            <a class="btn" href="https://tinyurl.com/yncr2z8m" target="_blank" rel="noopener">
              Book Room Block Online
            </a>
            <a class="btn btn-outline" href="tel:18005427400">
              Call (800) 542-7400 • Mention "Mammen/Gorin Wedding"
            </a>
            <a class="btn btn-outline" href="https://maps.google.com/?q=2303+Shelter+Island+Dr,+San+Diego,+CA+92106" target="_blank" rel="noopener">
              Google Maps
            </a>
          </div>
        </div>

        <div class="card">
          <div class="section-kicker">Good to Know</div>
          <h2>Hotel Policies &amp; Onsite Details</h2>
          <ul class="info-list">
            <li><strong>Check-In &amp; Check-Out:</strong> Check-in is at <strong>4:00 PM</strong>; check-out is at <strong>11:00 AM</strong>.</li>
            <li><strong>Parking Onsite:</strong> Dedicated parking is available right on the property. Overnight guest parking is <strong>$25 per vehicle/day</strong> (subject to change).</li>
            <li><strong>Humphreys Pass Fee:</strong> <strong>$20 daily fee</strong> covering high-speed Wi-Fi plus discounts on dining, entertainment, and marina activities.</li>
            <li><strong>Cancellation Policy:</strong> <strong>48-hour cancellation policy</strong> applies to room block reservations (minimum stay requirements may apply).</li>
          </ul>
        </div>
      </section>

      <!-- Travel & Airport Tips -->
      <section class="tips-grid">
        <div class="tip-box">
          <h3>✈️ Flying Into San Diego (SAN)</h3>
          <p>
            San Diego International Airport (SAN) is only <strong>3.5 miles (8–12 minutes)</strong> from Humphreys Half Moon Inn—an easy, inexpensive Uber/Lyft or taxi ride straight onto Shelter Island.
          </p>
        </div>
        <div class="tip-box">
          <h3>🚗 Driving &amp; Onsite Parking</h3>
          <p>
            Renting a car is great if you want to explore La Jolla, Torrey Pines, or North County. Plenty of parking is available onsite at Humphreys for both overnight and event guests.
          </p>
        </div>
        <div class="tip-box">
          <h3>☀️ Mid-October Weather</h3>
          <p>
            Expect sunny coastal afternoons in the low-to-mid 70s and breezy marina evenings dipping into the low 60s—bring a light jacket or wrap for after sunset.
          </p>
        </div>
        <div class="tip-box">
          <h3>🚶 Walkable Shelter Island</h3>
          <p>
            The 1.5-mile waterfront promenade outside the hotel connects marina views, shoreline parks, and classic bayfront restaurants within a short stroll.
          </p>
        </div>
      </section>

      <!-- Interactive Map & Curated Guide -->
      <section>
        <div class="guide-header">
          <div class="section-kicker">Rachael &amp; Jesse's Curated List</div>
          <h2>San Diego Food, Beaches &amp; Things to Do</h2>
          <p>
            Filter by category or click any pin on the map to see our personal favorites—from legendary California burritos and OB wings to coastal hikes and beaches.
          </p>
        </div>

        <div class="controls-bar">
          <div class="filter-group" id="category-filters">
            <button class="chip active" data-filter="all">All Spots</button>
            <button class="chip" data-filter="venue">Venue &amp; Hotel</button>
            <button class="chip" data-filter="food">Food &amp; Eats</button>
            <button class="chip" data-filter="drinks">Coffee &amp; Drinks</button>
            <button class="chip" data-filter="activities">Beaches &amp; Things to Do</button>
          </div>

          <div class="style-group" id="style-switcher">
            <span class="style-label">Map Style:</span>
            <button class="chip style-chip active" data-style="voyager">Voyager</button>
            <button class="chip style-chip" data-style="dark_all">Dark Matter</button>
            <button class="chip style-chip" data-style="light_all">Positron</button>
          </div>
        </div>

        <div class="map-wrapper">
          <div id="sd-map"></div>
        </div>

        <div class="places-grid" id="places-grid"></div>
      </section>""",
    wide=True, head_extra=LEAFLET_CSS, script_extra=LEAFLET_JS, cover_pos="center 60%", body_class="stay",
)

# ---------------------------------------------------------------- Registry
GIFTS = [
    ("✈️", "Roundtrip Flights", "Help get us across the Atlantic to kick off our Mediterranean honeymoon.",
     "https://buy.stripe.com/28EaEZfnp3TT8nB5Oob7y00", "Contribute to Flights"),
    ("🏨", "Boutique Hotel Stay", "Put a night toward a coastal hotel overlooking the Mediterranean Sea.",
     "https://buy.stripe.com/6oU5kFgrtdut47l2Ccb7y01", "Gift a Night’s Stay"),
    ("🍝", "Romantic Dinner &amp; Excursions", "Treat us to fresh seaside dining, local tours, or an afternoon boat excursion.",
     "https://buy.stripe.com/fZu00l1wzbmldHVa4Eb7y02", "Send a Treat"),
]
CHARITIES = [
    ("Rach’s Favorite Charity", "Planned Parenthood",
     "Supporting essential reproductive healthcare, education, and access for communities nationwide.",
     "https://www.weareplannedparenthood.org/onlineactions/2U7UN1iNhESWUfDs4gDPNg2", "Donate to Planned Parenthood"),
    ("Jesse’s Favorite Charity", "Rocket Dog Rescue",
     "Helping save homeless and abandoned dogs in the Bay Area and match them with loving forever homes.",
     "https://www.rocketdogrescue.org/donate/", "Donate to Rocket Dog Rescue"),
]


def gift_card(emoji, title, desc, href, cta):
    return f"""          <article class="card gift-card">
            <div class="gift-emoji" aria-hidden="true">{emoji}</div>
            <h2>{title}</h2>
            <p>{desc}</p>
            <a class="btn" href="{href}" target="_blank" rel="noopener">{cta}</a>
          </article>"""


def charity_card(label, title, desc, href, cta):
    return f"""          <article class="card gift-card">
            <div class="section-kicker">{label}</div>
            <h2>{title}</h2>
            <p>{desc}</p>
            <a class="btn btn-outline" href="{href}" target="_blank" rel="noopener">{cta}</a>
          </article>"""


page(
    "registry", "registry", "Registry",
    "Rachael & Jesse's wedding registry: shop their Williams Sonoma registry, contribute to their Summer 2028 Mediterranean honeymoon, or give to a favorite charity.",
    "/images/photo-2.jpg", "🎁", "Our Registry",
    "Home • Honeymoon • Charity",
    f"""      <div class="stack">
        <div class="card prose">
          <p>Your presence at our wedding on October 16, 2027 is the greatest gift we could ask for. If you’d like to help us set up our home, celebrate our Summer 2028 Mediterranean adventure, or support one of our favorite causes, choose an option below.</p>
        </div>
      </div>

      <div class="group-head"><h2>Honeymoon Fund</h2></div>
      <div class="gift-grid">
{chr(10).join(gift_card(*g) for g in GIFTS)}
      </div>

      <div class="card custom-gift">
        <div class="section-kicker">Any amount</div>
        <h2>Custom Honeymoon Gift</h2>
        <p>Prefer to choose your own gift amount? Contribute any amount securely with a card via Stripe or send a gift directly to Jesse on Venmo.</p>
        <div class="btn-row">
          <a class="btn" href="https://buy.stripe.com/5kQ5kF8Z1eyxeLZ3Ggb7y03" target="_blank" rel="noopener">Give Custom Amount (Stripe)</a>
          <a class="btn btn-outline" href="https://venmo.com/u/jgorin" target="_blank" rel="noopener">Send via Venmo (@jgorin)</a>
        </div>
      </div>

      <div class="group-head"><h2>Gifts for Our Home</h2></div>
      <div class="card custom-gift">
        <div class="section-kicker">Store registry</div>
        <h2>Williams Sonoma</h2>
        <p>Prefer to give something we can unwrap? Browse the kitchen and home pieces we’ve picked out for our life together.</p>
        <div class="btn-row">
          <a class="btn" href="https://www.williams-sonoma.com/registry/k6ch2tsc2c/registry-list.html" target="_blank" rel="noopener">Shop Our Registry</a>
        </div>
      </div>

      <div class="group-head"><h2>Give to Our Favorite Charities</h2></div>
      <p class="group-sub">In lieu of or in addition to a honeymoon gift, we would be honored if you’d consider making a contribution to one of the organizations closest to our hearts.</p>
      <div class="gift-grid two">
{chr(10).join(charity_card(*c) for c in CHARITIES)}
      </div>

      <p class="fine-print">Thank you for celebrating our marriage on <strong>October 16, 2027</strong> and helping make our <strong>Summer 2028 Mediterranean</strong> honeymoon unforgettable. Card contributions are processed securely via Stripe, or you can send directly via Venmo (<strong>@jgorin</strong>).</p>""",
    wide=True, cover_pos="center 30%",
)

# ---------------------------------------------------------------- Old Notion URLs
redirect("About-Us-3f01146bac8280cb97ebdbd20a44a5bc", "/about-us/")
redirect("Welcome-Drinks-Mendhi-Night-33a1146bac828079839fe9bdbbfd7116", "/welcome-drinks-mehndi-night/")
redirect("p/Welcome-Drinks-Mendhi-Night-33a1146bac828079839fe9bdbbfd7116", "/welcome-drinks-mehndi-night/")
redirect("p/What-to-Wear-741d2d67c27b4864a35cacf4dc3351f7", "/what-to-wear/")
redirect("p/Schedule-of-Events-3391146bac828009b6c3ee5635ea0da3", "/schedule-of-events/")
redirect("travel-and-stay", "/stay-and-play/")
# /registry is served by registry/index.html now
