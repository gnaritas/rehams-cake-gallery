#!/usr/bin/env python3
# Reham's Cake Gallery (Lynnwood WA, Alderwood Mall) — page generator, template-v2, 2026-12-10 (t_5d1f9595)
# Facts ONLY from card t_5d1f9595 verified-facts + whatnow.com (Dec 9 2026) + mylynnwoodnews.com (Jan 2026)
# + facebook.com/rehamcakes + instagram.com/rehamcakegallery (all extracted 2026-12-10).
import os

ORIGIN = "https://rehams-cake-gallery-demo.up.railway.app"
NAME = "Reham's Cake Gallery"
ADDR = "3000 184th St SW, Lynnwood, WA 98037"
PHONE = "(425) 375-8889"          # FB page contact block + IG Dec-6 post (Zelle line) — two sources agree
PHONE_HREF = "tel:+14253758889"
FB = "https://www.facebook.com/rehamcakes"
IG = "https://www.instagram.com/rehamcakegallery/"
GEO = "47.8296558,-122.2736607"  # Nominatim: Alderwood Mall, 3000 184th St SW, Lynnwood 98037
MAP = "https://www.google.com/maps?q=" + "3000+184th+St+SW,+Lynnwood,+WA+98037&output=embed"
BUILT = "<!-- BUILT-2026-12-10 -->"

def head(title, desc, path, extra_ld=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{ORIGIN}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{extra_ld}</head>
'''

def nav(active):
    items = [("Home","/"),("Our Story","/story"),("Sweets","/sweets"),("Visit","/contact")]
    parts = []
    for t, h in items:
        attrs = ' aria-current="page" class="on"' if h == active else ""
        parts.append('<a href="' + h + '"' + attrs + '>' + t + '</a>')
    links = "".join(parts)
    return f'''<header class="top">
<div class="wrap topwrap">
  <a class="brand" href="/"><span class="brandmark" aria-hidden="true">&#9670;</span> Reham's <em>Cake Gallery</em></a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <a class="btn btn-call" href="{PHONE_HREF}">Call {PHONE}</a>
</div>
</header>
'''

FOOT = f'''<footer class="foot">
<div class="wrap footgrid">
  <div>
    <p class="footbrand">Reham's Cake Gallery</p>
    <p class="footline">Bakery &amp; caf\u00e9 · Alderwood Mall<br>3000 184th St SW<br>Lynnwood, WA 98037</p>
    <p class="footline"><a href="{PHONE_HREF}">{PHONE}</a> · <a href="{FB}">Facebook</a> · <a href="{IG}">Instagram</a></p>
  </div>
  <div>
    <p class="foothead">Opening soon</p>
    <p class="footline">The first storefront is coming to Alderwood Mall. No opening date announced yet — <a href="{IG}">@rehamcakegallery</a> carries the updates.</p>
  </div>
  <div>
    <p class="foothead">On this site</p>
    <p class="footline"><a href="/sweets">The sweets</a><br><a href="/story">Our story</a><br><a href="/contact">Visit or write</a><br><a href="/privacy">Privacy</a></p>
  </div>
</div>
<p class="footline copy">\u00a9 2026 Reham's Cake Gallery · Lynnwood, Washington</p>
</footer>
</body>
</html>
'''

def mapbox(title):
    return f'<div class="mapbox"><iframe title="{title}" src="{MAP}" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'

# ---------- JSON-LD ----------
LD_STORE = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Bakery","@id":"{ORIGIN}/#store",
"name":"Reham's Cake Gallery","description":"Family-run bakery and caf\u00e9 — Egyptian and Mediterranean sweets baked from scratch: baklava, cakes, cookies, kunafa. First storefront coming to Alderwood Mall in Lynnwood, Washington.",
"telephone":"{PHONE}","address":{{"@type":"PostalAddress","streetAddress":"3000 184th St SW","addressLocality":"Lynnwood","addressRegion":"WA","postalCode":"98037","addressCountry":"US"}},
"geo":{{"@type":"GeoCoordinates","latitude":47.8296558,"longitude":-122.2736607}},
"url":"{ORIGIN}/","foundingDate":"2018","sameAs":["{FB}","{IG}"]}}
</script>'''

def ld_service(name, desc):
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Service","name":"{name}","description":"{desc}",
"provider":{{"@id":"{ORIGIN}/#store"}},"areaServed":{{"@type":"City","name":"Lynnwood","in":"WA"}}}}
</script>'''

def ld_breadcrumb(crumb_list):
    items = "".join(f',{{"@type":"ListItem","position":{i},"name":"{n}","item":"{ORIGIN}{u}"}}' for i,(n,u) in enumerate(crumb_list,1))
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{items[1:]}]}}
</script>'''

