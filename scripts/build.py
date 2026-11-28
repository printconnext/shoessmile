"""Build the Shoes Smile sale pages.

One template, one page per pack. Edit PRODUCTS or the section functions below,
then run:  python scripts/build.py
Writes index.html and one .html page per product in the repo root.
"""
import hashlib
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# changes whenever styles.css changes, so browsers fetch the new stylesheet
CSS_VERSION = hashlib.md5((ROOT / "assets/css/styles.css").read_bytes()).hexdigest()[:8]
SITE_URL = "https://shoessmile.store"
AMAZON = "https://www.amazon.com.au/dp/{asin}"
STORE_NAME = "Shoes Smile"

# Facts come from the Amazon AU listings (checked 2026-11-28). No prices: the
# listings showed none, so every buy button sends people to Amazon to check.
PRODUCTS = [
    {
        "slug": "shoe-cleaning-powder",
        "asin": "B0HDC34KTR",
        "buy": "https://www.amazon.com/dp/B0HDC34KTR",
        "store": "Amazon",
        "name": "Shoe Cleaning Powder",
        "pack": "Single sachet",
        "count": 1,
        "dims": "8 × 8 × 0.2 cm",
        "weight": "25 g",
        "img": "pack-1.jpg",
        "img_alt": "Shoes Smile Professional Shoe Cleaning Powder sachet, front of pack",
        "tag": "Single sachet · try it on one pair",
        "hl": "Stop Hiding Your Shoes.",
        "rest": "Start Showing Them Off.",
        "sub": "Pour one sachet into about 5 litres of water, soak your fabric sneakers for <strong>30 minutes</strong> and rinse. No brush. No scrubbing.",
        "card": "Try it on your favourite pair.",
        "rating": {"value": "4.1", "count": 8},
    },
    {
        "slug": "shoe-cleaning-powder-5-pack",
        "asin": "B0HDBZ4NKT",
        "name": "Shoe Cleaning Powder 5 Pack",
        "pack": "5 Pack",
        "count": 5,
        "dims": "16 × 16 × 1 cm",
        "weight": "125 g",
        "img": "pack-5.jpg",
        "img_alt": "Five Shoes Smile shoe cleaning powder sachets fanned out",
        "tag": "5 Pack · 5 sachets for 5 pairs",
        "hl": "Five Pairs.",
        "rest": "Zero Scrubbing.",
        "sub": "Five pre-measured sachets for the sneakers by your door. Each one soaks a full pair clean in <strong>30 minutes</strong>, no brush needed.",
        "card": "Enough for every pair by the door.",
        "rating": None,
    },
    {
        "slug": "shoe-cleaning-powder-10-pack",
        "asin": "B0HCTLCY1M",
        "name": "Shoe Cleaning Powder 10 Pack",
        "pack": "10 Pack",
        "count": 10,
        "dims": "22 × 19 × 1 cm",
        "weight": "250 g",
        "img": "pack-10.jpg",
        "img_alt": "Ten Shoes Smile shoe cleaning powder sachets stacked in a pyramid",
        "tag": "10 Pack · 10 sachets for 10 pairs",
        "hl": "The Whole Shoe Rack.",
        "rest": "Fresh Again.",
        "sub": "Ten pre-measured sachets for school shoes, runners and weekend sneakers. One sachet, one pair, one <strong>30-minute</strong> soak.",
        "card": "School shoes, runners and weekend sneakers.",
        "rating": None,
    },
]
SINGLE_RATING = PRODUCTS[0]["rating"]

