"""Builds the Doughnasty pages (English at the root, Norwegian in nb/). Run: python3 generate.py
The app links to /starterup/privacy.html from the shop; use /starterup/ as the support URL in App Store Connect."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = 'https://knudegaard.no/starterup/'
CSSV = '2'  # bump when style.css changes
UPDATED = {'en': '5 December 2026', 'nb': '5. desember 2026'}
CONTACT = {'en': 'https://knudegaard.no/en/?app=starterup#kontakt', 'nb': 'https://knudegaard.no/?app=starterup#kontakt'}

T = {
'en': dict(
    lang='en', p='', locale='en_US', name='Doughnasty',
    pages={'index': 'index.html', 'privacy': 'privacy.html'},
    other_pages={'index': 'nb/', 'privacy': 'nb/personvern.html'},
    nav_home='Home', nav_play='How to play', nav_support='Support', nav_privacy='Privacy',
    title='Doughnasty – build a pizzeria empire with a grumpy sourdough',
    desc='Take over Nonna’s rusty food truck and her 120-year-old talking sourdough starter. Grow, bake and serve your way to a pizzeria chain. For iPhone, iPad and Android. No ads, no tracking.',
    h1a='Grow it. Bake it.', h1b='Beat Padre.',
    lead='Nonna has gone round the world and left you her rusty food truck – and Madre, a 120-year-old sourdough starter with opinions. Build a pizzeria chain and win the family feud on taste.',
    cta='Download on the App Store', cta_play='Get it on Google Play',
    note='Out now for iPhone, iPad and Android · Free to play · No ads · The game is in English',
    promises=[('No ads', 'Not between orders, not for rewards, not anywhere.'),
              ('No tracking', 'No accounts, no analytics, no data collected by us.'),
              ('Play at your pace', 'Ovens, gardens and animals keep working while you are away.'),
              ('Fair', 'Everything in the game can be earned by playing.')],
    how_h='How to play', how_sub='A cosy farm-to-pizza game. Plant, bake, serve and grow.',
    steps=[('Grow', 'Plant wheat, tomatoes and basil in the garden, and look after the cow and the hens.'),
           ('Bake', 'Make dough, sauce and cheese in the kitchen machines, then slide pizzas into the wood-fired oven.'),
           ('Serve', 'Regulars line up at the truck with their own orders, stories and tips.'),
           ('Grow the chain', 'Restore the town, open new branches and send boats off with orders from the harbour.')],
    rivals_h='A family feud in two jars', rivals_sub='Split from the same dough in 1906. Only one of them can be the real thing.',
    rivals=[('madre', 'Madre', 'Your starter. Grumpy, dramatic, Italian and always right. She rises as you level up.'),
            ('padre', 'Padre', 'Her twin. Black, glossy and owned by the TV chef Lorenzo Lustro. Has a monocle. Thinks he is better.')],
    feats_h='Lots to do on the piazza', feats_sub='Every level opens something new.',
    feats=[('Mini-games', 'Time the oven, milk the cow, turn the cranks on the kitchen machines and knead the dough by hand.'),
           ('Regulars with stories', 'The Mayor, the Professor, Sir Slice and more, each with their own little storyline.'),
           ('Postcards from Nonna', 'Nonna writes from her trip round the world, with new recipes and gossip.'),
           ('The harbour', 'Fill crates for the boats before they sail and get rare rewards back.'),
           ('Weekly Pizza-off', 'Beat Padre’s pizza of the week on Lorenzo Lustro’s TV show.'),
           ('Widget and Live Activity', 'See when the oven is done on the Home Screen and the Lock Screen.')],
    shop_h='Free to play', shop_sub='Doughnasty is free with no ads. Purchases are optional and only speed things up or look nice.',
    free_h='Free', free_per='The whole game',
    free=['All recipes, machines, animals and the town', 'The story with Madre, Padre and Nonna', 'One free truffle every day', 'The free track of the monthly Postcard Pass'],
    paid_h='Optional purchases', paid_per='Through the App Store or Google Play',
    paid=['Truffles in four pack sizes', 'Starter Pack <span>(once only)</span>', 'Postcard Pass <span>(one month, does not renew)</span>', 'La Famiglia <span>(monthly or yearly subscription: double tips, 3 truffles a day and a golden crown for Madre)</span>'],
    faq_h='Support', faq_sub='Questions players often ask.',
    faq=[('How do I restore my purchases?', 'Tap the truffle counter at the top to open the shop, scroll down and tap <strong>Restore purchases</strong>. Use the same Apple ID (iPhone and iPad) or Google account (Android) you bought with.'),
         ('How do I cancel La Famiglia?', 'Open <strong>Settings</strong> on your iPhone, tap your name and then <strong>Subscriptions</strong>. On Android, open the <strong>Google Play</strong> app, tap your profile picture, then <strong>Payments &amp; subscriptions</strong> › <strong>Subscriptions</strong>. Cancel at least 24 hours before the period ends. You keep the benefits until then.'),
         ('Is my progress saved?', 'Yes, automatically on your iPhone and, if you are signed in to iCloud, in your own iCloud account too. On a new iPhone or after reinstalling, open the game signed in with the same Apple ID and it picks up where you left off. On Android, progress is saved on the phone and can follow you to a new phone through Google backup. Progress does not move between iPhone and Android.'),
         ('A purchase didn’t arrive.', 'Close the game completely and open it again; the App Store or Google Play delivers it on the next start. If it still doesn’t show up, tap Restore purchases or contact us.')],
    contact_h='Something else?', contact='Tell us which phone and iOS or Android version you have, and we will get back to you.', contact_btn='Contact support',
    footer='A game from', company='Knudegaard Apps',
),
'nb': dict(
    lang='nb', p='../', locale='nb_NO', name='Doughnasty',
    pages={'index': 'index.html', 'privacy': 'personvern.html'},
    other_pages={'index': '../', 'privacy': '../privacy.html'},
    nav_home='Forsiden', nav_play='Slik spiller du', nav_support='Hjelp', nav_privacy='Personvern',
    title='Doughnasty – bygg en pizzakjede med en gretten surdeig',
    desc='Ta over Nonnas rustne matvogn og den 120 år gamle surdeigsstarteren hennes som snakker. Dyrk, bak og server deg fram til en pizzakjede. For iPhone, iPad og Android. Ingen reklame, ingen sporing.',
    h1a='Dyrk. Bak.', h1b='Slå Padre.',
    lead='Nonna har reist jorda rundt og latt deg ta over den rustne matvogna hennes – og Madre, en 120 år gammel surdeigsstarter med meninger om alt. Bygg en pizzakjede og vinn familiefeiden på smak.',
    cta='Last ned i App Store', cta_play='Last ned på Google Play',
    note='Ute nå for iPhone, iPad og Android · Gratis å spille · Ingen reklame · Spillet er på engelsk',
    promises=[('Ingen reklame', 'Ikke mellom bestillingene, ikke for belønninger, ingen steder.'),
              ('Ingen sporing', 'Ingen kontoer, ingen analyse, ingen data samlet inn av oss.'),
              ('Spill i ditt tempo', 'Ovner, hage og dyr jobber videre mens du er borte.'),
              ('Rettferdig', 'Alt i spillet kan tjenes ved å spille.')],
    how_h='Slik spiller du', how_sub='Et koselig spill fra åker til pizza. Plant, bak, server og voks.',
    steps=[('Dyrk', 'Plant hvete, tomater og basilikum i hagen, og stell kua og hønene.'),
           ('Bak', 'Lag deig, saus og ost i kjøkkenmaskinene, og skyv pizzaene inn i vedovnen.'),
           ('Server', 'Faste kunder står i kø ved vogna med egne bestillinger, historier og tips.'),
           ('Bygg kjeden', 'Sett byen i stand, åpne nye filialer og send båter av gårde med bestillinger fra havna.')],
    rivals_h='En familiefeide i to glass', rivals_sub='Delt fra samme deig i 1906. Bare én av dem kan være den ekte.',
    rivals=[('madre', 'Madre', 'Din starter. Gretten, dramatisk, italiensk og har alltid rett. Hun hever seg når du går opp i nivå.'),
            ('padre', 'Padre', 'Tvillingen hennes. Svart, blank og eid av TV-kokken Lorenzo Lustro. Har monokkel. Tror han er bedre.')],
    feats_h='Mye å gjøre på piazzaen', feats_sub='Hvert nivå åpner noe nytt.',
    feats=[('Minispill', 'Treff tiden i ovnen, melk kua, sveiv på kjøkkenmaskinene og elt deigen for hånd.'),
           ('Faste kunder med historier', 'Ordføreren, Professoren, Sir Slice og flere, hver med sin lille historie.'),
           ('Postkort fra Nonna', 'Nonna skriver fra reisen jorda rundt, med nye oppskrifter og sladder.'),
           ('Havna', 'Fyll kasser til båtene før de seiler, og få sjeldne belønninger tilbake.'),
           ('Ukentlig Pizza-off', 'Slå Padres ukespizza i TV-showet til Lorenzo Lustro.'),
           ('Widget og Live Activity', 'Se når ovnen er ferdig på Hjem-skjermen og låseskjermen.')],
    shop_h='Gratis å spille', shop_sub='Doughnasty er gratis og uten reklame. Kjøp er frivillige og gjør bare ting raskere eller finere.',
    free_h='Gratis', free_per='Hele spillet',
    free=['Alle oppskrifter, maskiner, dyr og hele byen', 'Historien med Madre, Padre og Nonna', 'Én gratis trøfle hver dag', 'Gratissporet i det månedlige Postkortpasset'],
    paid_h='Frivillige kjøp', paid_per='Gjennom App Store eller Google Play',
    paid=['Trøfler i fire pakkestørrelser', 'Startpakke <span>(bare én gang)</span>', 'Postkortpass <span>(én måned, fornyes ikke)</span>', 'La Famiglia <span>(abonnement per måned eller år: doble tips, 3 trøfler om dagen og gullkrone til Madre)</span>'],
    faq_h='Hjelp', faq_sub='Spørsmål spillere ofte stiller.',
    faq=[('Hvordan gjenoppretter jeg kjøp?', 'Trykk på trøfletelleren øverst for å åpne butikken, bla ned og trykk <strong>Restore purchases</strong>. Bruk samme Apple-ID (iPhone og iPad) eller Google-konto (Android) som du kjøpte med.'),
         ('Hvordan avslutter jeg La Famiglia?', 'Åpne <strong>Innstillinger</strong> på iPhonen, trykk på navnet ditt og så <strong>Abonnementer</strong>. På Android åpner du <strong>Google Play</strong>-appen, trykker på profilbildet og velger <strong>Betalinger og abonnementer</strong> › <strong>Abonnementer</strong>. Avslutt senest 24 timer før perioden går ut. Du beholder fordelene fram til da.'),
         ('Blir fremgangen lagret?', 'Ja, automatisk på iPhonen og, hvis du er logget på iCloud, også i din egen iCloud-konto. På en ny iPhone eller etter ny installasjon åpner du spillet med samme Apple-ID, så fortsetter du der du slapp. På Android lagres fremgangen på telefonen og kan bli med til en ny telefon via Google-sikkerhetskopi. Fremgangen flyttes ikke mellom iPhone og Android.'),
         ('Et kjøp kom ikke fram.', 'Lukk spillet helt og åpne det igjen; App Store eller Google Play leverer kjøpet ved neste oppstart. Kommer det fortsatt ikke, trykk Restore purchases eller kontakt oss.')],
    contact_h='Noe annet?', contact='Fortell hvilken telefon og iOS- eller Android-versjon du har, så svarer vi.', contact_btn='Kontakt oss',
    footer='Et spill fra', company='Knudegaard Apps',
),
}

PRIVACY = {
'en': ('Privacy Policy', 'Doughnasty collects no personal data. No ads, no tracking, no analytics.', f'''    <h1>Privacy Policy</h1>
    <p class="meta">Last updated: {UPDATED['en']}</p>
    <p class="summary"><strong>Short version:</strong> Doughnasty collects no personal data. There are no ads, no tracking, no analytics and no accounts, and the game never sends anything to us. On Android, Google’s Play Games component collects some data for Google, described below.</p>

    <h2>Who we are</h2>
    <p>Doughnasty is a pizzeria game for iPhone and Android made by Knudegaard Apps (org. no. 938 917 523), Eineråsen 21D, 4790 Lillesand, Norway, which is responsible for this policy. Contact: <a href="{CONTACT['en']}">our contact form</a>.</p>

    <h2>Data we collect</h2>
    <p>None. The game has no user accounts, no ads, no analytics and no third-party tracking or advertising tools, and it never sends data to us (we have no servers). What Google Play Games collects on Android is described below.</p>

    <h2>Data stored on your device and in your iCloud</h2>
    <p>Your progress (coins, truffles, recipes, buildings, the story and settings) is saved on your own iPhone, and the Home Screen widget reads a short summary of it from the same device. If you are signed in to iCloud, the game also keeps a copy of the same progress in your own iCloud account (Apple’s iCloud key-value storage), so you can continue on a new iPhone or after reinstalling. This copy is stored by Apple under your Apple ID; we cannot see or access it. You can turn it off under Settings › your name › iCloud. Deleting the app deletes the data on the iPhone.</p>
    <p>On Android, the same progress is saved in the app’s private storage on your phone, and the home screen widget reads a short summary from it. It can be included in your normal Google backup, which Google handles under your Google account; we cannot see it. Progress does not move between iPhone and Android. Deleting the app deletes the data on the phone.</p>

    <h2>Notifications, widget and Live Activity</h2>
    <p>If you allow notifications, the game schedules local reminders on your iPhone, for example when the oven is done or a boat is in port. The widget and the Live Activity on the Lock Screen show the same timers. Everything is created on the device; nothing is sent anywhere. On Android, the reminders and the home screen widget work the same way, on the phone only.</p>

    <h2>Game Center</h2>
    <p>If you are signed in to Game Center, your weekly Pizza-off score is sent to Apple’s Game Center for the leaderboard. This is handled by Apple under <a href="https://www.apple.com/legal/privacy/">Apple’s privacy policy</a>; we do not receive your Apple ID, name or contacts. You can turn Game Center off in the iPhone’s Settings.</p>

    <h2>Google Play Games (Android)</h2>
    <p>If you have Google Play Games, the game signs you in and sends your weekly Pizza-off score to the leaderboard. Other players may see your Play Games profile name and score, depending on your profile settings. Google’s component also collects your gamer identity (such as your gamer name and avatar), usage statistics and diagnostics, which Google uses to run and improve its service. The data is encrypted in transit and handled under Google’s <a href="https://policies.google.com/privacy">privacy policy</a>. We don’t receive your Google account details. The game works without Play Games, and you can manage or delete your game data in your Play Games profile settings.</p>

    <h2>In-app purchases</h2>
    <p>Truffles, the Starter Pack, the Postcard Pass and the La Famiglia subscription are bought through the App Store and processed by Apple. We never receive your name, payment details or Apple ID. The game only learns which purchases are active. Subscriptions are managed and cancelled in your Apple ID settings.</p>
    <p>On Android, the same purchases are made through Google Play and processed by Google; we never see your payment details or Google account. Subscriptions are managed and cancelled in Google Play under Payments &amp; subscriptions.</p>

    <h2>Children</h2>
    <p>The game is not aimed at young children. We collect no personal data from anyone, including children.</p>

    <h2>Your rights</h2>
    <p>Since we hold no personal data about you, there is nothing to access, correct or delete. Data held by Game Center or Google Play Games is managed through Apple or Google. If you have questions, contact us. You may also complain to the Norwegian Data Protection Authority (<a href="https://www.datatilsynet.no/en/">Datatilsynet</a>).</p>

    <h2>Changes</h2>
    <p>If the game changes in a way that affects privacy, we will update this page and the date above before the update is released.</p>'''),
'nb': ('Personvernerklæring', 'Doughnasty samler ikke inn personopplysninger. Ingen reklame, ingen sporing, ingen analyse.', f'''    <h1>Personvernerklæring</h1>
    <p class="meta">Sist oppdatert: {UPDATED['nb']}</p>
    <p class="summary"><strong>Kort fortalt:</strong> Doughnasty samler ikke inn personopplysninger. Ingen reklame, ingen sporing, ingen analyse og ingen kontoer, og spillet sender aldri noe til oss. På Android samler Googles Play Spill-komponent inn noen data for Google, se under.</p>

    <h2>Hvem vi er</h2>
    <p>Doughnasty er et pizzeriaspill for iPhone og Android laget av Knudegaard Apps (org.nr. 938 917 523), Eineråsen 21D, 4790 Lillesand, som er ansvarlig for denne erklæringen. Kontakt: <a href="{CONTACT['nb']}">kontaktskjemaet vårt</a>.</p>

    <h2>Hva vi samler inn</h2>
    <p>Ingenting. Spillet har ingen brukerkontoer, ingen reklame, ingen analyseverktøy og ingen sporings- eller reklameverktøy fra andre, og det sender aldri data til oss (vi har ingen servere). Hva Google Play Spill samler inn på Android, står under.</p>

    <h2>Data som lagres på enheten og i iCloud</h2>
    <p>Fremgangen din (mynter, trøfler, oppskrifter, bygninger, historien og innstillinger) lagres på din egen iPhone, og widgeten på Hjem-skjermen leser et kort sammendrag fra den samme enheten. Er du logget på iCloud, lagrer spillet også en kopi av den samme fremgangen i din egen iCloud-konto (Apples iCloud nøkkel-verdi-lagring), slik at du kan fortsette på en ny iPhone eller etter at appen er installert på nytt. Kopien lagres av Apple under din Apple-ID; vi kan ikke se den eller få tilgang til den. Du kan slå det av under Innstillinger › navnet ditt › iCloud. Sletter du appen, slettes dataene på iPhonen.</p>
    <p>På Android lagres den samme fremgangen i appens private lagring på telefonen, og widgeten på startskjermen leser et kort sammendrag derfra. Den kan bli med i den vanlige Google-sikkerhetskopien, som Google håndterer under Google-kontoen din; vi kan ikke se den. Fremgangen flyttes ikke mellom iPhone og Android. Sletter du appen, slettes dataene på telefonen.</p>

    <h2>Varsler, widget og Live Activity</h2>
    <p>Tillater du varsler, legger spillet inn lokale påminnelser på iPhonen, for eksempel når ovnen er ferdig eller en båt ligger i havn. Widgeten og Live Activity på låseskjermen viser de samme tidtakerne. Alt lages på enheten; ingenting sendes noe sted. På Android virker påminnelsene og widgeten på samme måte, bare på telefonen.</p>

    <h2>Game Center</h2>
    <p>Er du logget inn i Game Center, sendes poengsummen din fra den ukentlige Pizza-off til Apples Game Center for ledertavla. Dette håndteres av Apple etter <a href="https://www.apple.com/no/legal/privacy/">Apples personvernerklæring</a>; vi får ikke Apple-ID, navn eller kontakter. Du kan slå av Game Center i Innstillinger på iPhonen.</p>

    <h2>Google Play Spill (Android)</h2>
    <p>Har du Google Play Spill, logger spillet deg inn og sender poengsummen din fra den ukentlige Pizza-off til ledertavla. Andre spillere kan se Play Spill-profilnavnet og poengsummen din, avhengig av profilinnstillingene dine. Googles komponent samler også inn spilleridentiteten din (som spillernavn og avatar), bruksstatistikk og diagnostikk, som Google bruker til å drive og forbedre tjenesten. Dataene krypteres under overføring og behandles etter <a href="https://policies.google.com/privacy?hl=no">Googles personvernregler</a>. Vi får ikke opplysninger om Google-kontoen din. Spillet virker uten Play Spill, og du kan administrere eller slette spilldataene dine i profilinnstillingene i Play Spill.</p>

    <h2>Kjøp i appen</h2>
    <p>Trøfler, startpakken, Postkortpasset og abonnementet La Famiglia kjøpes gjennom App Store og behandles av Apple. Vi får aldri navn, betalingsinformasjon eller Apple-ID. Spillet får bare vite hvilke kjøp som er aktive. Abonnementer administreres og avsluttes i innstillingene for Apple-ID-en din.</p>
    <p>På Android gjøres de samme kjøpene gjennom Google Play og behandles av Google; vi ser aldri betalingsinformasjon eller Google-kontoen din. Abonnementer administreres og avsluttes i Google Play under Betalinger og abonnementer.</p>

    <h2>Barn</h2>
    <p>Spillet er ikke laget for små barn. Vi samler ikke inn personopplysninger fra noen, heller ikke fra barn.</p>

    <h2>Dine rettigheter</h2>
    <p>Vi har ingen personopplysninger om deg, så det finnes ingenting å gi innsyn i, rette eller slette. Data hos Game Center eller Google Play Spill administreres via Apple eller Google. Har du spørsmål, ta kontakt. Du kan også klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>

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
<meta name="theme-color" content="#1c0f0a">
<meta name="apple-itunes-app" content="app-id=6842380526">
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
    rivals = '\n      '.join(f'<div class="rival glass"><img src="{p}assets/{i}.webp" alt="" loading="lazy"><div><b>{n}</b><span>{d}</span></div></div>' for i, n, d in t['rivals'])
    feats = '\n      '.join(f'<div class="card glass"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['feats'])
    free = ''.join(f'<li>{x}</li>' for x in t['free'])
    paid = ''.join(f'<li>{x}</li>' for x in t['paid'])
    faq = '\n      '.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    return head(t, t['title'], t['desc'], 'index') + nav(t, 'index') + f'''
<main class="wrap">
  <header class="hero">
    <div class="stage" aria-hidden="true">
      <img src="{p}assets/madre.webp" alt="">
      <img class="padre" src="{p}assets/padre.webp" alt="">
    </div>
    <h1>{t['h1a']} <span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <div class="ctas"><a class="cta" href="https://apps.apple.com/app/id6842380526">{t['cta']}</a><a class="cta" href="https://play.google.com/store/apps/details?id=no.knudegaard.doughempire">{t['cta_play']}</a></div>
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

  <img class="scene" src="{p}assets/kitchen.webp" width="1200" height="675" loading="lazy" alt="">

  <section>
    <h2>{t['rivals_h']}</h2>
    <p class="sub">{t['rivals_sub']}</p>
    <div class="rivals">
      {rivals}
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
