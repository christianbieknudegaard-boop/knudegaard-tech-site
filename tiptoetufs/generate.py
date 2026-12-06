"""Builds the Tiptoe Tufs pages (English at the root, Norwegian in nb/). Run: python3 generate.py
The URLs /tiptoetufs/ (support) and /tiptoetufs/privacy.html are registered in App Store Connect."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = 'https://knudegaard.no/tiptoetufs/'
CSSV = '5'  # bump when style.css changes
UPDATED = {'en': '28 November 2026', 'nb': '28. november 2026'}
CONTACT = {'en': 'https://knudegaard.no/en/?app=tiptoetufs#kontakt', 'nb': 'https://knudegaard.no/?app=tiptoetufs#kontakt'}

T = {
'en': dict(
    lang='en', p='', locale='en_US', name='Tiptoe Tufs',
    pages={'index': 'index.html', 'privacy': 'privacy.html'},
    other_pages={'index': 'nb/', 'privacy': 'nb/personvern.html'},
    nav_home='Home', nav_play='How to play', nav_support='Support', nav_privacy='Privacy',
    title='Tiptoe Tufs – an advent calendar game with a cheeky elf',
    desc='24 nights of elf pranks. Sneak around the sleeping house, play your pranks and get back on the shelf before morning. For iPhone, iPad and Android. No ads, no tracking, made for children.',
    h1a='24 nights of', h1b='elf pranks',
    lead='Tufs sits quietly on the shelf all day. When the family is asleep he sneaks down to pull pranks – and he has to be back before anyone wakes up.',
    cta='Download on the App Store', cta_play='Get it on Google Play',
    note='Out now for iPhone, iPad and Android · Doors 1–4 are free · English, Norwegian, German, Swedish and Danish',
    shots=[('1_menu', 'The advent calendar with 24 doors and Tufs on the shelf'),
           ('3_prank', 'Tufs turns the socks in the laundry room into a sock snake'),
           ('2_play', 'Sneaking past the beam of a flashlight'),
           ('4_morning', 'Good morning: the family discovers the pranks'),
           ('5_intro', 'The briefing for the night of Christmas Eve'),
           ('6_diploma', 'The diploma for the Cheekiest Elf of the Year')],
    promises=[('No ads', 'Not a single one, ever.'),
              ('No tracking', 'No accounts, no analytics, no data collected.'),
              ('Made for children', 'Purchases, sharing and reminders are behind a parental gate.'),
              ('One purchase', 'Doors 1–4 are free. No subscription.')],
    video_h='Watch the teaser', video_sub='A short look at Tufs’ nights in the house.',
    how_h='How to play', how_sub='A gentle stealth game that a child understands in the first minute.',
    steps=[('Sneak', 'Drag your finger to walk. Stay out of the beams of light, and watch out for creaky floors and door bells.'),
           ('Freeze', 'Hold Freeze and Tufs turns into a lifeless elf doll while someone is looking.'),
           ('Distract', 'Throw gingerbread cookies to lure the family – and the pets – away.'),
           ('Prank and get home', 'Play the night’s pranks and be back on the shelf before the family wakes up.')],
    pranks_h='Pranks to wake up to', pranks_sub='27 different pranks to collect in the prank album. In the morning the family says what they think about them.',
    pranks=[('milk', 'Green Milk', 'Dad: “Why is the milk GREEN?!”'),
            ('eggs', 'Faces on the Eggs', 'Mum: “The eggs have got elf hats … and moustaches!”'),
            ('flour', 'Flour Snow Angel', 'Little Sister: “Tufs made a snow angel indoors!”'),
            ('tree', 'Toilet Paper in the Tree', 'Mum: “The Christmas tree has decorations made of … toilet paper?”'),
            ('socks', 'Sock Snake', 'Dad: “So THAT’S where my socks went!”'),
            ('fridge', 'Baubles in the Fridge', 'Mum: “Where are the cold cuts? There are only baubles in here!”')],
    family_h='Don’t wake the family', family_sub='Everyone has their own round, their own eyesight and their own habits.',
    family=[('pappa', 'Dad', 'Gets thirsty in the middle of the night.'),
            ('mamma', 'Mum', 'Tidies up long after bedtime.'),
            ('storebror', 'Big Brother', 'Is still up, with a light in his hand.'),
            ('lillesoster', 'Little Sister', 'Sometimes walks in her sleep.'),
            ('bestemor', 'Grandma', 'Her flashlight reaches a long way.'),
            ('pus', 'Kitty', 'Quick, and loves gingerbread.'),
            ('bamse', 'Buddy', 'Keeps watch where you least want him.')],
    feats_h='Every night is different', feats_sub='Each door is a new night in the house, with its own twist.',
    feats=[('🕰️', 'A new twist', 'The grandfather clock chimes, the power goes out, someone sleepwalks and the tree lights flash.'),
           ('⭐', 'Three stars a night', 'Make it through the night, beat the challenge and find the hidden golden bauble.'),
           ('🎄', 'Decorate the shelf', 'The golden baubles unlock new decorations for Tufs’ shelf.'),
           ('🎮', 'Three bonus games', 'Cookie Rain, Memory and Gift Tower open once the day’s night is done.'),
           ('🎓', 'Christmas Eve', 'The last night is the biggest. Make it and you get a diploma as the Cheekiest Elf of the Year.'),
           ('🐢', 'Easy mode', 'For the youngest: the family sees and moves less, so the nights are calmer.'),
           ('🔔', 'A door every morning', 'An optional reminder when a new door opens, switched on by a grown-up.'),
           ('📱', 'Countdown widget', 'See how many days are left until Christmas Eve on the Home Screen.')],
    price_h='A real advent calendar', price_sub='One new door opens each day from 1 to 24 December. Nights you have played can always be played again.',
    free_h='Free', free_per='Try before you decide', free=['Doors 1–4', 'No ads and no account', 'Easy mode for the youngest'],
    full_h='The whole calendar', full_per='One-time purchase – no subscription', full=['All 24 doors', 'The Christmas Eve finale and the diploma', 'Bought by a grown-up, behind a parental gate'],
    faq_h='Support', faq_sub='Questions parents often ask.',
    faq=[('Why can’t my child open tomorrow’s door?', 'Just like a real advent calendar, one door opens each day from 1 to 24 December. Nights you have already played can always be played again.'),
         ('What does the purchase include?', 'Doors 1–4 are free. A one-time purchase unlocks doors 5–24, including the Christmas Eve finale. No subscription and no ads.'),
         ('How do I restore the purchase?', 'Open the advent calendar, tap a locked door and choose <strong>Restore purchases</strong>. Use the same Apple ID (iPhone and iPad) or Google account (Android) you bought it with.'),
         ('The game is too hard for my child.', 'Turn on <strong>Easy mode</strong> in Settings. The family sees and moves less, so the nights are calmer.')],
    contact_h='Something else?', contact='Tell us which device and system version you have, and we will get back to you.', contact_btn='Contact support',
    footer='A game from', company='Knudegaard Apps',
),
'nb': dict(
    lang='nb', p='../', locale='nb_NO', name='Rampenissen',
    pages={'index': 'index.html', 'privacy': 'personvern.html'},
    other_pages={'index': '../', 'privacy': '../privacy.html'},
    nav_home='Forsiden', nav_play='Slik spiller du', nav_support='Hjelp', nav_privacy='Personvern',
    title='Rampenissen – julekalenderspill med en rampete nisse',
    desc='24 netter med rampestreker. Snik deg rundt i det sovende huset, gjør rampestrekene og kom deg tilbake på hylla før morgenen. For iPhone, iPad og Android. Ingen reklame, ingen sporing, laget for barn.',
    h1a='24 netter med', h1b='rampestreker',
    lead='Tufs sitter stille på hylla hele dagen. Når familien sover, sniker han seg ned for å gjøre rampestreker – og han må være tilbake før noen våkner.',
    cta='Last ned i App Store', cta_play='Last ned på Google Play',
    note='Ute nå for iPhone, iPad og Android · Luke 1–4 er gratis · Norsk, engelsk, tysk, svensk og dansk',
    shots=[('1_menu', 'Julekalenderen med 24 luker og Tufs på hylla'),
           ('3_prank', 'Tufs lager sokkeslange på vaskerommet'),
           ('2_play', 'Tufs sniker seg unna lyskjeglen'),
           ('4_morning', 'God morgen: familien oppdager rampestrekene'),
           ('5_intro', 'Oppdraget for julaftensnatta'),
           ('6_diploma', 'Diplomet til årets mest rampete nisse')],
    promises=[('Ingen reklame', 'Ikke en eneste, aldri.'),
              ('Ingen sporing', 'Ingen kontoer, ingen analyse, ingen data samles inn.'),
              ('Laget for barn', 'Kjøp, deling og varsler ligger bak en foreldresperre.'),
              ('Ett kjøp', 'Luke 1–4 er gratis. Ikke abonnement.')],
    video_h='Se teaseren', video_sub='Et lite gløtt inn i nettene til Tufs (på engelsk).',
    how_h='Slik spiller du', how_sub='Et snilt snikespill som barnet skjønner i løpet av det første minuttet.',
    steps=[('Snik deg', 'Dra fingeren for å gå. Hold deg unna lyskjeglene, og pass deg for knirkegulv og dørbjeller.'),
           ('Frys', 'Hold inne Frys, så blir Tufs en livløs nissedukke mens noen ser på.'),
           ('Lokk bort', 'Kast pepperkaker for å lokke familien – og dyrene – et annet sted.'),
           ('Gjør strekene og kom hjem', 'Gjør nattens rampestreker og vær tilbake på hylla før familien våkner.')],
    pranks_h='Rampestreker å våkne til', pranks_sub='27 ulike rampestreker å samle i rampestrek-albumet. Om morgenen sier familien hva de synes om dem.',
    pranks=[('milk', 'Grønn melk', 'Pappa: «Hvorfor er melka GRØNN?!»'),
            ('eggs', 'Fjes på eggene', 'Mamma: «Eggene har fått nisseluer … og bart!»'),
            ('flour', 'Snøengel i mel', 'Lillesøster: «Tufs har laget snøengel inne!»'),
            ('tree', 'Dopapir i juletreet', 'Mamma: «Juletreet har fått pynt av … dopapir?»'),
            ('socks', 'Sokkeslange', 'Pappa: «Så det er DER sokkene mine ble av!»'),
            ('fridge', 'Julekuler i kjøleskapet', 'Mamma: «Hvor er pålegget? Det er bare julekuler her!»')],
    family_h='Ikke vekk familien', family_sub='Alle har sin egen runde, sitt eget syn og sine egne vaner.',
    family=[('pappa', 'Pappa', 'Blir tørst midt på natta.'),
            ('mamma', 'Mamma', 'Rydder lenge etter leggetid.'),
            ('storebror', 'Storebror', 'Er fortsatt oppe, med lys i hånda.'),
            ('lillesoster', 'Lillesøster', 'Går av og til i søvne.'),
            ('bestemor', 'Bestemor', 'Lommelykta hennes rekker langt.'),
            ('pus', 'Pus', 'Rask, og elsker pepperkaker.'),
            ('bamse', 'Bamse', 'Holder vakt der du minst vil ha ham.')],
    feats_h='Hver natt er ny', feats_sub='Hver luke er en ny natt i huset, med sin egen vri.',
    feats=[('🕰️', 'En ny vri', 'Bestefarsklokka slår, strømmen går, noen går i søvne og juletrelysene blinker.'),
           ('⭐', 'Tre stjerner hver natt', 'Klar natta, greit utfordringen og finn den gjemte gullkula.'),
           ('🎄', 'Pynt hylla', 'Gullkulene låser opp ny pynt til hylla til Tufs.'),
           ('🎮', 'Tre bonusspill', 'Pepperkakeregn, Huskespillet og Gavetårnet åpner når dagens natt er klart.'),
           ('🎓', 'Julaften', 'Den siste natta er den største. Klarer du den, får du diplom som Årets mest rampete nisse.'),
           ('🐢', 'Lett modus', 'For de minste: familien ser og beveger seg mindre, så nettene blir roligere.'),
           ('🔔', 'En luke hver morgen', 'Valgfritt varsel når en ny luke åpner, slått på av en voksen.'),
           ('📱', 'Widget med nedtelling', 'Se hvor mange dager det er igjen til julaften på Hjem-skjermen.')],
    price_h='En ekte julekalender', price_sub='Én ny luke åpner hver dag fra 1. til 24. desember. Netter dere har spilt, kan alltid spilles igjen.',
    free_h='Gratis', free_per='Prøv før dere bestemmer dere', free=['Luke 1–4', 'Ingen reklame og ingen konto', 'Lett modus for de minste'],
    full_h='Hele kalenderen', full_per='Engangskjøp – ikke abonnement', full=['Alle 24 luker', 'Julaftensfinalen og diplomet', 'Kjøpes av en voksen, bak en foreldresperre'],
    faq_h='Hjelp', faq_sub='Spørsmål foreldre ofte stiller.',
    faq=[('Hvorfor kan ikke barnet åpne morgendagens luke?', 'Akkurat som en ekte julekalender åpnes én luke hver dag fra 1. til 24. desember. Netter dere har spilt før, kan alltid spilles igjen.'),
         ('Hva får jeg med kjøpet?', 'Luke 1–4 er gratis. Ett engangskjøp låser opp luke 5–24, også julaftensfinalen. Ikke abonnement og ingen reklame.'),
         ('Hvordan gjenoppretter jeg kjøpet?', 'Åpne julekalenderen, trykk på en låst luke og velg <strong>Gjenopprett kjøp</strong>. Bruk samme Apple-ID (iPhone og iPad) eller Google-konto (Android) som du kjøpte med.'),
         ('Spillet er for vanskelig for barnet.', 'Slå på <strong>Lett modus</strong> i innstillingene. Familien ser og beveger seg mindre, så nettene blir roligere.')],
    contact_h='Noe annet?', contact='Fortell hvilken enhet og systemversjon du har, så svarer vi.', contact_btn='Kontakt oss',
    footer='Et spill fra', company='Knudegaard Apps',
),
}

PRIVACY = {
'en': ('Privacy Policy', 'Tiptoe Tufs is made for children and collects no personal data.', f'''    <h1>Privacy Policy</h1>
    <p class="meta">Last updated: {UPDATED['en']}</p>
    <p class="summary"><strong>Short version:</strong> Tiptoe Tufs is made for children and collects no personal data at all. There are no ads, no tracking, no analytics and no accounts.</p>

    <h2>Who we are</h2>
    <p>Tiptoe Tufs is an advent calendar game for iPhone, iPad and Android made by Knudegaard Apps (org. no. 938 917 523), Eineråsen 21D, 4790 Lillesand, Norway. Contact: <a href="{CONTACT['en']}">our contact form</a>.</p>

    <h2>Data we collect</h2>
    <p>None. The game has no user accounts, no ads, no analytics and no third-party tracking tools, and it never sends data to us (we have no servers).</p>

    <h2>Data stored on your device</h2>
    <p>Stars, golden baubles, the prank album, unlocked shelf decorations and settings are saved only on your own device. Deleting the app deletes this data. Your device’s own backup (iCloud or Google) may include it, depending on your settings; we have no access to it.</p>

    <h2>Reminders and widget</h2>
    <p>If a parent turns on "New door reminder", the game asks the device for permission and schedules local reminders on the device for each door in December. Nothing is sent anywhere. The optional home screen widget only shows the countdown to Christmas Eve.</p>

    <h2>Sharing</h2>
    <p>After a night the child can share a picture of the morning or the diploma. Sharing is behind a parental gate and uses the device’s standard share sheet; the game itself sends nothing.</p>

    <h2>In-app purchase</h2>
    <p>Doors 5–24 are unlocked with a one-time purchase, which is behind a parental gate and processed by Apple (App Store) or Google (Google Play). We never receive any name, payment details, Apple ID or Google account. The game only learns whether the purchase is active.</p>

    <h2>Children</h2>
    <p>The game is designed for children. We collect no personal data from anyone, including children. Purchases, sharing and reminders are protected by a parental gate, and the game has no links out of the app.</p>

    <h2>Your rights</h2>
    <p>Since we hold no personal data about you or your child, there is nothing to access, correct or delete. If you have questions, contact us. You may also complain to the Norwegian Data Protection Authority (<a href="https://www.datatilsynet.no/en/">Datatilsynet</a>).</p>

    <h2>Changes</h2>
    <p>If the game changes in a way that affects privacy, we will update this page and the date above before the update is released.</p>'''),
'nb': ('Personvernerklæring', 'Rampenissen er laget for barn og samler ikke inn personopplysninger.', f'''    <h1>Personvernerklæring</h1>
    <p class="meta">Sist oppdatert: {UPDATED['nb']}</p>
    <p class="summary"><strong>Kort fortalt:</strong> Rampenissen er laget for barn og samler ikke inn personopplysninger i det hele tatt. Ingen reklame, ingen sporing, ingen analyse og ingen kontoer.</p>

    <h2>Hvem vi er</h2>
    <p>Rampenissen (Tiptoe Tufs på engelsk) er et julekalenderspill for iPhone, iPad og Android laget av Knudegaard Apps (org.nr. 938 917 523), Eineråsen 21D, 4790 Lillesand. Kontakt: <a href="{CONTACT['nb']}">kontaktskjemaet vårt</a>.</p>

    <h2>Hva vi samler inn</h2>
    <p>Ingenting. Spillet har ingen brukerkontoer, ingen reklame, ingen analyseverktøy og ingen sporingsverktøy fra andre, og det sender aldri data til oss (vi har ingen servere).</p>

    <h2>Data som lagres på enheten</h2>
    <p>Stjerner, gullkuler, rampestrekalbumet, pynt på hylla og innstillinger lagres bare på din egen enhet. Sletter du appen, slettes disse dataene. Enhetens egen sikkerhetskopi (iCloud eller Google) kan ta dem med, avhengig av innstillingene dine; vi har ikke tilgang til den.</p>

    <h2>Varsler og widget</h2>
    <p>Slår en voksen på «Varsel om ny luke», spør spillet enheten om lov og legger inn lokale påminnelser på enheten for hver luke i desember. Ingenting sendes noe sted. Widgeten på hjemskjermen viser bare nedtellingen til julaften.</p>

    <h2>Deling</h2>
    <p>Etter en natt kan barnet dele et bilde av morgenen eller diplomet. Deling ligger bak en foreldresperre og bruker enhetens vanlige delingsmeny. Spillet selv sender ingenting.</p>

    <h2>Kjøp i appen</h2>
    <p>Luke 5–24 låses opp med ett engangskjøp, som ligger bak en foreldresperre og behandles av Apple (App Store) eller Google (Google Play). Vi får aldri navn, betalingsinformasjon, Apple-ID eller Google-konto. Spillet får bare vite om kjøpet er aktivt.</p>

    <h2>Barn</h2>
    <p>Spillet er laget for barn. Vi samler ikke inn personopplysninger fra noen, heller ikke fra barn. Kjøp, deling og varsler er beskyttet med en foreldresperre, og spillet har ingen lenker ut av appen.</p>

    <h2>Dine rettigheter</h2>
    <p>Vi har ingen personopplysninger om deg eller barnet ditt, så det finnes ingenting å gi innsyn i, rette eller slette. Har du spørsmål, ta kontakt. Du kan også klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>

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
<meta name="apple-itunes-app" content="app-id=6840378287">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#160d2e">
<link rel="canonical" href="{url(lang, page)}">
<link rel="alternate" hreflang="en" href="{url('en', page)}">
<link rel="alternate" hreflang="nb" href="{url('nb', page)}">
<link rel="alternate" hreflang="x-default" href="{url('en', page)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url(lang, page)}">
<meta property="og:image" content="{BASE}assets/og-{lang}.jpg">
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
    art = f'{p}assets/art/'
    shots = '\n      '.join(f'<img src="{p}assets/screens/{lang}_{f}.webp" width="1300" height="598" loading="lazy" alt="{a}">' for f, a in t['shots'])
    promises = '\n      '.join(f'<div class="promise glass"><div class="tick">✓</div><div><b>{a}</b><span>{b}</span></div></div>' for a, b in t['promises'])
    steps = '\n      '.join(f'<div class="step glass"><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    pranks = '\n      '.join(f'<div class="prank glass"><img src="{art}prank_{i}.webp" alt="" loading="lazy"><b>{n}</b><span>{q}</span></div>' for i, n, q in t['pranks'])
    family = '\n      '.join(f'<div class="person glass"><img src="{art}{i}.webp" alt="" loading="lazy"><b>{n}</b><span>{d}</span></div>' for i, n, d in t['family'])
    feats = '\n      '.join(f'<div class="card glass"><div class="ic" aria-hidden="true">{e}</div><h3>{a}</h3><p>{b}</p></div>' for e, a, b in t['feats'])
    free = ''.join(f'<li>{x}</li>' for x in t['free'])
    full = ''.join(f'<li>{x}</li>' for x in t['full'])
    faq = '\n      '.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    return head(t, t['title'], t['desc'], 'index') + nav(t, 'index') + f'''
<main class="wrap">
  <header class="hero">
    <div class="stage" aria-hidden="true">
      <img class="sneak" src="{art}tufs_sneak.webp" alt="">
      <div class="shelfbox"><img class="sit" src="{art}tufs_sit.webp" alt=""><img class="shelf" src="{art}shelf.webp" alt=""></div>
      <img class="throw" src="{art}tufs_throw.webp" alt="">
    </div>
    <h1>{t['h1a']} <span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><a class="cta" href="https://apps.apple.com/app/id6840378287">🎄 {t['cta']}</a><a class="cta" href="https://play.google.com/store/apps/details?id=no.knudegaard.rampenissen">🎁 {t['cta_play']}</a></div>
    <p class="note">{t['note']}</p>
  </header>

  <section class="teaser">
    <h2>{t['video_h']}</h2>
    <p class="sub">{t['video_sub']}</p>
    <video controls playsinline preload="none" width="720" height="1280" poster="{p}assets/video/teaser_en.jpg" aria-label="{t['video_h']}">
      <source src="{p}assets/video/teaser_en.mp4" type="video/mp4">
    </video>
  </section>

  <div class="shots">
    <div class="strip">
      {shots}
    </div>
  </div>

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
    <h2>{t['pranks_h']}</h2>
    <p class="sub">{t['pranks_sub']}</p>
    <div class="pranks">
      {pranks}
    </div>
  </section>

  <section>
    <h2>{t['family_h']}</h2>
    <p class="sub">{t['family_sub']}</p>
    <div class="family">
      {family}
    </div>
  </section>

  <section>
    <h2>{t['feats_h']}</h2>
    <p class="sub">{t['feats_sub']}</p>
    <div class="grid four">
      {feats}
    </div>
  </section>

  <section>
    <img class="cheer" src="{art}tufs_cheer.webp" alt="" loading="lazy">
    <h2>{t['price_h']}</h2>
    <p class="sub">{t['price_sub']}</p>
    <div class="plus">
      <div class="tier glass"><h3>{t['free_h']}</h3><p class="per">{t['free_per']}</p><ul>{free}</ul></div>
      <div class="tier best glass"><h3 class="crown">{t['full_h']}</h3><p class="per">{t['full_per']}</p><ul>{full}</ul></div>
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
