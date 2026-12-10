"""Builds the Bumper landing/support pages (English at the root, Norwegian in nb/). Run: python3 generate.py
App Store Connect: support/marketing URL https://knudegaard.no/bumper/, privacy URL https://knudegaard.no/bumper/privacy.html
The privacy pages (privacy.html, nb/personvern.html) are hand-written."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = {
'en': dict(lang='en', p='', other='nb/', priv='privacy.html', title='Bumper – gentle home workouts, water and easy meals',
  desc='A retired crash test dummy helps you move, drink and eat a little better. Short home sessions, no calories, no pressure. For iPhone and Apple Watch.',
  nav_support='Support', nav_priv='Privacy',
  h1a='Move a little.', h1b='Gently.',
  lead='Bumper is a retired crash test dummy who has taken up gentle exercise. Short tests at home, water that follows your day and simple food – without numbers, streaks or pressure.',
  cta='Download on the App Store', note='For iPhone and Apple Watch · Free with optional Premium · No ads',
  promises=[('No calories','No counting, no weighing, no scores.'),('No streaks to lose','Skip a day. Bumper just says hi.'),('No ads, no tracking','No account. Everything stays on your iPhone.'),('Made for beginners','Starts very gently, many moves with a chair.')],
  feats_h='What’s inside', feats_sub='Small things, every day.',
  feats=[('Daily test','A few easy moves at home. Bumper shows every move and adjusts the next test to how it felt.'),('Water that follows your day','A glass in the morning, at lunch, at dinner and in between – and a cheers from Bumper.'),('The plate','Tap veggies, protein and carbs after a meal. No calories, ever.'),('Bumper’s Kitchen','300 simple recipes, drawn instead of photographed. Cook along step by step.'),('Get outside','Walks, runs, bike rides and hikes on a map. Works with Apple Health.'),('Apple Watch and widgets','Water and today’s test on your wrist and Home Screen.')],
  plans_h='Free, with optional Premium', plans_sub='Everything you use every day is free.',
  free_h='Free', free_per='Forever', free=['Daily tests and check-ins','Water, plate and outdoor activities','A selection of recipes and programs','Badges, widgets and reminders'],
  paid_h='Bumper Premium', paid_per='Monthly or yearly · 1 week free on yearly', paid=['The whole kitchen: 300 recipes','Every extra program','Sessions on Apple Watch','Your full history and fancy hats for Bumper'],
  faq_h='Support', faq_sub='Questions people often ask.',
  faq=[('How do I restore Premium?','Open the <strong>Bumper</strong> tab, tap <strong>Unlock Premium</strong> and then <strong>Restore</strong>. Use the same Apple ID you subscribed with.'),
       ('How do I cancel my subscription?','Open <strong>Settings</strong> on your iPhone, tap your name › <strong>Subscriptions</strong> › <strong>Bumper</strong>, and tap <strong>Cancel Subscription</strong>. Cancel at least 24 hours before the period ends to avoid renewal.'),
       ('Where is my data stored?','Only on your iPhone (and Apple Watch, and Apple Health if you connect it). There are no accounts and nothing is sent to us. Your data moves to a new iPhone with your normal backup.'),
       ('How do I connect Apple Health?','Open the <strong>Bumper</strong> tab › <strong>Settings</strong> and tap <strong>Connect Apple Health</strong>. You can change access any time in the Health app.'),
       ('Is Bumper medical advice?','No. Bumper is for gentle everyday movement. If you have a health condition, talk to your doctor before starting a new exercise routine.')],
  more='Something else?', more_sub='Tell us which iPhone and iOS version you have, and we will get back to you.', contact='Contact support',
  contact_url='https://knudegaard.no/en/?app=bumper#kontakt', home='https://knudegaard.no/en/', from_='An app from'),
'nb': dict(lang='nb', p='../', other='../', priv='personvern.html', title='Bumper – rolig trening hjemme, vann og enkel mat',
  desc='En pensjonert kollisjonsdukke hjelper deg å bevege deg, drikke og spise litt bedre. Korte økter hjemme, ingen kalorier, ikke noe press. For iPhone og Apple Watch.',
  nav_support='Hjelp', nav_priv='Personvern',
  h1a='Beveg deg litt.', h1b='Rolig.',
  lead='Bumper er en pensjonert kollisjonsdukke som har begynt med rolig trening. Korte tester hjemme, vann som følger dagen og enkel mat – uten tall, rekker eller press.',
  cta='Last ned i App Store', note='For iPhone og Apple Watch · Gratis med valgfri Premium · Ingen reklame',
  promises=[('Ingen kalorier','Ingen telling, ingen veiing, ingen poeng.'),('Ingen rekker å miste','Hopper du over en dag, sier Bumper bare hei.'),('Ingen reklame eller sporing','Ingen konto. Alt blir på iPhonen din.'),('Laget for nybegynnere','Starter veldig rolig, mange bevegelser med stol.')],
  feats_h='Dette får du', feats_sub='Små ting, hver dag.',
  feats=[('Dagens test','Noen enkle bevegelser hjemme. Bumper viser hver bevegelse og tilpasser neste test etter hvordan det kjentes.'),('Vann som følger dagen','Et glass om morgenen, til lunsj, til middag og innimellom – og en skål fra Bumper.'),('Tallerkenen','Trykk på grønt, protein og karbo etter et måltid. Aldri kalorier.'),('Bumpers kjøkken','300 enkle oppskrifter, tegnet i stedet for fotografert. Lag maten steg for steg.'),('Kom deg ut','Gåturer, løpeturer, sykkelturer og fjellturer på kart. Fungerer med Apple Helse.'),('Apple Watch og widgeter','Vann og dagens test på håndleddet og Hjem-skjermen.')],
  plans_h='Gratis, med valgfri Premium', plans_sub='Alt du bruker hver dag er gratis.',
  free_h='Gratis', free_per='For alltid', free=['Daglige tester og innsjekk','Vann, tallerken og aktiviteter ute','Et utvalg oppskrifter og programmer','Merker, widgeter og påminnelser'],
  paid_h='Bumper Premium', paid_per='Månedlig eller årlig · 1 uke gratis på årlig', paid=['Hele kjøkkenet: 300 oppskrifter','Alle ekstraprogrammer','Økter på Apple Watch','Hele historikken og fine hatter til Bumper'],
  faq_h='Hjelp', faq_sub='Spørsmål folk ofte stiller.',
  faq=[('Hvordan gjenoppretter jeg Premium?','Åpne fanen <strong>Bumper</strong>, trykk <strong>Lås opp Premium</strong> og så <strong>Gjenopprett</strong>. Bruk samme Apple-ID som du abonnerte med.'),
       ('Hvordan sier jeg opp abonnementet?','Åpne <strong>Innstillinger</strong> på iPhonen, trykk på navnet ditt › <strong>Abonnementer</strong> › <strong>Bumper</strong>, og trykk <strong>Avslutt abonnement</strong>. Si opp minst 24 timer før perioden er slutt for å unngå fornyelse.'),
       ('Hvor lagres dataene mine?','Bare på iPhonen din (og Apple Watch, og Apple Helse hvis du kobler til). Det finnes ingen konto, og ingenting sendes til oss. Dataene flytter med til ny iPhone via vanlig sikkerhetskopi.'),
       ('Hvordan kobler jeg til Apple Helse?','Åpne fanen <strong>Bumper</strong> › <strong>Innstillinger</strong> og trykk <strong>Koble til Apple Helse</strong>. Du kan endre tilgangen når som helst i Helse-appen.'),
       ('Er Bumper medisinske råd?','Nei. Bumper er for rolig hverdagsbevegelse. Har du helseplager, snakk med legen før du begynner med ny trening.')],
  more='Noe annet?', more_sub='Fortell hvilken iPhone og iOS-versjon du har, så svarer vi deg.', contact='Kontakt oss',
  contact_url='https://knudegaard.no/?app=bumper#kontakt', home='https://knudegaard.no/', from_='En app fra'),
}
BASE='https://knudegaard.no/bumper/'
def page(t):
    p=t['p']; url=BASE if t['lang']=='en' else BASE+'nb/'
    li=lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#141518">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="nb" href="{BASE}nb/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/icon-256.png">
<link rel="icon" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css?v=1">
</head>
<body>
<nav class="wrap"><div class="bar">
  <a class="logo" href="./"><img src="{p}assets/icon-256.png" alt="">Bumper</a>
  <div class="links">
    <a href="#support">{t['nav_support']}</a>
    <a class="hide-xs" href="{t['priv']}">{t['nav_priv']}</a>
    <span class="langs"><a href="{p if t['lang']=='nb' else './'}" {'aria-current="page" ' if t['lang']=='en' else ''}lang="en">EN</a> <a href="{'./' if t['lang']=='nb' else 'nb/'}" {'aria-current="page" ' if t['lang']=='nb' else ''}lang="nb">NO</a></span>
  </div>
</div></nav>

<main class="wrap">
  <header class="hero">
    <img class="hero-icon" src="{p}assets/icon-256.png" alt="">
    <h1>{t['h1a']} <span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><a class="cta" href="https://apps.apple.com/app/id6845032893">{t['cta']}</a></div>
    <p class="note">{t['note']}</p>
  </header>

  <div class="promises">
{''.join(f'      <div class="promise glass"><div class="tick">✓</div><div><b>{a}</b><span>{b}</span></div></div>{chr(10)}' for a,b in t['promises'])}  </div>

  <section>
    <h2>{t['feats_h']}</h2>
    <p class="sub">{t['feats_sub']}</p>
    <div class="grid">
{''.join(f'      <div class="card glass"><h3>{a}</h3><p>{b}</p></div>{chr(10)}' for a,b in t['feats'])}    </div>
  </section>

  <section>
    <h2>{t['plans_h']}</h2>
    <p class="sub">{t['plans_sub']}</p>
    <div class="plus">
      <div class="tier glass"><h3>{t['free_h']}</h3><p class="per">{t['free_per']}</p><ul>{li(t['free'])}</ul></div>
      <div class="tier best glass"><h3>{t['paid_h']}</h3><p class="per">{t['paid_per']}</p><ul>{li(t['paid'])}</ul></div>
    </div>
  </section>

  <section id="support">
    <h2>{t['faq_h']}</h2>
    <p class="sub">{t['faq_sub']}</p>
    <div class="faq">
{''.join(f'      <details><summary>{a}</summary><p>{b}</p></details>{chr(10)}' for a,b in t['faq'])}      <div class="contact glass"><b>{t['more']}</b><span>{t['more_sub']}</span><a class="cta" href="{t['contact_url']}">{t['contact']}</a></div>
    </div>
  </section>
</main>

<footer class="wrap">
  <div class="links">
    <a href="#support">{t['nav_support']}</a>
    <a href="{t['priv']}">{t['nav_priv']}</a>
  </div>
  © 2026 Bumper · {t['from_']} <a href="{t['home']}">Knudegaard Apps</a>
</footer></body>
</html>
'''
open('index.html','w').write(page(T['en']))
os.makedirs('nb',exist_ok=True); open('nb/index.html','w').write(page(T['nb']))
print('ok')
