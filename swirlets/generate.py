"""Builds the Swirlets pages (English at the root, Norwegian in nb/). Run: python3 generate.py
App Store Connect: support/marketing URL https://knudegaard.no/swirlets/, privacy URL https://knudegaard.no/swirlets/privacy.html
Not linked from the front page until the app is live."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = 'https://knudegaard.no/swirlets/'
CSSV = '1'
UPDATED = {'en': '7 December 2026', 'nb': '7. desember 2026'}
CONTACT = {'en': 'https://knudegaard.no/en/?app=swirlets#kontakt', 'nb': 'https://knudegaard.no/?app=swirlets#kontakt'}

T = {
'en': dict(
    lang='en', p='', locale='en_US', name='Swirlets',
    pages={'index': 'index.html', 'privacy': 'privacy.html'},
    other_pages={'index': 'nb/', 'privacy': 'nb/personvern.html'},
    nav_home='Home', nav_play='How to play', nav_support='Support', nav_privacy='Privacy',
    title='Swirlets – a calm jelly block puzzle with a twist',
    desc='Place jelly blocks, clear rows and columns, and spin your pieces when you are stuck. Adventure, daily puzzle and cute critters. For iPhone. No ads, no tracking.',
    h1a='Place. Clear.', h1b='Spin.',
    lead='A calm, cheerful block puzzle. Drop jelly blocks on the board, fill rows and columns, and when a piece won’t fit, give it a spin.',
    cta='Coming soon to the App Store and Google Play',
    note='For iPhone · Android coming soon · Free to play · No ads · The game is in English',
    promises=[('No ads', 'Not between rounds, not for rewards, not anywhere.'),
              ('No tracking', 'No accounts, no analytics, no data collected by us.'),
              ('Plays offline', 'No connection needed. Your game saves itself.'),
              ('Pay once', 'One optional unlock. No subscriptions.')],
    how_h='How to play', how_sub='Easy to learn, hard to put down.',
    steps=[('Place', 'Drag pieces from the tray onto the 8×10 board.'),
           ('Clear', 'Fill a whole row or column and it pops. Clear several at once for combos and power blocks.'),
           ('Spin', 'Tap a piece to rotate it. Spins are limited, so save them for when it counts.'),
           ('Collect', 'Hatch eggs with the drops you earn and choose which critters ride on your pieces.')],
    feats_h='Lots to play', feats_sub='Something new every day.',
    feats=[('Adventure', 'Levels across 18 painted worlds with bubbles, ice, moss and boulders. Up to three stars each.'),
           ('Daily puzzle', 'The same board for everyone, one try a day, with a streak calendar.'),
           ('Weekly challenge', 'A new board every week, as many tries as you like, with its own leaderboard.'),
           ('Critters and keepers', 'Collect jelly critters, find SPARKLY ones and win each world’s keeper.'),
           ('Power blocks', 'Big clears charge blocks that zap, boom and whoosh across the board.'),
           ('Widget', 'Your streak, missions and the daily puzzle on the Home Screen.')],
    shop_h='Free to play', shop_sub='Swirlets is free with no ads. One optional purchase opens up the rest.',
    free_h='Free', free_per='Forever',
    free=['Classic, Daily and Weekly', 'Adventure levels 1–30', 'Critters, eggs and daily missions', 'Game Center leaderboards and achievements'],
    paid_h='Swirlets Full', paid_per='One-time purchase · Family Sharing',
    paid=['Every adventure world from level 31', 'All 9 premium block skins', 'Pay once, keep forever'],
    faq_h='Support', faq_sub='Questions players often ask.',
    faq=[('How do I restore Swirlets Full?', 'Tap <strong>FULL</strong> at the top of the menu (or any locked level or skin) and tap <strong>Restore purchase</strong>. Use the same Apple ID you bought with. Family members in your Family Sharing group can restore it too.'),
         ('Is my progress saved?', 'Yes, automatically on your iPhone after every move. It moves to a new iPhone with your normal iPhone backup or transfer. Deleting the app deletes your progress.'),
         ('When does the daily puzzle reset?', 'At midnight in your own time zone. Play it every day to keep your streak going.'),
         ('How do I add the widget?', 'Touch and hold an empty spot on the Home Screen, tap <strong>Edit</strong> › <strong>Add Widget</strong>, and search for Swirlets.'),
         ('A purchase didn’t arrive.', 'Close the game completely and open it again; the App Store delivers it on the next start. If it still doesn’t show up, tap Restore purchase or contact us.')],
    contact_h='Something else?', contact='Tell us which iPhone and iOS version you have, and we will get back to you.', contact_btn='Contact support',
    footer='A game from', company='Knudegaard Apps',
),
'nb': dict(
    lang='nb', p='../', locale='nb_NO', name='Swirlets',
    pages={'index': 'index.html', 'privacy': 'personvern.html'},
    other_pages={'index': '../', 'privacy': '../privacy.html'},
    nav_home='Forsiden', nav_play='Slik spiller du', nav_support='Hjelp', nav_privacy='Personvern',
    title='Swirlets – et rolig gelé-blokkpuslespill med en vri',
    desc='Legg gelé-blokker, fjern rader og kolonner, og spinn brikkene når du står fast. Eventyr, dagens puslespill og søte skapninger. For iPhone. Ingen reklame, ingen sporing.',
    h1a='Legg. Fjern.', h1b='Spinn.',
    lead='Et rolig og blidt blokkpuslespill. Legg gelé-blokker på brettet, fyll rader og kolonner, og når en brikke ikke passer, gir du den en spinn.',
    cta='Kommer snart i App Store og Google Play',
    note='For iPhone · Android kommer snart · Gratis å spille · Ingen reklame · Spillet er på engelsk',
    promises=[('Ingen reklame', 'Ikke mellom rundene, ikke for belønninger, ingen steder.'),
              ('Ingen sporing', 'Ingen kontoer, ingen analyse, ingen data samlet inn av oss.'),
              ('Spill uten nett', 'Trenger ikke nett. Spillet lagrer seg selv.'),
              ('Betal én gang', 'Ett valgfritt kjøp. Ingen abonnement.')],
    how_h='Slik spiller du', how_sub='Lett å lære, vanskelig å legge fra seg.',
    steps=[('Legg', 'Dra brikker fra brettet nederst inn på spillebrettet på 8×10.'),
           ('Fjern', 'Fyll en hel rad eller kolonne, så forsvinner den. Fjern flere samtidig for kombo og kraftblokker.'),
           ('Spinn', 'Trykk på en brikke for å snu den. Spinn er begrenset, så spar dem til det gjelder.'),
           ('Samle', 'Klekk egg med dråpene du tjener, og velg hvilke skapninger som sitter på brikkene dine.')],
    feats_h='Mye å spille', feats_sub='Noe nytt hver dag.',
    feats=[('Eventyr', 'Brett i 18 malte verdener med bobler, is, mose og steiner. Opptil tre stjerner på hvert.'),
           ('Dagens puslespill', 'Samme brett for alle, ett forsøk om dagen, med rekke-kalender.'),
           ('Ukens utfordring', 'Nytt brett hver uke, så mange forsøk du vil, med egen toppliste.'),
           ('Skapninger og voktere', 'Samle gelé-skapninger, finn SPARKLY-varianter og vinn vokteren i hver verden.'),
           ('Kraftblokker', 'Store ryddinger lader blokker som lyner, smeller og suser over brettet.'),
           ('Widget', 'Rekka, oppdragene og dagens puslespill på Hjem-skjermen.')],
    shop_h='Gratis å spille', shop_sub='Swirlets er gratis og uten reklame. Ett valgfritt kjøp åpner resten.',
    free_h='Gratis', free_per='For alltid',
    free=['Classic, Daily og Weekly', 'Eventyrbrett 1–30', 'Skapninger, egg og daglige oppdrag', 'Topplister og prestasjoner i Game Center'],
    paid_h='Swirlets Full', paid_per='Engangskjøp · Familiedeling',
    paid=['Alle eventyrverdener fra brett 31', 'Alle 9 premium-blokkskins', 'Betal én gang, behold for alltid'],
    faq_h='Hjelp', faq_sub='Spørsmål spillere ofte stiller.',
    faq=[('Hvordan gjenoppretter jeg Swirlets Full?', 'Trykk på <strong>FULL</strong> øverst i menyen (eller på et låst brett eller skin) og trykk <strong>Restore purchase</strong>. Bruk samme Apple-ID som du kjøpte med. Familiemedlemmer i familiedelingen kan også gjenopprette kjøpet.'),
         ('Blir fremgangen lagret?', 'Ja, automatisk på iPhonen etter hvert trekk. Den blir med til en ny iPhone via vanlig sikkerhetskopi eller overføring. Sletter du appen, slettes fremgangen.'),
         ('Når nullstilles dagens puslespill?', 'Ved midnatt i din egen tidssone. Spill hver dag for å holde rekka i gang.'),
         ('Hvordan legger jeg til widgeten?', 'Hold fingeren på et tomt sted på Hjem-skjermen, trykk <strong>Rediger</strong> › <strong>Legg til widget</strong>, og søk etter Swirlets.'),
         ('Et kjøp kom ikke fram.', 'Lukk spillet helt og åpne det igjen; App Store leverer kjøpet ved neste oppstart. Kommer det fortsatt ikke, trykk Restore purchase eller kontakt oss.')],
    contact_h='Noe annet?', contact='Fortell hvilken iPhone og iOS-versjon du har, så svarer vi.', contact_btn='Kontakt oss',
    footer='Et spill fra', company='Knudegaard Apps',
),
}

PRIVACY = {
'en': ('Privacy Policy', 'Swirlets collects no personal data. No ads, no tracking, no analytics.', f'''    <h1>Privacy Policy</h1>
    <p class="meta">Last updated: {UPDATED['en']}</p>
    <p class="summary"><strong>Short version:</strong> Swirlets collects no personal data. There are no ads, no tracking, no analytics and no accounts, and the game never sends anything to us.</p>

    <h2>Who we are</h2>
    <p>Swirlets is a block puzzle game for iPhone and Android made by Knudegaard Apps (org. no. 938 917 523), Eineråsen 21D, 4790 Lillesand, Norway, which is responsible for this policy. Contact: <a href="{CONTACT['en']}">our contact form</a>.</p>

    <h2>Data we collect</h2>
    <p>None. The game has no user accounts, no ads, no analytics and no third-party tracking or advertising tools, and it never sends data to us (we have no servers).</p>

    <h2>Data stored on your device</h2>
    <p>Your progress (scores, levels, stars, critters, drops, missions, your streak and settings) is saved on your own iPhone. The Home Screen widget reads a short summary of it from the same device. It is included in your normal iPhone backup, which Apple handles under your Apple ID; we cannot see it. Deleting the app deletes the data on the iPhone.</p>

    <h2>Notifications</h2>
    <p>After your first daily puzzle the game asks whether it may remind you to keep your streak. If you allow it, the game schedules a local reminder on your iPhone in the evening. It is created on the device; nothing is sent anywhere. You can turn it off in the iPhone’s Settings.</p>

    <h2>Game Center</h2>
    <p>If you are signed in to Game Center, your scores (Classic, the daily puzzle, the weekly challenge and adventure stars) and achievements are sent to Apple’s Game Center for the leaderboards. Other players may see your Game Center name and score. This is handled by Apple under <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>; we do not receive your Apple ID, name or contacts. The game works without Game Center, and you can turn it off in the iPhone’s Settings.</p>

    <h2>In-app purchase</h2>
    <p>Swirlets Full is bought through the App Store and processed by Apple. We never receive your name, payment details or Apple ID. The game only learns whether the purchase is active.</p>

    <h2>On Android</h2>
    <p>The sections above describe the iPhone version. The Android version works the same way, with Google instead of Apple: your progress is saved on your own phone and may be included in Android’s automatic backup to your Google account, which Google handles and we cannot see. The home screen widget and the evening reminder (which needs the notification permission you can turn off in Android’s settings) are created on the phone. Swirlets Full is bought through Google Play and processed by Google; we never receive your name, payment details or Google account. Ratings use Google Play’s standard review prompt, and Share opens Android’s share sheet. The Android version has no Game Center and does not use Google Play Games.</p>

    <h2>Sharing and ratings</h2>
    <p>If you tap Share after a daily puzzle, the game opens the iPhone’s share sheet with a small text card, and you choose where it goes. The game may ask you to rate it using Apple’s standard rating prompt; your answer goes to Apple, not to us.</p>

    <h2>Children</h2>
    <p>The game is suitable for all ages. We collect no personal data from anyone, including children.</p>

    <h2>Your rights</h2>
    <p>Since we hold no personal data about you, there is nothing to access, correct or delete. Data held by Game Center is managed through Apple. If you have questions, contact us. You may also complain to the Norwegian Data Protection Authority (<a href="https://www.datatilsynet.no/en/">Datatilsynet</a>).</p>

    <h2>Changes</h2>
    <p>If the game changes in a way that affects privacy, we will update this page and the date above before the update is released.</p>'''),
'nb': ('Personvernerklæring', 'Swirlets samler ikke inn personopplysninger. Ingen reklame, ingen sporing, ingen analyse.', f'''    <h1>Personvernerklæring</h1>
    <p class="meta">Sist oppdatert: {UPDATED['nb']}</p>
    <p class="summary"><strong>Kort fortalt:</strong> Swirlets samler ikke inn personopplysninger. Ingen reklame, ingen sporing, ingen analyse og ingen kontoer, og spillet sender aldri noe til oss.</p>

    <h2>Hvem vi er</h2>
    <p>Swirlets er et blokkpuslespill for iPhone og Android laget av Knudegaard Apps (org.nr. 938 917 523), Eineråsen 21D, 4790 Lillesand, som er ansvarlig for denne erklæringen. Kontakt: <a href="{CONTACT['nb']}">kontaktskjemaet vårt</a>.</p>

    <h2>Hva vi samler inn</h2>
    <p>Ingenting. Spillet har ingen brukerkontoer, ingen reklame, ingen analyseverktøy og ingen sporings- eller reklameverktøy fra andre, og det sender aldri data til oss (vi har ingen servere).</p>

    <h2>Data som lagres på enheten</h2>
    <p>Fremgangen din (poeng, brett, stjerner, skapninger, dråper, oppdrag, rekka og innstillinger) lagres på din egen iPhone. Widgeten på Hjem-skjermen leser et kort sammendrag fra den samme enheten. Dataene blir med i den vanlige sikkerhetskopien av iPhonen, som Apple håndterer under din Apple-ID; vi kan ikke se den. Sletter du appen, slettes dataene på iPhonen.</p>

    <h2>Varsler</h2>
    <p>Etter ditt første daglige puslespill spør spillet om det kan minne deg på å holde rekka. Sier du ja, legger spillet inn en lokal påminnelse på iPhonen om kvelden. Den lages på enheten; ingenting sendes noe sted. Du kan slå den av i Innstillinger på iPhonen.</p>

    <h2>Game Center</h2>
    <p>Er du logget inn i Game Center, sendes poengsummene dine (Classic, dagens puslespill, ukens utfordring og eventyrstjerner) og prestasjonene til Apples Game Center for topplistene. Andre spillere kan se Game Center-navnet og poengsummen din. Dette håndteres av Apple etter <a href="https://www.apple.com/no/legal/privacy/">Apples personvernerklæring</a>; vi får ikke Apple-ID, navn eller kontakter. Spillet virker uten Game Center, og du kan slå det av i Innstillinger på iPhonen.</p>

    <h2>Kjøp i appen</h2>
    <p>Swirlets Full kjøpes gjennom App Store og behandles av Apple. Vi får aldri navn, betalingsinformasjon eller Apple-ID. Spillet får bare vite om kjøpet er aktivt.</p>

    <h2>På Android</h2>
    <p>Avsnittene over beskriver iPhone-versjonen. Android-versjonen virker på samme måte, med Google i stedet for Apple: fremgangen lagres på din egen telefon og kan bli med i Androids automatiske sikkerhetskopi til Google-kontoen din, som Google håndterer og vi ikke kan se. Widgeten på startskjermen og kveldspåminnelsen (som krever varseltillatelse du kan slå av i Android-innstillingene) lages på telefonen. Swirlets Full kjøpes gjennom Google Play og behandles av Google; vi får aldri navn, betalingsinformasjon eller Google-konto. Vurderinger bruker Google Plays standard vurderingsboks, og Share åpner Androids delingsark. Android-versjonen har ikke Game Center og bruker ikke Google Play Games.</p>

    <h2>Deling og vurderinger</h2>
    <p>Trykker du Share etter et daglig puslespill, åpner spillet delingsarket på iPhonen med et lite tekstkort, og du velger selv hvor det skal. Spillet kan be deg vurdere det med Apples standard vurderingsboks; svaret går til Apple, ikke til oss.</p>

    <h2>Barn</h2>
    <p>Spillet passer for alle aldre. Vi samler ikke inn personopplysninger fra noen, heller ikke fra barn.</p>

    <h2>Dine rettigheter</h2>
    <p>Vi har ingen personopplysninger om deg, så det finnes ingenting å gi innsyn i, rette eller slette. Data hos Game Center administreres via Apple. Har du spørsmål, ta kontakt. Du kan også klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>

    <h2>Endringer</h2>
    <p>Endrer spillet seg på en måte som påvirker personvernet, oppdaterer vi denne siden og datoen over før oppdateringen kommer ut.</p>'''),
}


def url(lang, page):
    d = '' if lang == 'en' else 'nb/'
    f = T[lang]['pages'][page]
    return BASE + d + ('' if page == 'index' else f)


def head(t, title, desc, page):
    p, lang = t['p'], t['lang']
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#160f2e">
<link rel="canonical" href="{url(lang, page)}">
<link rel="alternate" hreflang="en" href="{url('en', page)}">
<link rel="alternate" hreflang="nb" href="{url('nb', page)}">
<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}assets/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css?v={CSSV}">
</head>
<body>
'''


def nav(t, page):
    pg, lang = t['pages'], t['lang']
    other = t['other_pages'][page]
    here = './' if page == 'index' else pg[page]
    en_link, nb_link = (here, other) if lang == 'en' else (other, here)
    cur = lambda l: ' aria-current="page"' if l == lang else ''
    home = '' if page == 'index' else './'
    priv = ' aria-current="page"' if page == 'privacy' else ''
    return f'''<nav class="wrap"><div class="bar">
  <a class="logo" href="./"><img src="{t['p']}assets/icon-256.png" alt="">{t['name']}</a>
  <div class="links">
    <a class="hide-sm" href="{home}#play">{t['nav_play']}</a>
    <a href="{home}#support">{t['nav_support']}</a>
    <a class="hide-xs" href="{pg['privacy']}"{priv}>{t['nav_privacy']}</a>
    <span class="langs"><a href="{en_link}"{cur('en')} lang="en">EN</a> <a href="{nb_link}"{cur('nb')} lang="nb">NO</a></span>
  </div>
</div></nav>
'''


def footer(t, page):
    pg = t['pages']
    links = [('index', './', t['nav_home']), ('support', ('' if page == 'index' else './') + '#support', t['nav_support']),
             ('privacy', pg['privacy'], t['nav_privacy'])]
    ls = '\n    '.join(f'<a href="{h}">{n}</a>' for k, h, n in links if k != page)
    return f'''
<footer class="wrap">
  <div class="links">
    {ls}
  </div>
  © 2026 {t['name']} · {t['footer']} <a href="https://knudegaard.no/{'' if t['lang'] == 'nb' else 'en/'}">{t['company']}</a>
</footer>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "5b0ad98433724c7a843cec439ce22a63"}}'></script><!-- End Cloudflare Web Analytics --></body>
</html>
'''


def index(t):
    p, lang = t['p'], t['lang']
    promises = '\n      '.join(f'<div class="promise glass"><div class="tick">✓</div><div><b>{a}</b><span>{b}</span></div></div>' for a, b in t['promises'])
    steps = '\n      '.join(f'<div class="step glass"><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    feats = '\n      '.join(f'<div class="card glass"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['feats'])
    free = ''.join(f'<li>{x}</li>' for x in t['free'])
    paid = ''.join(f'<li>{x}</li>' for x in t['paid'])
    faq = '\n      '.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    return head(t, t['title'], t['desc'], 'index') + nav(t, 'index') + f'''
<main class="wrap">
  <header class="hero">
    <img class="hero-icon" src="{p}assets/icon-256.png" alt="">
    <h1>{t['h1a']} <span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><span class="cta">{t['cta']}</span></div>
    <p class="note">{t['note']}</p>
  </header>

  <div class="promises">
      {promises}
  </div>

  <section id="play">
    <h2>{t['how_h']}</h2>
    <p class="sub">{t['how_sub']}</p>
    <div class="steps">
      {steps}
    </div>
  </section>

  <section>
    <h2>{t['feats_h']}</h2>
    <p class="sub">{t['feats_sub']}</p>
    <div class="grid">
      {feats}
    </div>
  </section>

  <section>
    <h2>{t['shop_h']}</h2>
    <p class="sub">{t['shop_sub']}</p>
    <div class="plus">
      <div class="tier glass"><h3>{t['free_h']}</h3><p class="per">{t['free_per']}</p><ul>{free}</ul></div>
      <div class="tier best glass"><h3>{t['paid_h']}</h3><p class="per">{t['paid_per']}</p><ul>{paid}</ul></div>
    </div>
  </section>

  <section id="support">
    <h2>{t['faq_h']}</h2>
    <p class="sub">{t['faq_sub']}</p>
    <div class="faq">
      {faq}
      <div class="contact glass"><b>{t['contact_h']}</b><span>{t['contact']}</span><a class="cta" href="{CONTACT[lang]}">{t['contact_btn']}</a></div>
    </div>
  </section>
</main>
''' + footer(t, 'index')


def doc(t, page, title, desc, body):
    return head(t, f"{t['name']} – {title}", desc, page) + nav(t, page) + f'''
<main class="wrap">
  <article class="doc glass">
{body}
  </article>
</main>
''' + footer(t, page)


for lang, t in T.items():
    d = '' if lang == 'en' else 'nb/'
    if d:
        os.makedirs(d, exist_ok=True)
    open(d + t['pages']['index'], 'w').write(index(t))
    title, desc, body = PRIVACY[lang]
    open(d + t['pages']['privacy'], 'w').write(doc(t, 'privacy', title, desc, body))
print('ok')