# ---------------------------------------------------------------- icons
ICONS = {
    "timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2"/><path d="M10 2h4"/><path d="M12 2v3"/>',
    "nobrush": '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/><path d="M9 8h6v4H9z"/><path d="M12 12v5"/>',
    "shoe": '<path d="M2.5 16.5h16a3 3 0 0 0 3-3v-.5l-6.5-1.5-3.5-3.5H6L2.5 13z"/><path d="M2.5 19.5h19"/><path d="M8.5 11.5l1.5 1.5M11 10.5l1.5 1.5"/>',
    "water": '<path d="M12 3c-3.5 4.5-6 7.6-6 10.5a6 6 0 0 0 12 0C18 10.6 15.5 7.5 12 3z"/><path d="M9 14a3 3 0 0 0 3 3"/>',
    "sachet": '<path d="M6 3h12l-1 18H7z"/><path d="M6.5 7h11"/><path d="M10 13h4"/>',
    "shield": '<path d="M12 3l7 3v6c0 4.2-3 7.4-7 9-4-1.6-7-4.8-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "splat": '<path d="M12 4c1 2 3 1.5 3.5 3.5S19 9 18 11s1 3.5-.5 5-3.5.5-4.5 2-3 2-4 0-3.5-1-4-3 1-3 0-4.5S5.5 6.5 7.5 7 11 2 12 4z"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
    "external": '<path d="M14 4h6v6"/><path d="M20 4l-9 9"/><path d="M19 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1h5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "star": '<path d="M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z"/>',
    "pour": '<path d="M3.5 13.5h17a8.5 7 0 0 1-17 0z"/><path d="M9.5 2.5l5 1.6-1.4 4.4-5-1.6z"/><path d="M11 9.5v1.2M12.5 10.5v.6"/>',
    "soak": '<path d="M2.5 12h19a9.5 8 0 0 1-19 0z"/><path d="M7 12l2.2-3h4.3l2 2 3.5 1"/><circle cx="8" cy="5" r="1.3"/><circle cx="13" cy="3.6" r="1.6"/><circle cx="17" cy="6" r="1"/>',
    "reveal": '<path d="M2.5 18h15.5a3 3 0 0 0 3-3l-6-1.5-3-3H6.5L2.5 15z"/><path d="M17.5 2.5v4.5M15.2 4.8h4.6"/><path d="M8 4v2.4M6.8 5.2h2.4"/>',
    "basin": '<path d="M3 10h18l-2 9H5z"/><path d="M2 10h20"/><path d="M8 6c0-1.5 1-2 2-2s2 .5 2 2M14 7c0-1 .7-1.5 1.5-1.5S17 6 17 7"/>',
    "canvas": '<path d="M2.5 16.5h16a3 3 0 0 0 3-3v-.5l-6.5-1.5-3.5-3.5H6L2.5 13z"/><path d="M2.5 19.5h19"/>',
    "mesh": '<path d="M2.5 16.5h16a3 3 0 0 0 3-3v-.5l-6.5-1.5-3.5-3.5H6L2.5 13z"/><path d="M7 11.5l3 3M9.5 10l3 3M7 14.5l5-5"/>',
    "kids": '<path d="M4 16h12a3 3 0 0 0 3-3l-5-1-3-3H7l-3 4z"/><path d="M4 18.5h15"/><circle cx="9.5" cy="12" r=".8"/>',
    "sport": '<path d="M2.5 16.5h16a3 3 0 0 0 3-3v-.5l-6.5-1.5-3.5-3.5H6L2.5 13z"/><path d="M2.5 19.5h19"/><path d="M5 14l4-2 3 2 4-1.5"/>',
    "slipon": '<path d="M3 16h16a2 2 0 0 0 2-2c0-2-3-4-8-4H5l-2 3z"/><path d="M3 18.5h18"/>',
    "tennis": '<path d="M2.5 16.5h16a3 3 0 0 0 3-3v-.5l-6.5-1.5-3.5-3.5H6L2.5 13z"/><path d="M2.5 19.5h19"/><path d="M15 11.5v5"/>',
    "leather": '<path d="M3 16h15a3 3 0 0 0 3-3l-6-1.5-3-3H6.5L3 13z"/><path d="M3.5 21L20.5 4"/>',
    "suede": '<path d="M6 20V6l4-2v10h9v6z"/><path d="M3.5 21L20.5 4"/>',
    "boot": '<path d="M7 3h6v11l6 2v4H7z"/><path d="M3.5 21L20.5 4"/>',
}


def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{syms}</svg>'


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def stars(value):
    full = int(float(value))
    out = "".join(icon("star") for _ in range(full))
    out += "".join(f'<svg class="icon" aria-hidden="true" style="fill:none;stroke:currentColor;stroke-width:1.6"><use href="#i-star"/></svg>' for _ in range(5 - full))
    return f'<span class="stars">{out}</span>'


def buy_url(p):
    return p.get("buy") or AMAZON.format(asin=p["asin"])


# ---------------------------------------------------------------- sections
def head(title, desc, og_img, page):
    url = f"{SITE_URL}/" if page == "index.html" else f"{SITE_URL}/{page}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="product">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="{SITE_URL}/assets/img/{og_img}">
