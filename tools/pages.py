"""Writes index.html, info.html and agreement.html so the header and footer always match."""
import re
S = '/home/claude/site/repo/ridgeline-rentals-web/'
TEL = '<a href="tel:+12084731751">(208) 473-1751</a>'
MAIL = '<a href="mailto:trailsiderentalsvernal@gmail.com">trailsiderentalsvernal@gmail.com</a>'

def head(title, desc, extra=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="theme-color" content="#ffffff" />
  <link rel="icon" href="favicon.ico" sizes="any" />
  <link rel="apple-touch-icon" href="apple-touch-icon.png" />
  <link rel="preload" href="assets/fonts/national-park.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="css/site.css" />{extra}
</head>'''

NAV = [('index.html#location', 'Location'), ('index.html#prices', 'Gear and prices'), ('index.html#how-it-works', 'How it works'), ('info.html', 'Before you go')]
def top(cur=''):
    links = lambda extra=[]: ''.join(f'<a href="{(h.replace("index.html", "") if cur == "index.html" else h)}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV + extra)
    return f'''
  <a class="skip" href="#main">Skip to content</a>
  <header>
    <div class="wrap top">
      <a class="top__logo" href="index.html"><img src="assets/logo/trailside-black.svg" width="547" height="363" alt="Trailside Rentals home" /></a>
      <nav aria-label="Main">{links()}</nav>
      {'' if cur == 'index.html' else '<a class="btn" href="book.html">Book gear</a>'}
      <button class="top__menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    </div>
    <nav class="wrap menu" id="menu" aria-label="Menu" hidden>{links([('agreement.html', 'Rental agreement')])}</nav>
  </header>'''

FOOT = '''
  <footer class="foot">
    <div class="wrap">
      <img src="assets/logo/trailside-white.svg" width="547" height="363" alt="Trailside Rentals" loading="lazy" />
      <a href="info.html">Before you go</a>
      <a href="agreement.html">Rental agreement</a>
      <a href="https://www.ashleygorgeviaferrata.com/waiver" target="_blank" rel="noopener">Uintah County waiver</a>
      <a href="mailto:trailsiderentalsvernal@gmail.com">trailsiderentalsvernal@gmail.com</a>
      <span>© <span data-year>2026</span> Randall Ventures LLC</span>
    </div>
  </footer>'''

def img(n, w, h, alt, lazy=True, more=''):
    return f'<img src="assets/site/{n}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""}{more} />'
def fig(cls, n, w, h, alt, cap):
    c = f' class="{cls}"' if cls else ''
    return f'<figure{c}>{img(n, w, h, alt)}<figcaption>{cap}</figcaption></figure>'
def row(id_, im, name, what, p, x):
    return f'''        <a class="row" href="book.html">{img(im, 480, 480, "")}<div><h3>{name}</h3><p class="muted what">{what}</p></div><span class="price" data-price="{id_}">${p}</span><span class="muted extra"><span data-extra="{id_}">${x}</span> each extra day</span><span class="link">Book</span></a>'''

index = head('Trailside Rentals | Via ferrata gear at the Ashley Gorge trailhead, Vernal, Utah',
  'Via ferrata kits in lockers at the Ashley Gorge trailhead near Vernal, Utah. $45 for one or two days. Book online and pick up any time.',
  '''
  <link rel="preload" as="image" href="assets/site/bridge-2000.webp" media="(min-width: 641px)" />
  <meta property="og:title" content="Trailside Rentals" />
  <meta property="og:description" content="Via ferrata gear at the Ashley Gorge trailhead." />
  <meta property="og:image" content="https://trailsideutah.com/assets/photos/og-image.jpg" />''') + f'''
<body>{top('index.html')}
  <main id="main">
    <div class="hero">
    <section class="wrap open">
      <h1>Gear up at the trailhead.</h1>
      <div>
        <p>Via ferrata kits in the Ashley Gorge parking lot. <span data-price="kit">$45</span> for one or two days.</p>
        <a class="btn" href="book.html">Book gear</a>
        <p class="open__when">Vernal, Utah. Opens March 15, 2027.</p>
      </div>
    </section>
    <picture class="open__img">
      <source media="(max-width: 640px)" srcset="assets/site/bridge-tall.webp" width="900" height="1025" />
      <img src="assets/site/bridge-2000.webp" srcset="assets/site/bridge-1200.webp 1200w, assets/site/bridge-2000.webp 2000w" sizes="100vw" width="2000" height="1188" alt="A climber on a long cable bridge, heading toward a red sandstone wall in Ashley Gorge" fetchpriority="high" />
    </picture>
    </div>

    <section class="wrap sec climb">
      <div class="climb__words">
        <h2>Climb North America’s longest public via ferrata.</h2>
        <p>Iron rungs, cable bridges and hanging ladders on the sandstone walls of Ashley Gorge.</p>
      </div>
      {fig('climb__tall', 'traverse', 1100, 1419, 'A climber on a sandstone wall above the gorge, clipped to the cable', 'Traversing under the overhang.')}
      {fig('climb__wide', 'gorge', 1500, 923, 'Ashley Gorge from the top of the route', 'The gorge from the top.')}
    </section>

    <section class="place" id="location">
      <div class="wrap place__in">
        <div class="place__words">
          <h2>Right in the parking lot.</h2>
          <p>Look for the tan lockers. Your code opens your door.</p>
          <dl class="facts">
            <div><dt>Address</dt><dd>7810 N Ashley Springs Rd, Vernal, UT 84078</dd></div>
            <div><dt>Hours</dt><dd>Open 24/7 in season</dd></div>
            <div><dt>Cell service</dt><dd>Verizon and T-Mobile work. AT&amp;T is spotty.</dd></div>
          </dl>
          <a class="link link--pad" href="https://www.google.com/maps/dir/?api=1&amp;destination=7810+N+Ashley+Springs+Rd+Vernal+UT+84078" target="_blank" rel="noopener">Get directions</a>
        </div>
        {img('lockers', 2000, 1300, 'Drawing of the Trailside lockers: three tan cabinets with 64 numbered doors, a keypad in the middle and a brown roof')}
      </div>
    </section>

    <section class="wrap sec" id="prices">
      <div class="gear__head" id="gear">
        <h2>What the kit includes.</h2>
        <p>Helmet, harness and lanyard, inspected between every rental. Prices cover one or two days.</p>
      </div>
      <div class="gear__show">
      <img class="gear__kit" src="assets/site/full-kit-large.webp" width="843" height="900" alt="Full kit: helmet, harness and via ferrata lanyard" loading="lazy" />
      <div class="rows">
{row('kit', 'full-kit', 'Full kit', 'Helmet, harness and via ferrata lanyard', 45, 10)}
{row('lanyard', 'lanyard', 'Lanyard only', 'If you have a climbing helmet and harness', 30, 8)}
{row('helmet', 'helmet', 'Helmet', 'Add one if you’re missing it', 12, 5)}
{row('harness', 'harness', 'Harness', 'Add one if you’re missing it', 12, 5)}
      </div>
      </div>
      <div class="gear__more">
        <div>
          <h3>Climbing with someone?</h3>
          <p>Every pair saves $10, up to two pairs.</p>
          <dl class="pairs"><dt>$80</dt><dd>two full kits</dd><dt>$65</dt><dd>a kit and a lanyard</dd><dt>$50</dt><dd>two lanyards</dd></dl>
        </div>
        <div>
          <h3>Requirements to rent</h3>
          <dl class="reqs">
            <div><dt>90–265 lb</dt><dd>climber weight</dd></div>
            <div><dt>62 in</dt><dd>reach from the ground</dd></div>
            <div><dt>18+</dt><dd>to rent</dd></div>
            <div><dt>14+</dt><dd>to climb, with a parent</dd></div>
          </dl>
        </div>
      </div>
    </section>

    <section class="wrap sec how" id="how-it-works">
      <div>
        <h2>How to secure gear for your trip.</h2>
        <ol class="steps">
          <li><div><h3>Pick your days</h3><p>One to four. You’ll see how many kits are left.</p></div></li>
          <li><div><h3>Choose your gear</h3><p>A kit or a lanyard for each climber.</p></div></li>
          <li><div><h3>Watch and sign</h3><p>A short safety video, then the agreement.</p></div></li>
          <li><div><h3>Pay</h3><p>Apple Pay or card.</p></div></li>
          <li><div><h3>Open your locker</h3><p>Pick up any time on day one. Return by 11:59 pm on your last day.</p></div></li>
        </ol>
      </div>
      {fig('', 'smile', 1100, 1467, 'A climber smiling up from the iron rungs, clipped to the cable', 'Clipped in, a few rungs up.')}
    </section>

    <section class="wrap sec" id="review" aria-label="Review" hidden></section>

    <section class="wrap sec tips">
      {fig('', 'biner', 1300, 975, 'A lanyard carabiner clipped to the steel cable', 'A lanyard on the cable.')}
      <div>
        <h2>Tips and tricks.</h2>
        <h3>Bring gloves</h3>
        <p>The cable is rough, and hot by noon.</p>
        <h3>Two liters of water each</h3>
        <p>Most of the route is in full sun.</p>
        <h3>Start at sunrise</h3>
        <p>It gets busy, even on weekdays.</p>
        <a class="link" href="info.html">Read the full guide</a>
      </div>
    </section>

    <section class="wrap sec">
      <h2>More from the gorge.</h2>
      <div class="pics" tabindex="0" role="group" aria-label="Photos">
        {fig('', 'group', 800, 939, 'Climbers crossing a cable bridge', 'A group on the bridge.')}
        {fig('', 'ladder', 800, 1067, 'A hanging ladder under a rock roof', 'The hanging ladder.')}
        {fig('', 'ridge', 800, 1067, 'A climber on a slab above the trees', 'Walking the slab.')}
        {fig('', 'corner', 800, 1066, 'A climber holding the cable at a corner of the wall', 'Around the corner.')}
        {fig('', 'overlook', 800, 1067, 'The floor of the gorge seen from the wall', 'Looking down.')}
      </div>
    </section>

    <section class="close" id="contact">
      <div class="wrap">
        <h2>See you at the trailhead!</h2>
        <div class="close__do"><a class="btn btn--blue" href="book.html">Book gear</a><p>Call or text {TEL}</p></div>
      </div>
    </section>
  </main>{FOOT}
  <script src="js/config.js"></script>
  <script src="js/site.js"></script>
</body>
</html>
'''
open(S + 'index.html', 'w').write(index)

def grade(sym, name, txt): return f'<li><i aria-hidden="true">{sym}</i><p><strong>{name}</strong><br />{txt}</p></li>'
def q(s, a): return f'<details><summary>{s}</summary><p>{a}</p></details>'
info = head('Before you go | Trailside Rentals', 'What to bring, when to go, route grades, weather and rental rules for the Ashley Gorge via ferrata.') + f'''
<body class="page">{top('info.html')}
  <main id="main" class="wrap">
    <div class="page__head">
      <h1>Before you go.</h1>
      <nav class="jump" aria-label="On this page"><a href="#bring">What to bring</a><a href="#timing">When to go</a><a href="#route">The route</a><a href="#weather">Weather</a><a href="#rental">Your rental</a><a href="#faq">Questions</a></nav>
    </div>

    <section class="g-sec" id="bring">
      <h2>What to bring.</h2>
      <div class="cols">
        <div><h3>Gloves</h3><p>Don’t skip these. The cable is cold early, hot by noon and rough all day. Bike or work gloves are fine.</p></div>
        <div><h3>Two liters of water each</h3><p>There’s none at the trailhead, and most of the route is in full sun.</p></div>
        <div><h3>Food</h3><p>You’ll be out 3 to 8 hours.</p></div>
        <div><h3>Sunscreen and a hat</h3><p>The rock reflects a lot of sun.</p></div>
        <div><h3>Grippy shoes</h3><p>Hiking or approach shoes. No sandals.</p></div>
        <div><h3>A small backpack</h3><p>You need both hands free.</p></div>
      </div>
    </section>

    <section class="g-sec split" id="timing">
      <div>
        <h2>When to go.</h2>
        <p style="margin-top:18px">Get there at sunrise if you can. It gets busy, even on summer weekdays.</p>
        <dl class="pairs2">
          <dt>Route</dt><dd>Sunrise to sunset</dd>
          <dt>Lockers</dt><dd>Open 24/7</dd>
          <dt>Season</dt><dd>March to November</dd>
          <dt>Time needed</dt><dd>3 to 8 hours</dd>
        </dl>
        <h3>Phone service</h3>
        <dl class="pairs2">
          <dt>Verizon</dt><dd>Works</dd>
          <dt>T-Mobile</dt><dd>Works</dd>
          <dt>AT&amp;T</dt><dd>Spotty</dd>
        </dl>
        <p style="margin-top:20px">Save your locker code before you leave town.</p>
      </div>
      {fig('', 'overhang', 900, 1161, 'A climber on the wall with fall color in the gorge below', 'Late light on the traverse.')}
    </section>

    <section class="g-sec" id="route">
      <h2>The route.</h2>
      <p>It’s split into numbered sections joined by hiking trails, so you can pick what fits your group and leave partway. There’s a short practice area near the start.</p>
      <p><a class="link" href="https://www.ashleygorgeviaferrata.com/maps" target="_blank" rel="noopener">See the county’s route maps</a></p>
      <div class="cols" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))" id="grades">
        <div><h3>How hard is it?</h3><ul class="grade">
          {grade('<b class="c1"></b>', '1, novice', 'Mostly walking.')}
          {grade('<b class="c2"></b>', '2, intermediate', 'Some effort. You’re fine with heights.')}
          {grade('<b class="c22"></b><b class="c22"></b>', '3, advanced intermediate', 'Steep and exposed. Not for first-timers.')}
          {grade('<b class="c4"></b>', '4, demanding', 'Takes basic climbing moves.')}
          {grade('<b class="c44"></b><b class="c44"></b>', '5, very hard', 'Takes real upper-body strength.')}
          {grade('<b class="ex">EX</b>', '6, expert', 'Experienced rock climbers only.')}
        </ul></div>
        <div><h3>How easy is it to leave?</h3><ul class="grade">
          {grade('<b class="lt">A</b>', 'Low commitment', 'Short, close to the car, easy ways out.')}
          {grade('<b class="lt">B</b>', 'Medium', 'Longer, with fewer places to stop.')}
          {grade('<b class="lt">C</b>', 'High', 'Remote, with few ways out once you start.')}
        </ul><h3 style="margin-top:36px">First time?</h3><p>Stick to 1s and 2s marked A or B.</p></div>
      </div>
    </section>

    <section class="g-sec" id="weather">
      <h2>Weather and closures.</h2>
      <p>The county closes the route for rain and snow. If you hear thunder, get off the cable. If your day is closed, you get a refund or new dates.</p>
      <div class="wx" id="wx" aria-live="polite"><p class="muted">Loading the forecast.</p></div>
      <p class="muted" style="font-size:15px;margin-top:20px">Forecast from Open-Meteo. <a href="https://forecast.weather.gov/MapClick.php?lat=40.569&amp;lon=-109.615" target="_blank" rel="noopener">National Weather Service</a></p>
    </section>

    <section class="g-sec split" id="rental">
      <div>
        <h2>Your rental.</h2>
        <dl class="pairs2">
          <dt>Pick up</dt><dd>Any time on your first day</dd>
          <dt>Return</dt><dd>By 11:59 pm on your last day</dd>
          <dt>Longest</dt><dd>4 days online. Call us for more.</dd>
          <dt>Late</dt><dd>One day’s rate for each day</dd>
          <dt>Lost</dt><dd>Replacement cost: $50 helmet, $60 harness, $80 lanyard</dd>
        </dl>
      </div>
      <div>
        <h3>With Gear Protection</h3>
        <p style="margin-top:6px"><span data-prot="kit">$8</span> a kit, <span data-prot="lanyard">$5</span> a lanyard. Covers accidental damage, with no card hold. Cancel free until your first day starts.</p>
        <h3 style="margin-top:32px">With a card hold</h3>
        <p style="margin-top:6px"><span data-dep="kit">$150</span> a kit, <span data-dep="lanyard">$80</span> a lanyard, never more than $250. Held on your rental day and released when the gear is back. Cancel free up to 7 days before, then change dates only.</p>
        <p style="margin-top:32px">Neither covers misuse or gear that isn’t returned. <a class="link" href="agreement.html">Read the agreement</a></p>
      </div>
    </section>

    <section class="g-sec" id="faq">
      <h2>Questions.</h2>
      <div class="faq">
        {q('Do I need climbing experience?', 'No. You do need to be comfortable with heights and fit enough for a long day of hiking and ladders.')}
        {q('Who can climb?', 'Climbers must weigh 90 to 265 lb and reach at least 62 inches. You must be 18 to rent. Ages 14 to 17 can climb with a parent or guardian who stays with them.')}
        {q('Can I bring some of my own gear?', 'Yes. Rent only what you’re missing. Your own gear must be certified for climbing.')}
        {q('Do I still need the county waiver?', 'Yes. Every climber signs Uintah County’s waiver as well as our agreement. <a href="https://www.ashleygorgeviaferrata.com/waiver" target="_blank" rel="noopener">Sign it here</a> before your trip.')}
        {q('What if the locker won’t open?', f'Call or text {TEL}. Have your booking code ready.')}
        {q('Can I cancel or change my dates?', 'With Gear Protection, cancel for a full refund until your first day starts. With a card hold, cancel free up to 7 days before. After that you can change your dates.')}
      </div>
      <p>Anything else? Call or text {TEL} or email {MAIL}.</p>
    </section>
    <p style="padding:72px 0 112px"><a class="btn" href="book.html">Book gear</a></p>
  </main>{FOOT}
  <script src="js/config.js"></script>
  <script src="js/site.js"></script>
  <script src="js/info.js"></script>
</body>
</html>
'''
open(S + 'info.html', 'w').write(info)

agree = head('Rental agreement | Trailside Rentals', 'Read the Trailside Rentals rental agreement before you book.') + f'''
<body class="page">{top('agreement.html')}
  <main id="main" class="wrap">
    <div class="page__head">
      <h1>Rental agreement.</h1>
      <p>Every adult signs this when booking.</p>
      <p><a class="link" href="assets/Trailside_Rentals_Rental_Agreement.docx" download>Download a Word copy</a></p>
    </div>
    <article class="doc" id="doc"></article>
    <p style="padding:56px 0 112px"><a class="btn" href="book.html">Book gear</a></p>
  </main>{FOOT}
  <script src="js/config.js"></script>
  <script src="js/agreement.js"></script>
  <script src="js/site.js"></script>
  <script>document.getElementById("doc").innerHTML = window.TrailsideAgreement.render();</script>
</body>
</html>
'''
open(S + 'agreement.html', 'w').write(agree)