def ld_faq(pairs):
    qa = ",".join('{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}' % (q.replace('"','\\"'), a.replace('"','\\"')) for q,a in pairs)
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{qa}]}}
</script>'''

P = {}

# ================= HOME =================
P["index.html"] = (head(
    "Baklava, Cakes &amp; Cookies — Reham's Cake Gallery, Lynnwood WA",
    "Reham's Cake Gallery is a family bakery and caf\u00e9 from Lynnwood, Washington — Egyptian baklava, cakes, cookies and kunafa, opening soon at Alderwood Mall.",
    "/", LD_STORE + ld_breadcrumb([("Home","/")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="kicker">Lynnwood, Washington · Alderwood Mall · opening soon</p>
      <h1>Egyptian &amp; Mediterranean sweets,<br>baked from a family kitchen.</h1>
      <p class="lede">Reham's Cake Gallery is the bakery and caf\u00e9 of Reham Elsayed and her family — baklava, cakes, cookies and kunafa, made from scratch the way they have been since 2018, and coming soon to Alderwood Mall.</p>
      <p class="ctas"><a class="btn" href="/sweets">See the sweets</a> <a class="btn btn-ghost" href="/contact">Write to the shop</a></p>
    </div>
    <div class="baklava" aria-hidden="true">
      <svg viewBox="0 0 220 150" class="bakart" role="img" aria-label="Stylized diamond of baklava with a crescent above">
        <path d="M110 8 C 60 8 28 40 28 74" fill="none" stroke="#c08a2d" stroke-width="7" stroke-linecap="round"/>
        <g fill="#d9a441" stroke="#8a5a1d" stroke-width="2">
          <path d="M110 34 L156 80 L110 126 L64 80 Z"/>
          <path d="M110 52 L138 80 L110 108 L82 80 Z" fill="#e7bc63"/>
        </g>
        <g fill="#77855a">
          <circle cx="110" cy="80" r="6"/>
        </g>
        <g fill="#b4536b" opacity=".85">
          <circle cx="46" cy="128" r="5"/><circle cx="176" cy="120" r="4"/><circle cx="196" cy="52" r="4"/>
        </g>
      </svg>
    </div>
  </div>
</section>

<section class="strip"><div class="wrap stats">
  <div><b>2018</b><span>the year the family baking started</span></div>
  <div><b>100%</b><span>of 18 Facebook reviews recommend the shop</span></div>
  <div><b>Alderwood&nbsp;Mall</b><span>the first storefront, Lynnwood</span></div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>What comes out of the kitchen</h2>
  <div class="cards3">
    <article class="card"><h3>Baklava</h3><p>Egyptian-style baklava — the sweet the shop is known for at markets and pop-ups around Seattle, and a centerpiece of its Ramadan tables.</p><p><a class="more" href="/sweets/baklava">About the baklava \u2192</a></p></article>
    <article class="card"><h3>Cakes</h3><p>Birthday and celebration cakes baked to order — the announced lineup includes a Dubai chocolate cake among the sweets Reham lists for the new shop.</p><p><a class="more" href="/sweets">See all the sweets \u2192</a></p></article>
    <article class="card"><h3>Cookies &amp; tins</h3><p>Signature cookie tins from the holiday markets, plus a handcrafted Christmas countdown calendar of twelve cookies.</p><p><a class="more" href="/sweets/holiday-orders">Holiday orders \u2192</a></p></article>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap split">
  <div>
    <h2>"Crafting sweet moments with a sprinkle of culture"</h2>
    <p>Reham Elsayed and her husband Ahmed started baking in 2018 and spent years selling at markets and pop-ups across the greater Seattle area — including seasonal stints inside Alderwood Mall itself. In 2026 the family is opening its first real storefront there, with Reham's sister, brother-in-law and friends seeing the build-out through while she was in Egypt with her father.</p>
    <blockquote>"This dream isn't just mine anymore — it's surrounded by family, love, and incredible support."</blockquote>
    <p class="sig">— Reham Elsayed, on the Alderwood Mall build-out</p>
    <p><a class="btn btn-ghost" href="/story">Read the full story</a></p>
  </div>
  <div class="notebox">
    <h3>Opening soon, no date yet</h3>
    <p>The storefront at Alderwood Mall is finishing its city inspection and health-department approvals. Until the doors open, sweets go out from the family kitchen for <strong>home pickup and delivery</strong> — ordered through <a href="{FB}">Facebook</a> or <a href="{IG}">Instagram</a>.</p>
    <p class="tiny">Follow <a href="{IG}">@rehamcakegallery</a> for the opening announcement.</p>
  </div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>The shop's home</h2>
  <p class="lede">Alderwood Mall, 3000 184th St SW, Lynnwood. Or call <a href="{PHONE_HREF}">{PHONE}</a> — the family answers the phone itself while the storefront is being readied.</p>
  {mapbox("Map showing Alderwood Mall at 3000 184th St SW, Lynnwood, WA")}
</div></section>
</main>
{FOOT}''')