<meta name="theme-color" content="#021b7b">
<link rel="icon" href="assets/img/logo-lockup.webp" type="image/webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Noto+Sans+Thai:wght@500;700;800&display=swap">
<link rel="stylesheet" href="assets/css/styles.css?v={CSS_VERSION}">"""


def header(cta_url):
    return f"""<a class="sr-only" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Shoes Smile home"><img src="assets/img/logo-wordmark.webp" alt="Shoes Smile" width="800" height="267"></a>
    <nav class="site-nav" aria-label="Sections">
      <a href="#how">How It Works</a>
      <a href="#works-on">Works On</a>
      <a href="#packs">Packs</a>
      <a href="#faq">FAQ</a>
    </nav>
    <a class="btn btn--accent" href="{cta_url}" target="_blank" rel="noopener">Check Price<span class="wide-only">on Amazon</span></a>
  </div>
</header>"""


def hero(p):
    rating = ""
    if p["rating"]:
        r = p["rating"]
        rating = f'<p class="hero-rating">{stars(r["value"])}<span>{r["value"]} out of 5 · {r["count"]} Amazon ratings</span></p>'
    plural = "s" if p["count"] > 1 else ""
    return f"""<section class="hero on-dark" aria-labelledby="hero-title">
  <div class="wrap">
    <div class="hero-copy">
      <span class="hero-tag">{escape(p["tag"])}</span>
      <h1 id="hero-title"><span class="hl">{escape(p["hl"])}</span>{escape(p["rest"])}</h1>
      <p class="hero-sub">{p["sub"]}</p>
      <div class="hero-pills">
        <span class="pill">{icon("shield")}Color-safe on fabric uppers</span>
        <span class="pill">{icon("nobrush")}No brush needed</span>
        <span class="pill">{icon("sachet")}1 sachet = 1 pair</span>
      </div>
      <div class="hero-cta">
        <a class="btn btn--accent" href="{buy_url(p)}" target="_blank" rel="noopener">Check Price on Amazon {icon("external")}</a>
        <a class="btn btn--ghost" href="#how">How It Works</a>
      </div>
      {rating}
    </div>
    <div class="hero-media">
      <div class="pack"><img src="assets/img/{p["img"]}" alt="{escape(p["img_alt"])}" width="1200" height="1200" fetchpriority="high"></div>
      <span class="count">{p["count"]} sachet{plural} · {p["count"]} pair{plural}</span>
      <span class="badge" aria-label="Just 30 minutes">Just<b>30</b>Minutes</span>
    </div>
  </div>
</section>"""


def strip():
    items = [("timer", "One 30-minute soak"), ("nobrush", "No brush. No scrubbing."), ("water", "Cold or room-temp water"), ("sachet", "1 sachet cleans 1 pair")]
    lis = "".join(f'<li><span class="disc">{icon(i)}</span>{escape(t)}</li>' for i, t in items)
    return f'<div class="strip"><ul>{lis}</ul></div>'


def proof():
    return f"""<section class="band proof" aria-labelledby="proof-title">
  <div class="wrap">
    <div class="proof-img"><img src="assets/img/before-after.jpg" alt="A dirty white sneaker beside the same sneaker clean after a Shoes Smile soak, with the sachet between them" width="625" height="625" loading="lazy"></div>
    <div class="proof-copy">
      <p class="eyebrow">Before · After</p>
      <h2 id="proof-title">Transform Your Shoes <span>in Minutes.</span></h2>
      <p>Drop the scrubbing brush. Shoes Smile lifts mud, grass, dust and everyday grime out of the fabric while your shoes soak and you get on with something else.</p>
      <div class="ba-rows">
        <div class="ba-row"><b>Before</b>Dirty · Stained · Yellowed</div>
        <div class="ba-row is-after"><b>After</b>Clean · Fresh · Ready to Wear</div>
      </div>
    </div>
  </div>
</section>"""


def how():
    steps = [
        ("01", "pour", "Pour", "Empty one sachet into <strong>about 5 litres (5 quarts)</strong> of cold or room-temperature water."),
        ("02", "soak", "Soak", "Submerge both shoes completely and leave them for <strong>30 minutes</strong>. No brushing at any stage."),
        ("03", "reveal", "Reveal", "Rinse with clean water and <strong>air dry out of direct sunlight</strong>."),
    ]
    parts = []
    for i, (n, ic, t, d) in enumerate(steps):
        if i:
            parts.append('<span class="step-arrow" aria-hidden="true"></span>')
        parts.append(f'<div class="step"><span class="step-num">{n}</span><span class="step-disc">{icon(ic)}</span><h3>{t}</h3><p>{d}</p></div>')
    return f"""<section class="band band--tint" id="how" aria-labelledby="how-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="how-title">How It Works</h2>
      <p>3 Simple Steps. Zero Scrubbing. Zero Effort.</p>
    </div>
    <div class="steps">{"".join(parts)}</div>
    <div class="tip">
      <span class="disc">{icon("basin")}</span>
      <div>
        <h3>Use a basin or bucket, not a full sink</h3>
        <p>Each sachet is measured for <strong>about 5 litres</strong>, just enough to cover one pair. Much more water dilutes the powder, so the soak works less well.</p>
      </div>
    </div>
  </div>
