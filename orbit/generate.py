"""Builds the Orbit: TV Remote pages (English at the root, Norwegian in nb/). Run: python3 generate.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = 'https://knudegaard.no/orbit/'
UPDATED = {'en': '2 December 2026', 'nb': '2. desember 2026'}
BRANDS = ['Samsung', 'LG', 'Google TV', 'Android TV', 'Sony', 'Philips', 'Panasonic', 'Roku', 'Vizio', 'Fire TV', 'Apple TV']

T = {
'en': dict(
    lang='en', p='', locale='en_US',
    pages=dict(index='index.html', support='support.html', privacy='privacy.html', terms='terms.html'),
    other_pages=dict(index='nb/', support='nb/hjelp.html', privacy='nb/personvern.html', terms='nb/vilkar.html'),
    nav_feat='Features', nav_pro='Pro', nav_support='Support', nav_privacy='Privacy', nav_terms='Terms of Use', nav_home='Home',
    title='Orbit: TV Remote – one remote for every TV. No subscription, no ads.',
    desc='Orbit turns your iPhone into a remote for Samsung, LG, Google TV, Sony, Philips, Panasonic, Roku, Vizio, Fire TV and Apple TV. No subscription, no ads, no tracking.',
    h1a='One remote', h1b='for every TV.',
    lead='Orbit finds the TVs on your Wi-Fi and turns your iPhone into a fast, beautiful remote. Swipe, type, open apps and run whole movie nights with one tap.',
    cta='Coming soon to the App Store', note='No subscription · No ads · No tracking',
    promises=[('No subscription', 'Other TV remote apps charge every week. Orbit Pro is one purchase, for good.'),
              ('No ads', 'Not on the remote, not between buttons, not anywhere.'),
              ('Works right away', 'No account and no setup. Open the app and pick your TV.'),
              ('Private', 'Orbit talks straight to your TV on your own Wi-Fi. Nothing goes through our servers.')],
    brands_h='Works with your TV', brands_sub='Orbit speaks each brand’s own language over Wi-Fi. No infrared needed.',
    feat_h='Made for the couch', feat_sub='Everything a remote should do, and a few things it never could.',
    feats=[('🪐', 'The orbit ring', 'A big, glowing direction ring with OK in the middle. Easy to hit without looking.'),
           ('👆', 'Touchpad', 'Prefer swiping? Switch to the touchpad and glide through menus like on Apple TV.'),
           ('⌨️', 'Type from your phone', 'Search for films and enter passwords with the iPhone keyboard, not letter by letter.'),
           ('📺', 'Open apps', 'Jump straight to the apps on your TV. Pin your favourites to the quick row.'),
           ('🔁', 'Reconnects by itself', 'Come back to the app and Orbit is already connected again.'),
           ('⚡', 'Wake the TV', 'Turns on TVs that support Wake-on-LAN, even from standby.')],
    pro_h='Orbit Pro', pro_sub='The remote is free. Pro adds the extras, for a single payment.',
    free_t='Free', free_per='A complete remote',
    free=['All supported TV brands', 'Orbit ring and touchpad', 'Keyboard from your phone', 'Open and pin apps', 'Volume, channels and playback'],
    pro_t='Pro', pro_per='One-time purchase · no subscription',
    pro=['Scenes <span>(turn on, open Netflix, pick a profile …)</span>', 'Your own home screen with tiles', 'Mini remote in the Dynamic Island', 'Apple Watch remote',
         'Control Center and Lock Screen buttons', 'Siri and Shortcuts', 'Family Sharing'],
    footer='Made in Norway by', company='Knudegaard Apps',
),
'nb': dict(
    lang='nb', p='../', locale='nb_NO',
    pages=dict(index='index.html', support='hjelp.html', privacy='personvern.html', terms='vilkar.html'),
    other_pages=dict(index='../', support='../support.html', privacy='../privacy.html', terms='../terms.html'),
    nav_feat='Funksjoner', nav_pro='Pro', nav_support='Hjelp', nav_privacy='Personvern', nav_terms='Vilkår', nav_home='Forside',
    title='Orbit: TV-fjernkontroll – én fjernkontroll for alle TV-er. Uten abonnement og reklame.',
    desc='Orbit gjør iPhonen til fjernkontroll for Samsung, LG, Google TV, Sony, Philips, Panasonic, Roku, Vizio, Fire TV og Apple TV. Uten abonnement, reklame eller sporing.',
    h1a='Én fjernkontroll', h1b='for alle TV-er.',
    lead='Orbit finner TV-ene på wifien din og gjør iPhonen til en rask og lekker fjernkontroll. Sveip, skriv, åpne apper og start hele filmkvelden med ett trykk.',
    cta='Kommer snart i App Store', note='Uten abonnement · Uten reklame · Uten sporing',
    promises=[('Uten abonnement', 'Andre fjernkontrollapper tar betalt hver uke. Orbit Pro er ett kjøp, for alltid.'),
              ('Uten reklame', 'Ikke på fjernkontrollen, ikke mellom knappene, ingen steder.'),
              ('Virker med en gang', 'Ingen konto og ikke noe oppsett. Åpne appen og velg TV-en.'),
              ('Privat', 'Orbit snakker rett med TV-en på ditt eget wifi. Ingenting går via våre servere.')],
    brands_h='Virker med TV-en din', brands_sub='Orbit snakker hvert merkes eget språk over wifi. Ingen infrarød trengs.',
    feat_h='Laget for sofaen', feat_sub='Alt en fjernkontroll skal gjøre, og litt den aldri kunne.',
    feats=[('🪐', 'Orbit-ringen', 'En stor, lysende retningsring med OK i midten. Lett å treffe uten å se.'),
           ('👆', 'Styreflate', 'Liker du å sveipe? Bytt til styreflaten og gli gjennom menyene som på Apple TV.'),
           ('⌨️', 'Skriv fra telefonen', 'Søk etter filmer og skriv passord med iPhone-tastaturet, ikke bokstav for bokstav.'),
           ('📺', 'Åpne apper', 'Hopp rett til appene på TV-en. Fest favorittene til hurtigraden.'),
           ('🔁', 'Kobler til av seg selv', 'Kom tilbake til appen, så er Orbit allerede koblet til igjen.'),
           ('⚡', 'Slå på TV-en', 'Slår på TV-er som støtter Wake-on-LAN, også fra hvilemodus.')],
    pro_h='Orbit Pro', pro_sub='Fjernkontrollen er gratis. Pro gir deg ekstrafunksjonene, for én betaling.',
    free_t='Gratis', free_per='En komplett fjernkontroll',
    free=['Alle TV-merkene som støttes', 'Orbit-ring og styreflate', 'Tastatur fra telefonen', 'Åpne og feste apper', 'Volum, kanaler og avspilling'],
    pro_t='Pro', pro_per='Engangskjøp · ingen abonnement',
    pro=['Scener <span>(slå på, åpne Netflix, velg profil …)</span>', 'Din egen hjemskjerm med fliser', 'Minifjernkontroll i Dynamic Island', 'Fjernkontroll på Apple Watch',
         'Knapper i Kontrollsenter og på låseskjermen', 'Siri og Snarveier', 'Familiedeling'],
    footer='Laget i Norge av', company='Knudegaard Apps',
),
}


def head(t, title, desc, page):
    p = t['p']
    en_url = BASE + ('' if page == 'index' else T['en']['pages'][page])
    nb_url = BASE + 'nb/' + ('' if page == 'index' else T['nb']['pages'][page])
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}assets/icon-512.png">
<meta property="og:locale" content="{t['locale']}">
<meta name="theme-color" content="#1a0f33">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="nb" href="{nb_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<link rel="icon" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css?v=1">
</head>
<body>
'''


def nav(t, page):
    pg = t['pages']
    cur = lambda k: ' aria-current="page"' if k == page else ''
    extra = ''
    if page == 'index':
        extra = f'<a class="hide-sm" href="#features">{t["nav_feat"]}</a>\n    <a class="hide-sm" href="#pro">{t["nav_pro"]}</a>\n    '
    en_cur = ' aria-current="page"' if t['lang'] == 'en' else ''
    nb_cur = ' aria-current="page"' if t['lang'] == 'nb' else ''
    other = t['other_pages'][page]
    here = pg[page] if page != 'index' else './'
    en_link = other if t['lang'] == 'nb' else here
    nb_link = other if t['lang'] == 'en' else here
    return f'''<nav class="wrap"><div class="bar">
  <a class="logo" href="./"><img src="{t['p']}assets/icon-256.png" alt="">Orbit</a>
  <div class="links">
    {extra}<a href="{pg['support']}"{cur('support')}>{t['nav_support']}</a>
    <a class="hide-xs" href="{pg['privacy']}"{cur('privacy')}>{t['nav_privacy']}</a>
    <span class="langs"><a href="{en_link}"{en_cur} lang="en">EN</a> <a href="{nb_link}"{nb_cur} lang="nb">NO</a></span>
  </div>
</div></nav>
'''


def footer(t, page):
    pg = t['pages']
    links = [('index', './', t['nav_home']), ('support', pg['support'], t['nav_support']),
             ('privacy', pg['privacy'], t['nav_privacy']), ('terms', pg['terms'], t['nav_terms'])]
    ls = '\n    '.join(f'<a href="{h}">{n}</a>' for k, h, n in links if k != page)
    return f'''
<footer class="wrap">
  <div class="links">
    {ls}
  </div>
  © 2026 Orbit · {t['footer']} <a href="https://knudegaard.no/{'' if t['lang'] == 'nb' else 'en/'}">{t['company']}</a>
  <p style="font-size:12px;opacity:.7;margin-top:10px">{TRADEMARK[t['lang']]}</p>
</footer>
</body>
</html>
'''


TRADEMARK = {
    'en': 'Orbit is not affiliated with or endorsed by any TV maker or streaming service. Brand names belong to their owners and are used only to say which TVs Orbit works with.',
    'nb': 'Orbit er ikke tilknyttet eller godkjent av noen TV-produsent eller strømmetjeneste. Merkenavnene tilhører eierne og brukes bare for å si hvilke TV-er Orbit virker med.',
}


def index(t):
    p = t['p']
    promises = '\n      '.join(f'<div class="promise glass"><div class="tick">✓</div><div><b>{a}</b><span>{b}</span></div></div>' for a, b in t['promises'])
    feats = '\n      '.join(f'<div class="card glass"><div class="ic" aria-hidden="true">{e}</div><h3>{a}</h3><p>{b}</p></div>' for e, a, b in t['feats'])
    brands = ''.join(f'<span>{b}</span>' for b in BRANDS)
    free = ''.join(f'<li>{x}</li>' for x in t['free'])
    pro = ''.join(f'<li>{x}</li>' for x in t['pro'])
    return head(t, t['title'], t['desc'], 'index') + nav(t, 'index') + f'''
<main class="wrap">
  <header class="hero">
    <img class="appicon" src="{p}assets/icon-512.png" width="132" height="132" alt="Orbit">
    <h1>{t['h1a']}<br><span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <span class="cta soon">{t['cta']}</span>
    <p class="note">{t['note']}</p>
  </header>

  <section>
    <div class="promises">
      {promises}
    </div>
  </section>

  <section id="brands">
    <h2>{t['brands_h']}</h2>
    <p class="sub">{t['brands_sub']}</p>
    <div class="brands">{brands}</div>
  </section>

  <section id="features">
    <h2>{t['feat_h']}</h2>
    <p class="sub">{t['feat_sub']}</p>
    <div class="grid">
      {feats}
    </div>
  </section>

  <section id="pro">
    <h2>{t['pro_h']}</h2>
    <p class="sub">{t['pro_sub']}</p>
    <div class="plus">
      <div class="tier glass">
        <h3>{t['free_t']}</h3>
        <div class="per">{t['free_per']}</div>
        <ul>{free}</ul>
      </div>
      <div class="tier glass best">
        <h3><span class="crown">✦ {t['pro_t']}</span></h3>
        <div class="per">{t['pro_per']}</div>
        <ul>{pro}</ul>
      </div>
    </div>
  </section>
</main>
''' + footer(t, 'index')


def doc(t, page, title, desc, body):
    return head(t, f'{title} – Orbit: TV Remote', desc, page) + nav(t, page) + f'''
<main class="wrap">
  <article class="doc glass">
{body}
  </article>
</main>
''' + footer(t, page)


CONTACT = {'en': 'https://knudegaard.no/en/?app=orbit#kontakt', 'nb': 'https://knudegaard.no/?app=orbit#kontakt'}

SUPPORT = {
'en': ('Support', 'Help with Orbit: TV Remote: finding your TV, pairing, apps, scenes, Pro and contact.', f'''    <h1>Support</h1>
    <p class="meta">We read every message and usually reply within a day or two.</p>
    <p class="summary">Write to us through the <a href="{CONTACT['en']}">contact form</a>. Tell us your iPhone model, iOS version, the brand and model of your TV and what happened. A screenshot helps a lot.</p>

    <h2>Getting connected</h2>
    <details><summary>Orbit doesn't find my TV</summary><p>Your iPhone and TV must be on the same Wi-Fi network, and the TV must be on (or in a standby mode that keeps Wi-Fi on). Check that Orbit is allowed to use the local network in Settings → Privacy &amp; Security → Local Network. Guest networks and some mesh or business routers block devices from seeing each other. If it still doesn't show up, tap “Add by IP” and type the TV's IP address, which you'll find in the TV's network settings.</p></details>
    <details><summary>The TV asks me to allow or enter a code</summary><p>The first time, most TVs ask whether to allow a new remote (Samsung, LG, Philips, Vizio, Panasonic) or show a PIN code to type into Orbit (Sony, Google TV, Apple TV). Accept it with the TV's own remote. After that, Orbit connects without asking.</p></details>
    <details><summary>Which TVs work?</summary><p>Smart TVs from Samsung (Tizen), LG (webOS), Sony, Philips (Android TV), Panasonic, Vizio (SmartCast), Roku TVs and players, Google TV and Android TV, Amazon Fire TV, and Apple TV. Very old TVs without network control are not supported.</p></details>
    <details><summary>Fire TV needs ADB debugging</summary><p>On Fire TV, go to Settings → My Fire TV → Developer options and turn on ADB debugging. Then accept the connection on the TV the first time Orbit connects.</p></details>
    <details><summary>Orbit can't turn my TV on</summary><p>A TV that is fully off can't hear the network. Many TVs can be woken over Wi-Fi or cable (Wake-on-LAN): turn on settings like “Turn on with mobile”, “Network standby” or “Remote start” on the TV. Orbit remembers the TV's network address and uses it to wake it.</p></details>

    <h2>Using Orbit</h2>
    <details><summary>Ring or touchpad?</summary><p>Tap the toggle at the bottom right of the ring to switch. On the touchpad, swipe to move and tap to select. A long swipe moves several steps.</p></details>
    <details><summary>Not all my apps show up</summary><p>Some TVs share their whole app list, others only let us open apps we know about. On those, Orbit shows the most popular apps. Long-press an app to pin it to the quick row.</p></details>
    <details><summary>Why don't I see real app logos?</summary><p>Orbit only shows app icons that your TV gives us. When the TV doesn't share icons, you'll see a coloured letter instead.</p></details>

    <h2>Orbit Pro</h2>
    <details><summary>What does Pro include?</summary><p>Scenes, your own home screen with tiles, the mini remote in the Dynamic Island, the Apple Watch remote, Control Center and Lock Screen buttons, and Siri and Shortcuts. It is a single payment, not a subscription, and Orbit never shows ads either way.</p></details>
    <details><summary>How do scenes work?</summary><p>A scene is a list of steps Orbit runs for you, like “turn on the TV, open Netflix, pick the second profile, volume down”. Profiles are picked by their place from the left, because no TV lets apps read profile names.</p></details>
    <details><summary>I bought Pro but it's not active</summary><p>Open Orbit Pro and tap “Restore Purchase”. Make sure you're signed in with the same Apple Account you used to buy it. If the purchase is waiting for approval (Ask to Buy), it turns on as soon as it's approved.</p></details>
    <details><summary>Can my family use it?</summary><p>Yes. With Family Sharing turned on, family members can restore Pro on their own devices.</p></details>
    <details><summary>How do I get a refund?</summary><p>Purchases are handled by Apple. Request a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>

    <h2>Data</h2>
    <details><summary>Do my TVs and scenes follow me to my iPad?</summary><p>Yes, if iCloud is on for Orbit. Your saved TVs, scenes and home screen sync through your own iCloud account. Pairing keys stay on each device, so a new device may ask the TV once more.</p></details>
    <details><summary>What do you know about me?</summary><p>Nothing. Orbit has no accounts and sends no data to us. Read the <a href="privacy.html">privacy policy</a> for details.</p></details>'''),
'nb': ('Hjelp', 'Hjelp med Orbit: finne TV-en, paring, apper, scener, Pro og kontakt.', f'''    <h1>Hjelp</h1>
    <p class="meta">Vi leser alle meldinger og svarer vanligvis innen en dag eller to.</p>
    <p class="summary">Skriv til oss via <a href="{CONTACT['nb']}">kontaktskjemaet</a>. Fortell hvilken iPhone og iOS-versjon du har, merke og modell på TV-en og hva som skjedde. Et skjermbilde hjelper mye.</p>

    <h2>Komme i gang</h2>
    <details><summary>Orbit finner ikke TV-en min</summary><p>iPhonen og TV-en må være på samme wifi, og TV-en må være på (eller i en hvilemodus som holder wifi på). Sjekk at Orbit får bruke lokalnettverket under Innstillinger → Personvern og sikkerhet → Lokalnettverk. Gjestenett og noen mesh- eller bedriftsrutere hindrer enheter i å se hverandre. Vises den fortsatt ikke, trykk «Legg til med IP» og skriv inn IP-adressen til TV-en, som du finner i nettverksinnstillingene på TV-en.</p></details>
    <details><summary>TV-en ber meg godta eller skrive en kode</summary><p>Første gang spør de fleste TV-er om de skal godta en ny fjernkontroll (Samsung, LG, Philips, Vizio, Panasonic), eller viser en PIN-kode du skriver inn i Orbit (Sony, Google TV, Apple TV). Godta med TV-ens egen fjernkontroll. Etterpå kobler Orbit til uten å spørre.</p></details>
    <details><summary>Hvilke TV-er virker?</summary><p>Smart-TV-er fra Samsung (Tizen), LG (webOS), Sony, Philips (Android TV), Panasonic, Vizio (SmartCast), Roku-TV-er og -spillere, Google TV og Android TV, Amazon Fire TV og Apple TV. Svært gamle TV-er uten nettverksstyring støttes ikke.</p></details>
    <details><summary>Fire TV trenger ADB-feilsøking</summary><p>På Fire TV går du til Innstillinger → Min Fire TV → Utvikleralternativer og slår på ADB-feilsøking. Godta så tilkoblingen på TV-en første gang Orbit kobler til.</p></details>
    <details><summary>Orbit får ikke slått på TV-en</summary><p>En TV som er helt av, hører ikke nettverket. Mange TV-er kan vekkes over wifi eller kabel (Wake-on-LAN): slå på innstillinger som «Slå på med mobil», «Nettverksventemodus» eller «Fjernstart» på TV-en. Orbit husker nettverksadressen til TV-en og bruker den til å vekke den.</p></details>

    <h2>Bruke Orbit</h2>
    <details><summary>Ring eller styreflate?</summary><p>Trykk på bryteren nederst til høyre for ringen for å bytte. På styreflaten sveiper du for å flytte og trykker for å velge. Et langt sveip flytter flere steg.</p></details>
    <details><summary>Ikke alle appene mine vises</summary><p>Noen TV-er deler hele applisten, andre lar oss bare åpne apper vi kjenner til. På dem viser Orbit de mest populære appene. Hold inne på en app for å feste den til hurtigraden.</p></details>
    <details><summary>Hvorfor ser jeg ikke ekte app-logoer?</summary><p>Orbit viser bare app-ikoner som TV-en selv gir oss. Når TV-en ikke deler ikoner, ser du en farget bokstav i stedet.</p></details>

    <h2>Orbit Pro</h2>
    <details><summary>Hva får jeg med Pro?</summary><p>Scener, din egen hjemskjerm med fliser, minifjernkontrollen i Dynamic Island, fjernkontroll på Apple Watch, knapper i Kontrollsenter og på låseskjermen, og Siri og Snarveier. Det er én betaling, ikke et abonnement, og Orbit viser aldri reklame uansett.</p></details>
    <details><summary>Hvordan virker scener?</summary><p>En scene er en liste med steg Orbit gjør for deg, som «slå på TV-en, åpne Netflix, velg profil nummer to, skru ned volumet». Profiler velges etter plassen fra venstre, fordi ingen TV lar apper lese profilnavnene.</p></details>
    <details><summary>Jeg har kjøpt Pro, men det er ikke aktivt</summary><p>Åpne Orbit Pro og trykk «Gjenopprett kjøp». Du må være logget inn med samme Apple-konto som du kjøpte med. Venter kjøpet på godkjenning (Spør om kjøp), slås det på så snart det er godkjent.</p></details>
    <details><summary>Kan familien min bruke det?</summary><p>Ja. Med Familiedeling slått på kan familiemedlemmer gjenopprette Pro på sine egne enheter.</p></details>
    <details><summary>Hvordan får jeg pengene tilbake?</summary><p>Kjøp håndteres av Apple. Be om refusjon på <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>

    <h2>Data</h2>
    <details><summary>Følger TV-ene og scenene med til iPaden?</summary><p>Ja, hvis iCloud er på for Orbit. Lagrede TV-er, scener og hjemskjermen synkroniseres gjennom din egen iCloud-konto. Paringsnøkler blir på hver enhet, så en ny enhet kan be TV-en om lov én gang til.</p></details>
    <details><summary>Hva vet dere om meg?</summary><p>Ingenting. Orbit har ingen kontoer og sender ingen data til oss. Les <a href="personvern.html">personvernerklæringen</a> for detaljer.</p></details>'''),
}

PRIVACY = {
'en': ('Privacy Policy', 'We collect no personal data from Orbit: TV Remote. No accounts, no ads and no tracking.', f'''    <h1>Privacy Policy</h1>
    <p class="meta">Effective {UPDATED['en']}</p>
    <p class="summary"><b>In short:</b> We collect no personal data from Orbit. There are no accounts, no ads, no analytics and no tracking. Orbit talks directly to the TVs on your own Wi-Fi network. Nothing you do in Orbit passes through servers of ours. Your TVs, scenes and settings are stored on your device and, if you use iCloud, in your own iCloud account.</p>

    <h2>Who we are</h2>
    <p>Orbit: TV Remote is an app for iPhone, iPad and Apple Watch made by Knudegaard Apps (org. no. 938 917 523), Eineråsen 21D, 4790 Lillesand, Norway. In this policy “we” means Knudegaard Apps. You can reach us through our <a href="{CONTACT['en']}">contact form</a>.</p>

    <h2>Data we collect</h2>
    <p>None. Orbit has no user accounts and no servers of ours that receive your data. We have added no analytics, advertising, crash-reporting or tracking tools, and we do not track you across apps or websites.</p>

    <h2>Your local network</h2>
    <p>To find and control your TVs, Orbit asks iOS for permission to use the local network. It then looks for TVs on your Wi-Fi and sends commands, text you type for the TV and app launches straight from your device to the TV. This traffic stays inside your home network. The TV itself, and the apps on it, are run by the TV maker and the streaming services under their own privacy policies.</p>

    <h2>Stored on your device</h2>
    <p>Orbit stores the TVs you have used (name, model, IP address and network hardware address for turning them on), the pairing keys or codes your TVs give it, your scenes, home-screen tiles, pinned apps and settings. This is kept in the app's private storage on your device, shared only with Orbit's own widgets, Control Center buttons and Apple Watch app. Pairing keys never leave the device. Everything is removed if you delete the app. App icons shown in Orbit are fetched from your TV and kept on the device.</p>

    <h2>iCloud</h2>
    <p>If iCloud is turned on for Orbit, your saved TVs, scenes, home-screen layout, pinned apps and the TVs' network hardware addresses are synced between your own devices through Apple's iCloud key-value storage. This data is stored in your iCloud account, under Apple's <a href="https://www.apple.com/legal/privacy/">privacy policy</a>, and we cannot see it. You can turn this off in Settings → [your name] → iCloud.</p>

    <h2>Siri, Shortcuts and the Apple Watch</h2>
    <p>If you use Siri or Shortcuts, iOS knows the names of your scenes so you can run them by voice. Button presses on the Apple Watch are sent to your iPhone, which passes them on to the TV. This is handled by iOS and watchOS on your devices.</p>

    <h2>Purchases</h2>
    <p>Orbit Pro is a one-time purchase handled by Apple through the App Store. We never see your payment details. Orbit only checks with the App Store, on your device, whether Pro is active.</p>

    <h2>Children</h2>
    <p>Orbit is suitable for all ages. We do not collect data from anyone, including children. Screen Time can limit purchases.</p>

    <h2>Your rights</h2>
    <p>Because we don't hold any personal data about you, there is nothing for us to access, correct or delete. You can remove what Orbit stores by deleting the app, and remove synced data by turning off iCloud for Orbit. You are welcome to contact us with any questions, and you can complain to the Norwegian Data Protection Authority (<a href="https://www.datatilsynet.no/en/">Datatilsynet</a>).</p>

    <h2>Changes</h2>
    <p>If we change this policy, we'll update this page and the date above. If a change ever means data about you leaves your devices for us, we'll ask for your permission in the app first.</p>

    <h2>Contact</h2>
    <p><a href="{CONTACT['en']}">Contact form at knudegaard.no</a></p>'''),
'nb': ('Personvern', 'Vi samler ikke inn personopplysninger fra Orbit. Ingen kontoer, ingen reklame og ingen sporing.', f'''    <h1>Personvern</h1>
    <p class="meta">Gjelder fra {UPDATED['nb']}</p>
    <p class="summary"><b>Kort fortalt:</b> Vi samler ikke inn personopplysninger fra Orbit. Ingen kontoer, ingen reklame, ingen analyse og ingen sporing. Orbit snakker direkte med TV-ene på ditt eget wifi. Ingenting du gjør i Orbit går via servere hos oss. TV-ene, scenene og innstillingene dine lagres på enheten og, hvis du bruker iCloud, i din egen iCloud-konto.</p>

    <h2>Hvem vi er</h2>
    <p>Orbit: TV-fjernkontroll er en app for iPhone, iPad og Apple Watch laget av Knudegaard Apps (org.nr. 938 917 523), Eineråsen 21D, 4790 Lillesand. «Vi» betyr Knudegaard Apps. Du når oss via <a href="{CONTACT['nb']}">kontaktskjemaet</a>.</p>

    <h2>Hva vi samler inn</h2>
    <p>Ingenting. Orbit har ingen brukerkontoer og ingen servere hos oss som tar imot data om deg. Vi har ikke lagt inn noen analyse-, reklame-, feilrapporterings- eller sporingsverktøy, og vi sporer deg ikke på tvers av apper eller nettsider.</p>

    <h2>Lokalnettverket ditt</h2>
    <p>For å finne og styre TV-ene ber Orbit iOS om lov til å bruke lokalnettverket. Deretter leter den etter TV-er på wifien din og sender tastetrykk, tekst du skriver til TV-en og appåpninger rett fra enheten til TV-en. Trafikken holder seg i hjemmenettverket ditt. Selve TV-en, og appene på den, drives av TV-produsenten og strømmetjenestene etter deres egne personvernerklæringer.</p>

    <h2>Lagret på enheten</h2>
    <p>Orbit lagrer TV-ene du har brukt (navn, modell, IP-adresse og maskinvareadressen i nettverket som brukes til å slå dem på), paringsnøklene eller kodene TV-ene gir den, scenene dine, flisene på hjemskjermen, festede apper og innstillinger. Dette ligger i appens private lagring på enheten og deles bare med Orbits egne widgeter, knapper i Kontrollsenter og Apple Watch-appen. Paringsnøkler forlater aldri enheten. Alt slettes hvis du sletter appen. App-ikoner som vises i Orbit hentes fra TV-en og lagres på enheten.</p>

    <h2>iCloud</h2>
    <p>Er iCloud slått på for Orbit, synkroniseres lagrede TV-er, scener, oppsettet på hjemskjermen, festede apper og TV-enes maskinvareadresser mellom dine egne enheter gjennom Apples iCloud-lagring. Dataene ligger i din iCloud-konto etter Apples <a href="https://www.apple.com/no/legal/privacy/">personvernerklæring</a>, og vi kan ikke se dem. Du kan slå dette av under Innstillinger → [navnet ditt] → iCloud.</p>

    <h2>Siri, Snarveier og Apple Watch</h2>
    <p>Bruker du Siri eller Snarveier, kjenner iOS navnene på scenene dine, slik at du kan starte dem med stemmen. Tastetrykk på Apple Watch sendes til iPhonen, som sender dem videre til TV-en. Dette håndteres av iOS og watchOS på enhetene dine.</p>

    <h2>Kjøp</h2>
    <p>Orbit Pro er et engangskjøp som håndteres av Apple gjennom App Store. Vi ser aldri betalingsinformasjonen din. Orbit sjekker bare med App Store, på enheten din, om Pro er aktivt.</p>

    <h2>Barn</h2>
    <p>Orbit passer for alle aldre. Vi samler ikke inn data fra noen, heller ikke barn. Skjermtid kan begrense kjøp.</p>

    <h2>Dine rettigheter</h2>
    <p>Vi har ingen personopplysninger om deg, så det finnes ingenting å gi innsyn i, rette eller slette. Du fjerner det Orbit lagrer ved å slette appen, og synkroniserte data ved å slå av iCloud for Orbit. Ta gjerne kontakt med spørsmål, og du kan klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>

    <h2>Endringer</h2>
    <p>Endrer vi erklæringen, oppdaterer vi denne siden og datoen over. Skulle en endring bety at data om deg sendes fra enhetene dine til oss, spør vi om lov i appen først.</p>

    <h2>Kontakt</h2>
    <p><a href="{CONTACT['nb']}">Kontaktskjema på knudegaard.no</a></p>'''),
}

TERMS = {
'en': ('Terms of Use', 'Terms of use for Orbit: TV Remote and Orbit Pro.', f'''    <h1>Terms of Use</h1>
    <p class="meta">Effective {UPDATED['en']}</p>
    <p class="summary">Orbit is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard Licensed Application End User License Agreement</a>. The points below add what is specific to Orbit.</p>

    <h2>Orbit Pro</h2>
    <ul>
      <li>Orbit Pro is a one-time, non-consumable in-app purchase. It is not a subscription and does not renew.</li>
      <li>Payment is charged to your Apple Account when you confirm the purchase. The price is shown in the App Store in your local currency before you buy.</li>
      <li>You can restore Pro on any device signed in with the same Apple Account, and family members can use it if Family Sharing is on.</li>
      <li>Refunds are handled by Apple under the App Store's terms.</li>
    </ul>

    <h2>Your TVs</h2>
    <p>Orbit controls TVs through the network features their makers provide. TV makers can change or turn off these features in software updates, so we can't promise that every function works on every model. Only control TVs you own or are allowed to use. Orbit is not affiliated with or endorsed by any TV maker or streaming service, and their brand names belong to their owners.</p>

    <h2>The app</h2>
    <p>We work hard to keep Orbit running well, but it is provided “as is”. Features may change over time. To the extent the law allows, we are not liable for indirect losses from using the app. Nothing in these terms limits your rights as a consumer under the law where you live.</p>

    <h2>Changes</h2>
    <p>If we change these terms, we'll update this page and the date above.</p>

    <h2>Contact</h2>
    <p>Knudegaard Apps, Eineråsen 21D, 4790 Lillesand, Norway · <a href="{CONTACT['en']}">contact form</a></p>'''),
'nb': ('Vilkår', 'Vilkår for bruk av Orbit og Orbit Pro.', f'''    <h1>Vilkår for bruk</h1>
    <p class="meta">Gjelder fra {UPDATED['nb']}</p>
    <p class="summary">Orbit lisensieres til deg under Apples <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">standard lisensavtale for apper (EULA)</a>. Punktene under gjelder i tillegg for Orbit.</p>

    <h2>Orbit Pro</h2>
    <ul>
      <li>Orbit Pro er et engangskjøp i appen. Det er ikke et abonnement og fornyes ikke.</li>
      <li>Beløpet trekkes fra Apple-kontoen din når du bekrefter kjøpet. Prisen vises i App Store i din valuta før du kjøper.</li>
      <li>Du kan gjenopprette Pro på alle enheter med samme Apple-konto, og familiemedlemmer kan bruke det hvis Familiedeling er på.</li>
      <li>Refusjon håndteres av Apple etter vilkårene i App Store.</li>
    </ul>

    <h2>TV-ene dine</h2>
    <p>Orbit styrer TV-er gjennom nettverksfunksjonene produsentene tilbyr. TV-produsenter kan endre eller slå av disse funksjonene i programvareoppdateringer, så vi kan ikke love at alle funksjoner virker på alle modeller. Styr bare TV-er du eier eller har lov til å bruke. Orbit er ikke tilknyttet eller godkjent av noen TV-produsent eller strømmetjeneste, og merkenavnene tilhører eierne.</p>

    <h2>Appen</h2>
    <p>Vi jobber for at Orbit skal fungere godt, men appen leveres «som den er». Funksjoner kan endres over tid. Så langt loven tillater, er vi ikke ansvarlige for indirekte tap ved bruk av appen. Ingenting i disse vilkårene begrenser dine rettigheter som forbruker.</p>

    <h2>Endringer</h2>
    <p>Endrer vi vilkårene, oppdaterer vi denne siden og datoen over.</p>

    <h2>Kontakt</h2>
    <p>Knudegaard Apps, Eineråsen 21D, 4790 Lillesand · <a href="{CONTACT['nb']}">kontaktskjema</a></p>'''),
}

for lang, t in T.items():
    d = '' if lang == 'en' else 'nb/'
    if d:
        os.makedirs(d, exist_ok=True)
    open(d + t['pages']['index'], 'w').write(index(t))
    for page, src in [('support', SUPPORT), ('privacy', PRIVACY), ('terms', TERMS)]:
        title, desc, body = src[lang]
        open(d + t['pages'][page], 'w').write(doc(t, page, title, desc, body))
print('ok')