# ================= STORY =================
P["story.html"] = (head(
    "Our Story — Reham's Cake Gallery, Lynnwood WA",
    "From market stalls and mall kiosks to Alderwood Mall: how Reham Elsayed and her family built Reham's Cake Gallery since 2018 — and the first storefront coming to Lynnwood.",
    "/story", ld_breadcrumb([("Home","/"),("Our Story","/story")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/story")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Our story</p>
  <h1>From market tables to a mall storefront</h1>
</div></section>

<section class="sect"><div class="wrap prose">
  <p class="lede">Reham's Cake Gallery began in 2018, when Reham Elsayed and her husband Ahmed started baking. For years the sweets lived in cooler bags and folding tables: markets and pop-ups across the greater Seattle area, birthday orders, and holiday runs of cookie tins.</p>
  <p>In September 2024 the family earned a Washington State cottage food permit, and the baking moved into a proper home kitchen. Alderwood Mall had already become home base of a kind — a seasonal kiosk in the 2023 holiday seasons, and from November 1, 2025, a shop inside the mall next to the Apple store, a temporary spot the community asked to have extended when its lease came up in early 2026.</p>
  <h2>The Ramadan tables</h2>
  <p>Every January the gallery becomes something else: a Ramadan bazaar. The shop has now hosted three annual Ramadan festivals at Alderwood Mall — the third in January 2026 — with Egyptian and Mediterranean desserts, perfumes and goods from Cairo brought in by family. "This is literally the first Ramadan bazaar or festival around the Seattle area," Reham said at the time. The Ramadan sweets are baked only for the holy month.</p>
  <h2>A mall of her own</h2>
  <p>In late 2026 Reham announced what the family had been working toward: the first permanent storefront of Reham's Cake Gallery, at Alderwood Mall in Lynnwood. She had hoped to open on December 15 — her late father's birthday, in his honor — but the city inspection and health-department approvals were still pending, and the date slipped.</p>
  <p>While Reham traveled to Egypt to be at her father's side, her husband Ahmed kept the Lynnwood store moving with help from her sister, brother-in-law and friends. Window posters went up at the mall; photos of them traveled to Egypt and back. "This dream isn't just mine anymore — it's surrounded by family, love, and incredible support," she wrote.</p>
  <blockquote>"I will open my little bakery and pursue my dream, not because my heart hurts any less, but because this is what my father taught me to do."</blockquote>
  <p class="sig">— Reham Elsayed</p>
  <h2>Meanwhile, the kitchen stays open</h2>
  <p>Until the storefront is ready, the family accepts orders for home pickup and delivery through Facebook and Instagram — every order, Reham writes, "brings me one step closer to opening my doors." The shop's Facebook page carries eighteen reviews, all of them recommending it.</p>
  <p><a class="btn" href="/contact">Say hello — the family reads every note</a></p>
</div></section>
</main>
{FOOT}''')

# ================= SWEETS HUB =================
P["sweets.html"] = (head(
    "Baklava, Cakes, Cookies &amp; Kunafa — Reham's Cake Gallery, Lynnwood WA",
    "The sweets of Reham's Cake Gallery: Egyptian baklava, celebration cakes including a Dubai chocolate cake, signature cookie tins and kunafa — baked from scratch in Lynnwood.",
    "/sweets", ld_breadcrumb([("Home","/"),("Sweets","/sweets")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/sweets")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">The sweets</p>
  <h1>Everything is freshly homemade from scratch</h1>
  <p class="lede">— Reham, on what leaves her kitchen. The lineup below is the announced menu for the new shop; it grows as the storefront opens.</p>
</div></section>

<section class="sect"><div class="wrap">
  <div class="cards3">
    <article class="card"><h3>Baklava</h3><p>Egyptian-style baklava — layered, golden, and the sweet Reham is best known for at Seattle markets. A centerpiece of the shop's Ramadan tables, when the desserts are baked only for the holy month.</p><p><a class="more" href="/sweets/baklava">About the baklava \u2192</a></p></article>
    <article class="card"><h3>Cakes</h3><p>Birthday and celebration cakes baked to order. The announced lineup for the new shop includes a Dubai chocolate cake — the trend dessert reworked with the family's own touch.</p></article>
    <article class="card"><h3>Cookies &amp; tins</h3><p>Signature cookie tins from the holiday markets, and the Christmas Cookie Countdown Calendar: twelve individually handcrafted cookies, one for each day of the countdown.</p><p><a class="more" href="/sweets/holiday-orders">Holiday orders \u2192</a></p></article>
  </div>
  <div class="cards2">
    <article class="card"><h3>Kunafa</h3><p>The dessert Reham's father always asked for — kunafa, "no cream, please, because he didn't like cream." It stays on the menu the way he made it.</p></article>
    <article class="card"><h3>Seasonal tables</h3><p>Ramadan bazaar desserts in the winter months, holiday markets from Thanksgiving through the tree lighting, and pop-ups around Lynnwood, Mill Creek and Bothell while the storefront finishes up.</p></article>
  </div>
  <p class="note">No fixed menu prices yet — the shop posts its order forms and prices on <a href="{FB}">Facebook</a> and <a href="{IG}">Instagram</a> as the opening approaches.</p>
</div></section>
</main>
{FOOT}''')

# ================= BAKLAVA DETAIL =================
P["baklava.html"] = (head(
    "Egyptian Baklava — Reham's Cake Gallery, Lynnwood WA",
    "Egyptian-style baklava from Reham's Cake Gallery in Lynnwood — the sweet the family is known for at Seattle markets and its Ramadan festivals.",
    "/sweets/baklava", ld_breadcrumb([("Home","/"),("Sweets","/sweets"),("Baklava","/sweets/baklava")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/sweets")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">From the sweets</p>
  <h1>The baklava</h1>
</div></section>

<section class="sect"><div class="wrap prose">
  <p class="lede">Ask around Seattle's Arab and Egyptian communities and the name that comes up beside sweets is Reham's Cake Gallery — and the sweet is usually the baklava.</p>
  <p>The gallery's baklava is Egyptian-style, the way the family has been making it since the market tables of 2018. Press covering the shop's Ramadan festivals describe it plainly: an Egyptian and Mediterranean bakery, "including Egyptian baklava."</p>
  <p>Baklava anchors the shop's Ramadan tables, when Reham bakes a set of desserts made only for the holy month — the third annual Ramadan festival she hosted at Alderwood Mall in January 2026 was, in her words, "literally the first Ramadan bazaar or festival around the Seattle area."</p>
  <p>When the Lynnwood storefront opens at Alderwood Mall, the baklava comes with it. Until then it travels by home pickup and delivery order through <a href="{FB}">Facebook</a> and <a href="{IG}">Instagram</a>.</p>
  <p><a class="btn" href="/contact">Order or ask about the baklava</a></p>
</div></section>
</main>
{FOOT}''')

# ================= HOLIDAY ORDERS DETAIL =================
P["holiday.html"] = (head(
    "Holiday Orders &amp; Home Pickup — Reham's Cake Gallery, Lynnwood WA",
    "Order Reham's Cake Gallery sweets for home pickup or delivery in the Lynnwood area while the Alderwood Mall storefront is being readied — cookie tins and countdown calendars included.",
    "/sweets/holiday-orders", ld_breadcrumb([("Home","/"),("Sweets","/sweets"),("Holiday Orders","/sweets/holiday-orders")]) + ld_service(
        "Holiday orders & home pickup",
        "Christmas and holiday orders from Reham's Cake Gallery for home pickup or delivery in the Lynnwood area, taken through Facebook and Instagram while the Alderwood Mall storefront is being readied."))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/sweets")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">While the storefront opens</p>
  <h1>Orders from the home kitchen</h1>
</div></section>

<section class="sect"><div class="wrap prose">
  <p class="lede">The Alderwood Mall doors aren't open yet — but the kitchen is. Reham's Cake Gallery is officially taking Christmas and holiday orders for <strong>home pickup or delivery</strong> until the store is ready to welcome customers.</p>
  <p>Orders go in through the shop's social pages: <a href="{FB}">facebook.com/rehamcakes</a> or <a href="{IG}">@rehamcakegallery</a> on Instagram. A message is enough — the family answers personally.</p>
  <h2>What goes out</h2>
  <p>The holiday run leans on the goods that built the following: signature cookie tins from the Lynnwood, Mill Creek and Bothell market tables, the Christmas Cookie Countdown Calendar — twelve individually handcrafted cookies — and the cakes and baklava the shop is known for.</p>
  <blockquote>"Every single order means so much to me and helps bring me one step closer to opening my doors."</blockquote>
  <p class="sig">— Reham Elsayed</p>
  <p class="note">Pickup and delivery area: around Lynnwood and the greater Seattle area, where the family's markets and pop-ups have always run. Ask when you order.</p>
  <p><a class="btn" href="/contact">Send the shop a note instead</a></p>
</div></section>
</main>
{FOOT}''')

# ================= CONTACT =================
P["contact.html"] = (head(
    "Visit, Call or Write — Reham's Cake Gallery, Lynnwood WA",
    "Reach Reham's Cake Gallery: call (425) 375-8889, write through the form, or find the family on Facebook and Instagram. The first storefront is coming to Alderwood Mall, Lynnwood.",
    "/contact", ld_breadcrumb([("Home","/"),("Visit","/contact")]) + ld_faq([
        ("When does Reham's Cake Gallery open?", "The first storefront is planned for Alderwood Mall in Lynnwood, Washington. No opening date has been announced — city inspection and health-department approvals are in progress. The shop posts announcements on Instagram at @rehamcakegallery."),
        ("Where is Reham's Cake Gallery located?", "The storefront will be at Alderwood Mall, 3000 184th St SW, Lynnwood, WA 98037. Until it opens, orders go out for home pickup and delivery through the shop's Facebook and Instagram pages."),
        ("Can I order sweets before the store opens?", "Yes. The family takes orders for home pickup or delivery through facebook.com/rehamcakes and Instagram — cookie tins, cakes, baklava and holiday sets are part of the run."),
    ]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/contact")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Visit</p>
  <h1>The family answers — by phone, by note, or in person soon</h1>
</div></section>

<section class="sect"><div class="wrap split">
  <div>
    <h2>Find the shop</h2>
    <p class="lede">Reham's Cake Gallery<br>Alderwood Mall — 3000 184th St SW<br>Lynnwood, WA 98037</p>
    <p><a class="btn btn-call" href="{PHONE_HREF}">Call {PHONE}</a></p>
    <div class="notebox">
      <h3>Opening soon</h3>
      <p>The storefront is finishing its city inspection and health-department approvals — no opening date announced yet. Follow <a href="{IG}">@rehamcakegallery</a> for the announcement, and order sweets for home pickup or delivery in the meantime.</p>
    </div>
    <p class="note">Also on <a href="{FB}">Facebook</a> — the shop posts its order forms, market dates and opening updates there.</p>
  </div>
  <div>
    <h2>Send a note</h2>
    <form class="cform" method="post" action="/contact">
      <label>Name <input type="text" name="name" required maxlength="120"></label>
      <label>Phone <input type="tel" name="phone" maxlength="60"></label>
      <label>Email <input type="email" name="email" maxlength="120"></label>
      <label>What can we help you with? <textarea name="message" rows="5" required maxlength="4000" placeholder="An order, a question about the opening, a celebration cake…"></textarea></label>
      <button class="btn" type="submit">Send it</button>
      <p class="tiny">Your note goes straight to the family at the shop. No newsletters, no runaround.</p>
    </form>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap">
  {mapbox("Map showing Alderwood Mall at 3000 184th St SW, Lynnwood, WA")}
</div></section>
</main>
{FOOT}''')

# ================= PRIVACY =================
P["privacy.html"] = (head(
    "Privacy — Reham's Cake Gallery",
    "How Reham's Cake Gallery handles the information you send through this site's contact form.",
    "/privacy", ld_breadcrumb([("Home","/"),("Privacy","/privacy")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/privacy")}
<main id="main">
<section class="pagehead"><div class="wrap"><h1>Privacy, plainly</h1></div></section>
<section class="sect"><div class="wrap prose">
  <p>This site has one form. If you use it, we receive the fields you fill in: your name, phone number (optional), email address (optional), and your message. That information goes to the shop so Reham's Cake Gallery can answer you — nothing else is collected, and it isn't sold or shared.</p>
  <p>This site sets no cookies and runs no third-party advertising trackers. Email addresses you provide are used to reply to you and are not added to any mailing list.</p>
  <p>Questions? Call <a href="{PHONE_HREF}">{PHONE}</a>, or write through the <a href="/contact">contact form</a>.</p>
</div></section>
</main>
{FOOT}''')

# ================= THANKS =================
P["thanks.html"] = (head(
    "Thank You — Reham's Cake Gallery",
    "Your note is on its way to Reham's Cake Gallery in Lynnwood, Washington.",
    "/thanks")
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="sect"><div class="wrap prose center">
  <h1>Thank you — your note is in.</h1>
  <p class="lede">It goes straight to the family at the shop. If it's urgent, call <a href="{PHONE_HREF}">{PHONE}</a> — the phone gets answered faster than the inbox.</p>
  <p><a class="btn" href="/">Back to the shop</a></p>
</div></section>
</main>
{FOOT}''')

# ================= 404 =================
P["404.html"] = (head(
    "Page Not Found — Reham's Cake Gallery",
    "That page isn't here — head back to Reham's Cake Gallery in Lynnwood, Washington.",
    "/404")
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="sect"><div class="wrap prose center">
  <h1>This page slipped into the cookie tin.</h1>
  <p class="lede">We couldn't find what you were looking for. The baklava, though, is exactly where it always is.</p>
  <p><a class="btn" href="/">Back to Reham's Cake Gallery</a></p>
</div></section>
</main>
{FOOT}''')

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
os.makedirs(out, exist_ok=True)
NESTED = {"baklava.html": "sweets/baklava.html", "holiday.html": "sweets/holiday-orders.html"}
for fn, body in P.items():
    fn = NESTED.get(fn, fn)
    dst = os.path.join(out, fn)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w") as f:
        f.write(BUILT + "\n" + body)
    print("wrote", fn, len(body))

# sitemap
urls = ["/", "/story", "/sweets", "/sweets/baklava", "/sweets/holiday-orders", "/contact", "/privacy"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"  <url><loc>{ORIGIN}{u}</loc></url>\n"
sm += "</urlset>\n"
open(os.path.join(out, "sitemap.xml"), "w").write(sm)
print("wrote sitemap.xml")

open(os.path.join(out, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("wrote robots.txt")
print("DONE", len(P), "pages")