</section>"""


def why():
    tiles = [
        ("timer", "Works in 30 Minutes", "One soak, start to finish."),
        ("nobrush", "No Brush Needed", "Add your shoes to the water and walk away."),
        ("shoe", "Made for Fabric Shoes", "Canvas, mesh, knit and cloth uppers."),
        ("shield", "Color-Safe", "Gentle on dyed fabric uppers."),
        ("splat", "Lifts Everyday Dirt", "Mud, grass, dust and yellowing."),
        ("sachet", "1 Sachet = 1 Pair", "Pre-measured. Nothing to weigh, nothing to waste."),
    ]
    t = "".join(f'<div class="tile"><span class="tile-disc">{icon(i)}</span><h3>{h}</h3><p>{d}</p></div>' for i, h, d in tiles)
    return f"""<section class="band band--panel on-dark" aria-labelledby="why-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="why-title">Why Shoes Smile?</h2>
      <p>Powerful Clean. Gentle Care.</p>
    </div>
    <div class="tiles">{t}</div>
  </div>
</section>"""


def works_on():
    good = [("canvas", "Sneakers"), ("canvas", "Canvas shoes"), ("mesh", "Mesh & knit runners"), ("tennis", "Tennis shoes"), ("kids", "Kids' school shoes"), ("sport", "Sports shoes")]
    bad = [("leather", "Leather"), ("suede", "Suede & nubuck"), ("boot", "Boots")]
    g = "".join(f'<div class="suit-item"><span class="suit-tile">{icon(i)}<span class="suit-check">{icon("check")}</span></span>{escape(t)}</div>' for i, t in good)
    b = "".join(f'<li>{icon(i)}{escape(t)}</li>' for i, t in bad)
    return f"""<section class="band" id="works-on" aria-labelledby="works-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="works-title">Made for Fabric Shoes</h2>
      <p>Canvas · mesh · knit · cloth uppers</p>
    </div>
    <div class="suit">
      <div class="suit-grid">{g}</div>
      <div class="notfor">
        <p class="eyebrow">Not for — do not soak</p>
        <ul>{b}</ul>
      </div>
      <p class="suit-foot">Safe on Colors • Gentle on Fabric • Powerful on Everyday Dirt</p>
    </div>
  </div>
</section>"""


def lifestyle():
    return f"""<section class="band band--tint life" aria-labelledby="life-title">
  <div class="wrap">
    <div class="life-img"><img src="assets/img/lifestyle.jpg" alt="A smiling man lowering white sneakers into a blue basin of water with a Shoes Smile sachet beside him" width="625" height="625" loading="lazy"></div>
    <div class="life-copy">
      <p class="eyebrow">Clean Shoes. Confident You.</p>
      <h2 id="life-title">Give Your Shoes a <span>New Life.</span></h2>
      <p>Your favourite sneakers don't have to retire when they go grey. Soak them on a Sunday, rinse, let them dry, and wear them out again on Monday.</p>
      <div class="life-pills">
        <span class="pill">{icon("shield")}Professional grade formula</span>
        <span class="pill">{icon("shield")}Color-safe on fabric uppers</span>
        <span class="pill">{icon("shield")}One sachet cleans one pair</span>
      </div>
    </div>
  </div>
</section>"""


def reviews(p):
    r = SINGLE_RATING
    scope = "" if p["rating"] else '<p>Ratings for the single sachet, the same powder sold in this pack.</p>'
    return f"""<section class="band" id="reviews" aria-labelledby="reviews-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="reviews-title">What Customers Say</h2>
      <p>From Amazon reviews of Shoes Smile Shoe Cleaning Powder.</p>
    </div>
    <div class="reviews">
      <div class="score">
        {stars(r["value"])}
        <p class="big">{r["value"]}<small> / 5</small></p>
        <p>{r["count"]} global ratings on Amazon</p>
        {scope}
      </div>
      <div class="quotes">
        <figure class="quote">
          {stars("5")}
          <blockquote>“Just pour it into water and soak the shoes for half an hour.”</blockquote>
          <figcaption>Jidapa S. · Verified Purchase · Amazon US, November 2026</figcaption>
        </figure>
        <figure class="quote">
          {stars("5")}
          <blockquote>“…made refreshing my sneakers a simple soak-and-rinse job.”</blockquote>
          <figcaption>Parent Thrival · Amazon Vine review · Amazon US, November 2026</figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>"""


def pack_cards(current_slug=None):
    cards = []
    for q in PRODUCTS:
        cur = q["slug"] == current_slug
        plural = "s" if q["count"] > 1 else ""
        flag = '<span class="flag">You’re viewing</span>' if cur else ""
        go = f'{icon("check")} This page' if cur else f'See the {escape(q["pack"])} {icon("arrow")}'
        cls = "pack-card is-current" if cur else "pack-card"
        aria = ' aria-current="page"' if cur else ""
        cards.append(
            f'<a class="{cls}" href="{q["slug"]}.html"{aria}>{flag}'
            f'<span class="thumb"><img src="assets/img/{q["img"]}" alt="" width="1200" height="1200" loading="lazy"></span>'
            f'<span class="text"><h3>{escape(q["pack"])}</h3><span class="meta">{q["count"]} sachet{plural} · cleans {q["count"]} pair{plural}<br>{escape(q["card"])}</span>'
            f'<span class="go">{go}</span></span></a>'
        )
    return f'<div class="packs">{"".join(cards)}</div>'


def packs(p):
    return f"""<section class="band band--tint" id="packs" aria-labelledby="packs-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="packs-title">Choose Your Pack</h2>
      <p>Same powder, same 30-minute soak. Pick how many pairs you want to refresh.</p>
    </div>
    {pack_cards(p["slug"])}
  </div>
</section>"""


def details_faq(p):
    plural = "s" if p["count"] > 1 else ""
    rows = [
        ("Product", f'{STORE_NAME} {p["name"]}'),
        ("Pack", f'{p["count"]} sachet{plural}'),
        ("Cleans", f'{p["count"]} pair{plural} of shoes'),
        ("Water per sachet", "About 5 litres (5 quarts), cold or room temperature"),
        ("Soak time", "30 minutes"),
        ("Suitable for", "Canvas, mesh, knit and cloth uppers"),
        ("Not for", "Leather, suede and nubuck, boots"),
        ("Package size", p["dims"]),
        ("Weight", p["weight"]),
        ("Amazon ASIN", p["asin"]),
    ]
    tr = "".join(f"<tr><th scope=\"row\">{escape(k)}</th><td>{escape(v)}</td></tr>" for k, v in rows)
    faqs = [
        ("How much water do I need?", "About <strong>5 litres (5 quarts)</strong> of cold tap or room-temperature water per sachet. That covers one pair in a basin or bucket. A full sink holds far more and waters the powder down."),
        ("Do I really not need to scrub?", "No brushing at any stage. Submerge both shoes completely, leave them for 30 minutes, then rinse with clean water."),
        ("How should I dry my shoes?", "Air dry them <strong>out of direct sunlight</strong> after rinsing."),
        ("Which shoes can I soak?", "Shoes with fabric uppers: sneakers, canvas shoes, mesh and knit runners, tennis shoes, kids' school shoes and sports shoes."),
        ("Can I use it on leather, suede or boots?", "No. Don't soak leather, suede and nubuck, or boots."),
        ("Is it safe on coloured shoes?", "Yes. The formula is made to be colour-safe on dyed fabric uppers."),
        ("How many pairs does one sachet clean?", "One sachet is pre-measured for <strong>one full pair</strong>. Nothing to weigh out and nothing to waste."),
    ]
    fq = "".join(f'<details><summary>{escape(q)}{icon("plus")}</summary><p>{a}</p></details>' for q, a in faqs)
    return f"""<section class="band" id="faq" aria-labelledby="faq-title">
  <div class="wrap two-col">
    <div>
      <h2>Product Details</h2>
      <div class="specs-scroll"><table class="specs">{tr}</table></div>
    </div>
    <div>
      <h2 id="faq-title">Questions</h2>
      <div class="faq">{fq}</div>
    </div>
  </div>
</section>"""


def final(p):
    return f"""<section class="band band--panel on-dark final" aria-labelledby="final-title">
  <div class="wrap">
    <img src="assets/img/logo-lockup.webp" alt="Shoes Smile mascot logo" width="640" height="640" loading="lazy">
    <div>
      <h2 id="final-title">Stop Scrubbing. <span>Start Soaking.</span></h2>
      <p>{escape(p["pack"])} · {p["count"]} sachet{"s" if p["count"] > 1 else ""} · sold on {p.get("store", "Amazon Australia")} by the Shoes Smile store.</p>
    </div>
    <a class="btn btn--accent" href="{buy_url(p)}" target="_blank" rel="noopener">Check Price on Amazon {icon("external")}</a>
  </div>
</section>"""


def footer():
    links = "".join(f'<a href="{q["slug"]}.html">{escape(q["pack"])}</a>' for q in PRODUCTS)
    return f"""<footer class="site-footer on-dark">
  <div class="wrap">
    <img src="assets/img/logo-wordmark.webp" alt="Shoes Smile" width="800" height="267" loading="lazy">
    <nav aria-label="Packs">{links}</nav>
    <p>© 2026 Shoes Smile · Professional Shoe Cleaning Powder</p>
  </div>
</footer>"""


def jsonld(p):
    data = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": f'{STORE_NAME} {p["name"]}',
        "brand": {"@type": "Brand", "name": STORE_NAME},
        "sku": p["asin"],
        "image": f'{SITE_URL}/assets/img/{p["img"]}',
        "description": "No-scrub soak for fabric sneakers and trainers. One sachet in about 5 litres of water cleans one pair in 30 minutes.",
        "url": buy_url(p),
    }
    if p["rating"]:
        data["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": p["rating"]["value"], "reviewCount": p["rating"]["count"]}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def product_page(p):
    title = f'{STORE_NAME} {p["name"]} | No-Scrub Sneaker Soak'
    desc = f'{p["pack"]} of {STORE_NAME} shoe cleaning powder. Soak fabric sneakers for 30 minutes in about 5 litres of water. No brush, no scrubbing, colour-safe.'
    return "\n".join([
        head(title, desc, p["img"], f'{p["slug"]}.html'), jsonld(p), "</head>\n<body>", sprite(), header(buy_url(p)),
        '<main id="main">', hero(p), strip(), proof(), how(), why(), works_on(), lifestyle(), reviews(p), packs(p), details_faq(p), final(p), "</main>",
        footer(), "</body>\n</html>\n",
    ])


def index_page():
    title = "Shoes Smile Shoe Cleaning Powder | Choose Your Pack"
    desc = "No-scrub shoe cleaning powder for fabric sneakers. One sachet, one pair, one 30-minute soak. Choose a single sachet, 5 pack or 10 pack."
    body = f"""<main id="main">
<section class="hero on-dark chooser-hero" aria-labelledby="hero-title">
  <div class="wrap">
    <img src="assets/img/logo-lockup.webp" alt="Shoes Smile mascot logo" width="640" height="640">
    <h1 id="hero-title"><span class="hl">No Scrubbing.</span>Just Soak 30 Minutes.</h1>
    <p class="hero-sub">Professional shoe cleaning powder for fabric sneakers. One sachet, one pair, one soak.</p>
  </div>
</section>
{strip()}
<section class="band band--tint" id="packs" aria-labelledby="packs-title">
  <div class="wrap">
    <div class="section-head">
      <h2 id="packs-title">Choose Your Pack</h2>
      <p>Same powder, same 30-minute soak. Pick how many pairs you want to refresh.</p>
    </div>
    {pack_cards()}
  </div>
</section>
</main>"""
    hdr = header(buy_url(PRODUCTS[0])).replace('<a href="#how">How It Works</a>\n      <a href="#works-on">Works On</a>\n      ', "").replace('\n      <a href="#faq">FAQ</a>', "")
    return "\n".join([head(title, desc, "pack-1.jpg", "index.html"), "</head>\n<body>", sprite(), hdr, body, footer(), "</body>\n</html>\n"])


if __name__ == "__main__":
    for p in PRODUCTS:
        (ROOT / f'{p["slug"]}.html').write_text(product_page(p), encoding="utf-8")
        print("wrote", f'{p["slug"]}.html')
    (ROOT / "index.html").write_text(index_page(), encoding="utf-8")
    print("wrote index.html")
