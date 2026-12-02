"""Builds the Junk Kings pages (English at the root, Norwegian in nb/). Run: python3 generate.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BASE = 'https://knudegaard.no/junkkings/'
UPDATED = {'en': '2 December 2026', 'nb': '2. desember 2026'}
CONTACT = {'en': 'https://knudegaard.no/en/?app=junkkings#kontakt', 'nb': 'https://knudegaard.no/?app=junkkings#kontakt'}

T = {
'en': dict(
    lang='en', p='', locale='en_US',
    pages=dict(index='index.html', support='support.html', privacy='privacy.html', terms='terms.html'),
    other_pages=dict(index='nb/', support='nb/hjelp.html', privacy='nb/personvern.html', terms='nb/vilkar.html'),
    nav_play='How to play', nav_pass='Junk Pass', nav_support='Support', nav_privacy='Privacy', nav_terms='Terms of Use', nav_home='Home',
    title='Junk Kings – Build a junkyard. Wreck the neighbours.',
    desc='Junk Kings is a papercraft strategy game for iPhone and iPad. Build a base out of scrap, raid other junkyards, win live card duels and join a gang. No ads.',
    h1a='Build a junkyard.', h1b='Wreck the neighbours.',
    lead='Duct-tape a kingdom together out of washing machines, car wrecks and a rubber duck with a grudge. Every building you place adds a card to your deck. Then go smash someone else’s lawn.',
    cta='Coming soon to the App Store', note='Free · For iPhone and iPad · No ads',
    shots=[('01-base', 'Your junkyard base with the golden throne'), ('02-duel', 'A duel in full swing: troops storm the rival throne')],
    promises=[('No ads. Ever.', 'Not between battles, not for rewards, not anywhere.'), ('No pay-to-win', 'You can’t buy troops, levels or bins. Purchases are a season pass and throne skins.'),
              ('Fair play', 'Every battle is a deterministic simulation, so replays and live duels show exactly what happened.'), ('Private', 'No ads, no tracking, no analytics. Only what the game needs goes online.')],
    play_h='How to play', play_sub='Easy to start. Hard to stop rearranging your walls.',
    steps=[('Build your deck', 'Barracks, slingshot ranges, a gull roost, a wizard’s van… Each building gives you cards to play in battle.'),
           ('Raid and duel', 'Raid other kings’ bases for scrap and bolts, or face a rival in a duel where you attack and defend at the same time.'),
           ('Upgrade the throne', 'A bigger throne unlocks new buildings, more tinkerers and tougher troops. Keep the rest of the base up with it.'),
           ('Climb the Scrap Trail', 'Trophies take you through new junkyards, each with its own look and rewards.')],
    modes_h='Three ways to fight', modes_sub='Pick your flavour of chaos.',
    modes=[('Raid', 'Attack another player’s saved base. Three stars for flattening the throne and most of the rest.'),
           ('Duel', 'Your base against theirs, both attacking at once. Break their card buildings and the cards vanish from their hand.'),
           ('Live', 'The same duel against a real person in real time through Game Center.'),
           ('Revenge', 'Someone poked your base? Watch the replay and hit back.')],
    feat_h='Lots to do in the yard', feat_sub='A season lasts six weeks. Then everyone starts again from the same pile of junk.',
    feats=[('Gangs', 'Join a gang, fill the weekly stash together, send troops to each other and chat with ready-made junk talk.'),
           ('Card collection', 'Collect stickers to rank up your cards. Each rank makes that card a little tougher.'),
           ('Scrap Lab', 'Research troops for good. Expensive, smelly, worth it.'),
           ('Diaper Level', 'Everything you do fills up your diaper. The heavier it gets, the more flies it attracts. That’s a good thing.'),
           ('Daily missions', 'Three missions a day, a weekly job and a login streak with free junk.'),
           ('Leaderboard', 'Top kings by trophies on Game Center.')],
    pass_h='Junk Pass', pass_sub='Junk Kings is free, with no ads. The Junk Pass is an optional season pass with an extra reward track.',
    free_t='Free', free_per='Everything you need to play',
    free=['All buildings, troops and cards', 'Raids, duels, live duels and revenge', 'Gangs, missions and the Scrap Trail', 'The free reward track in every season'],
    full_t='Junk Pass', full_per='One season · no auto-renewal',
    full=['The premium reward track for the season you buy it in', 'Extra scrap and bolts', 'Five king frames for your profile (cosmetic)', 'Throne skins are sold separately <span>(Golden Throne, Royal Flush, Bouncy Throne, Fridge Fortress, Cart Chariot)</span>', '<b>Junk Pass+</b>: everything above, 15 tiers head start and a Pass+ throne skin you keep'],
    footer='Made in Norway by', company='Knudegaard Apps',
),
'nb': dict(
    lang='nb', p='../', locale='nb_NO',
    pages=dict(index='index.html', support='hjelp.html', privacy='personvern.html', terms='vilkar.html'),
    other_pages=dict(index='../', support='../support.html', privacy='../privacy.html', terms='../terms.html'),
    nav_play='Slik spiller du', nav_pass='Junk Pass', nav_support='Hjelp', nav_privacy='Personvern', nav_terms='Vilkår', nav_home='Forside',
    title='Junk Kings – Bygg en skraphaug. Knus naboene.',
    desc='Junk Kings er et strategispill i papp og teip for iPhone og iPad. Bygg en base av skrap, plyndre andres skraphauger, vinn kortdueller og bli med i en gjeng. Ingen reklame.',
    h1a='Bygg en skraphaug.', h1b='Knus naboene.',
    lead='Teip sammen et kongerike av vaskemaskiner, bilvrak og en gummiand med et horn i siden. Hver bygning du setter opp, gir et kort i kortstokken. Så går du og ødelegger plenen til noen andre.',
    cta='Kommer snart i App Store', note='Gratis · For iPhone og iPad · Ingen reklame · Spillet er på engelsk',
    shots=[('01-base', 'Skraphaugen din med gulltronen'), ('02-duel', 'En duell i full gang: troppene stormer rivalens trone')],
    promises=[('Ingen reklame. Aldri.', 'Ikke mellom kampene, ikke for belønninger, ingen steder.'), ('Ingen betal-for-å-vinne', 'Du kan ikke kjøpe tropper, nivåer eller søppeldunker. Kjøp er et sesongpass og troneskins.'),
              ('Rettferdig', 'Hver kamp er en fast simulering, så repriser og live-dueller viser nøyaktig hva som skjedde.'), ('Privat', 'Ingen reklame, ingen sporing, ingen analyse. Bare det spillet trenger, går på nett.')],
    play_h='Slik spiller du', play_sub='Lett å begynne. Vanskelig å slutte å flytte på murene.',
    steps=[('Bygg kortstokken', 'Brakker, sprettert-baner, måkereir, en trollmannsbil … Hver bygning gir kort du kan spille i kamp.'),
           ('Plyndre og duellere', 'Angrip andre kongers baser for skrap og bolter, eller møt en rival i en duell der dere angriper og forsvarer samtidig.'),
           ('Oppgrader tronen', 'En større trone låser opp nye bygninger, flere arbeidere og sterkere tropper. Hold resten av basen oppe med den.'),
           ('Klatre på Scrap Trail', 'Trofeer tar deg gjennom nye skraphauger, hver med sitt eget utseende og sine egne belønninger.')],
    modes_h='Tre måter å slåss på', modes_sub='Velg din type kaos.',
    modes=[('Raid', 'Angrip en annen spillers lagrede base. Tre stjerner for å jevne tronen og det meste av resten med jorda.'),
           ('Duell', 'Din base mot deres, begge angriper samtidig. Knus kortbygningene deres, så forsvinner kortene fra hånda deres.'),
           ('Live', 'Den samme duellen mot et ekte menneske i sanntid via Game Center.'),
           ('Hevn', 'Har noen pirket i basen din? Se reprisen og slå tilbake.')],
    feat_h='Mye å gjøre på tomta', feat_sub='En sesong varer seks uker. Så starter alle på nytt fra den samme skraphaugen.',
    feats=[('Gjenger', 'Bli med i en gjeng, fyll ukens lager sammen, send tropper til hverandre og chat med ferdige skraptaler.'),
           ('Kortsamling', 'Samle klistremerker for å rangere opp kortene. Hver rang gjør kortet litt tøffere.'),
           ('Skraplaben', 'Forsk på tropper for godt. Dyrt, stinkende, verdt det.'),
           ('Bleienivå', 'Alt du gjør fyller bleia. Jo tyngre den blir, jo flere fluer. Det er bra.'),
           ('Daglige oppdrag', 'Tre oppdrag om dagen, en ukeoppgave og en innloggingsrekke med gratis skrap.'),
           ('Toppliste', 'De beste kongene etter trofeer på Game Center.')],
    pass_h='Junk Pass', pass_sub='Junk Kings er gratis og uten reklame. Junk Pass er et valgfritt sesongpass med et ekstra belønningsspor.',
    free_t='Gratis', free_per='Alt du trenger for å spille',
    free=['Alle bygninger, tropper og kort', 'Raid, dueller, live-dueller og hevn', 'Gjenger, oppdrag og Scrap Trail', 'Det gratis belønningssporet hver sesong'],
    full_t='Junk Pass', full_per='Én sesong · fornyes ikke',
    full=['Premiesporet for sesongen du kjøper det i', 'Ekstra skrap og bolter', 'Fem kongerammer til profilen (kosmetisk)', 'Troneskins selges for seg <span>(Golden Throne, Royal Flush, Bouncy Throne, Fridge Fortress, Cart Chariot)</span>', '<b>Junk Pass+</b>: alt over, 15 trinn forsprang og et Pass+-troneskin du beholder'],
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
<meta property="og:image" content="{BASE}assets/og.png">
<meta property="og:locale" content="{t['locale']}">
<meta name="theme-color" content="#3a2414">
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
        extra = f'<a class="hide-sm" href="#play">{t["nav_play"]}</a>\n    <a class="hide-sm" href="#pass">{t["nav_pass"]}</a>\n    '
    en_cur = ' aria-current="page"' if t['lang'] == 'en' else ''
    nb_cur = ' aria-current="page"' if t['lang'] == 'nb' else ''
    other = t['other_pages'][page]
    en_link = other if t['lang'] == 'nb' else pg[page] if page != 'index' else './'
    nb_link = other if t['lang'] == 'en' else pg[page] if page != 'index' else './'
    return f'''<nav class="wrap"><div class="bar">
  <a class="logo" href="./"><img src="{t['p']}assets/icon-256.png" alt="">Junk Kings</a>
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
  © 2026 Junk Kings · {t['footer']} <a href="https://knudegaard.no/{'' if t['lang'] == 'nb' else 'en/'}">{t['company']}</a>
</footer>
</body>
</html>
'''


def index(t):
    p = t['p']
    shots = '\n      '.join(f'<img src="{p}assets/screens/{f}.webp" width="1600" height="736" loading="lazy" alt="{a}">' for f, a in t['shots'])
    promises = '\n      '.join(f'<div class="promise glass"><div class="tick">✓</div><div><b>{a}</b><span>{b}</span></div></div>' for a, b in t['promises'])
    steps = '\n      '.join(f'<div class="step glass"><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    modes = '\n      '.join(f'<div class="zone z{k + 1}"><b>{n}</b><span>{d}</span></div>' for k, (n, d) in enumerate(t['modes']))
    feats = '\n      '.join(f'<div class="card glass"><h3>{a}</h3><p>{b}</p></div>' for a, b in t['feats'])
    free = ''.join(f'<li>{x}</li>' for x in t['free'])
    full = ''.join(f'<li>{x}</li>' for x in t['full'])
    return head(t, t['title'], t['desc'], 'index') + nav(t, 'index') + f'''
<main class="wrap">
  <header class="hero">
    <img class="kingicon" src="{p}assets/icon-256.png" width="120" height="120" alt="">
    <h1>{t['h1a']}<br><span class="grad">{t['h1b']}</span></h1>
    <p class="lead">{t['lead']}</p>
    <span class="cta soon"> {t['cta']}</span>
    <p class="note">{t['note']}</p>
  </header>

  <section class="shots" aria-label="Screenshots">
    <div class="strip wide">
      {shots}
    </div>
  </section>

  <section>
    <div class="promises">
      {promises}
    </div>
  </section>

  <section id="play">
    <h2>{t['play_h']}</h2>
    <p class="sub">{t['play_sub']}</p>
    <div class="steps">
      {steps}
    </div>
  </section>

  <section id="modes">
    <h2>{t['modes_h']}</h2>
    <p class="sub">{t['modes_sub']}</p>
    <div class="zones">
      {modes}
    </div>
  </section>

  <section id="features">
    <h2>{t['feat_h']}</h2>
    <p class="sub">{t['feat_sub']}</p>
    <div class="grid">
      {feats}
    </div>
  </section>

  <section id="pass">
    <h2>{t['pass_h']}</h2>
    <p class="sub">{t['pass_sub']}</p>
    <div class="plus">
      <div class="tier glass">
        <h3>{t['free_t']}</h3>
        <div class="per">{t['free_per']}</div>
        <ul>{free}</ul>
      </div>
      <div class="tier glass best">
        <h3><span class="crown">♛ {t['full_t']}</span></h3>
        <div class="per">{t['full_per']}</div>
        <ul>{full}</ul>
      </div>
    </div>
  </section>
</main>
''' + footer(t, 'index')


def doc(t, page, title, desc, body):
    return head(t, f'{title} – Junk Kings', desc, page) + nav(t, page) + f'''
<main class="wrap">
  <article class="doc glass">
{body}
  </article>
</main>
''' + footer(t, page)


SUPPORT = {
'en': ('Support', 'Help with Junk Kings: playing, gangs, the Junk Pass, iCloud, data and contact.', f'''    <h1>Support</h1>
    <p class="meta">We read every message and usually reply within a day or two.</p>
    <p class="summary">Write to us through the <a href="{CONTACT['en']}">contact form</a>. If something went wrong, tell us your iPhone or iPad model, iOS version and what happened. A screenshot helps a lot.</p>

    <h2>Playing</h2>
    <details><summary>Where do my cards come from?</summary><p>From your buildings. Every building that gives troops or spells adds its cards to your deck. Build more and you get more to play with; upgrade the building and its troops get stronger.</p></details>
    <details><summary>Why can’t I upgrade the throne?</summary><p>From throne level 3, at least half of the buildings your throne allows (not walls, traps, mines or sawmills) must be at the level just below the throne. The button tells you how many are missing.</p></details>
    <details><summary>Why did my builders stop?</summary><p>If your phone’s clock is set back in time, builders, rewards and junk piles take a tea break until the clock catches up. Set the time to automatic in Settings → General → Date &amp; Time.</p></details>
    <details><summary>What happens when the season ends?</summary><p>A season lasts six weeks. Then everyone starts again from a fresh base. Your game name, Diaper Level, skins and statistics stay. Open your Junk Bins before the season ends, because unopened bins are recycled.</p></details>
    <details><summary>Can I replay the tutorial?</summary><p>Yes. Tap your profile picture in the top left and choose Tutorial.</p></details>

    <h2>Gangs and chat</h2>
    <details><summary>I can’t find or join a gang</summary><p>Gangs need iCloud. Make sure you are signed in under Settings → [your name] then open the game again. A gang can have up to 30 members.</p></details>
    <details><summary>Someone is being rude in chat</summary><p>Gang chat only uses ready-made phrases, so nobody can type their own text. You can still mute a player, or report a player or a single chat line, from the gang screen. Our moderators look at every report.</p></details>
    <details><summary>Our Boss disappeared</summary><p>If the Boss has been away for two weeks, the gang gets a new Boss automatically: the Boss’s chosen successor, otherwise the Foreman with the most trophies, otherwise the member with the most. Everyone moves along with the gang.</p></details>

    <h2>Junk Pass and purchases</h2>
    <details><summary>What is the Junk Pass?</summary><p>An optional pass for one season that opens the premium reward track. It does not renew by itself. Pass sales close for the last week of each season. Junk Pass+ adds a 15-tier head start and a throne skin you keep; if you already have the pass, you only pay the difference. Throne skins are separate, one-time purchases that you keep.</p></details>
    <details><summary>What is the Founder’s Pack?</summary><p>A one-time launch pack: the Founder’s Recliner throne, a Founder ring around your king and the Junk Pass for the season you buy it in. It is only sold for a limited time after launch.</p></details>
    <details><summary>What’s in a Junk Bin?</summary><p>Scrap, bolts and stickers for your cards, with a small chance of a jackpot. Tap “Odds” in the game to see the exact chances before you open one. Bins can’t be bought.</p></details>
    <details><summary>I bought something but it’s not active</summary><p>Open your profile and tap “Restore”. Make sure you are signed in with the same Apple Account you bought with. A pass only counts for the season it was bought in.</p></details>
    <details><summary>How do I get a refund?</summary><p>Purchases are handled by Apple. Request a refund at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>

    <h2>Data</h2>
    <details><summary>Will I lose my progress if I change phones?</summary><p>No, as long as you’re signed in to iCloud. Junk Kings saves your junkyard to your own iCloud, and a new phone offers to load it the first time you open the game. Purchases can always be restored with “Restore”.</p></details>
    <details><summary>How do I delete my online data?</summary><p>Open your profile and tap “Delete my online data”. It removes your base, gang membership and your gang chat lines from the online junkyard. Your progress on the phone stays. See the <a href="privacy.html">privacy policy</a> for details.</p></details>'''),
'nb': ('Hjelp', 'Hjelp med Junk Kings: spillet, gjenger, Junk Pass, iCloud, data og kontakt.', f'''    <h1>Hjelp</h1>
    <p class="meta">Vi leser alle meldinger og svarer vanligvis innen en dag eller to.</p>
    <p class="summary">Skriv til oss via <a href="{CONTACT['nb']}">kontaktskjemaet</a>. Har noe gått galt, fortell hvilken iPhone eller iPad og iOS-versjon du har og hva som skjedde. Et skjermbilde hjelper mye. Spillet er på engelsk, så knappenavnene under står på engelsk.</p>

    <h2>Spillet</h2>
    <details><summary>Hvor kommer kortene fra?</summary><p>Fra bygningene. Hver bygning som gir tropper eller trylleformler, legger kortene sine i kortstokken. Bygg mer, så får du mer å spille med; oppgrader bygningen, så blir troppene sterkere.</p></details>
    <details><summary>Hvorfor kan jeg ikke oppgradere tronen?</summary><p>Fra trone nivå 3 må minst halvparten av bygningene tronen tillater (ikke murer, feller, gruver og sagbruk) stå på nivået rett under tronen. Knappen viser hvor mange som mangler.</p></details>
    <details><summary>Hvorfor stoppet arbeiderne?</summary><p>Stilles klokka på telefonen tilbake, tar arbeidere, belønninger og skraphauger en «tea break» til klokka har tatt igjen. Sett tiden til automatisk under Innstillinger → Generelt → Dato og tid.</p></details>
    <details><summary>Hva skjer når sesongen er over?</summary><p>En sesong varer seks uker. Så starter alle på nytt med en ny base. Spillnavn, bleienivå, skins og statistikk beholdes. Åpne søppeldunkene før sesongen slutter, for uåpnede dunker resirkuleres.</p></details>
    <details><summary>Kan jeg se opplæringen igjen?</summary><p>Ja. Trykk på profilbildet øverst til venstre og velg «Tutorial».</p></details>

    <h2>Gjenger og chat</h2>
    <details><summary>Jeg finner ingen gjeng eller kommer ikke inn</summary><p>Gjenger krever iCloud. Sjekk at du er logget inn under Innstillinger → [navnet ditt] og åpne spillet igjen. En gjeng kan ha opptil 30 medlemmer.</p></details>
    <details><summary>Noen er frekke i chatten</summary><p>Gjengchatten har bare ferdige fraser, så ingen kan skrive egen tekst. Du kan likevel dempe en spiller, eller rapportere en spiller eller en enkelt chatlinje, fra gjengskjermen. Moderatorene våre ser på alle rapporter.</p></details>
    <details><summary>Bossen vår er borte</summary><p>Har Bossen vært borte i to uker, får gjengen ny Boss automatisk: den Bossen har valgt, ellers Foremannen med flest trofeer, ellers medlemmet med flest. Alle flytter med gjengen.</p></details>

    <h2>Junk Pass og kjøp</h2>
    <details><summary>Hva er Junk Pass?</summary><p>Et valgfritt pass for én sesong som åpner premiesporet med belønninger. Det fornyes ikke av seg selv. Salget stenger den siste uka av hver sesong. Junk Pass+ gir i tillegg 15 trinn forsprang og et troneskin du beholder; har du allerede passet, betaler du bare mellomlegget. Troneskins er egne engangskjøp som du beholder.</p></details>
    <details><summary>Hva er Founder-pakken?</summary><p>En engangspakke ved lansering: tronen Founder’s Recliner, en Founder-ring rundt kongen din og Junk Pass for sesongen du kjøper den i. Den selges bare en begrenset tid etter lansering.</p></details>
    <details><summary>Hva er i en søppeldunk?</summary><p>Skrap, bolter og klistremerker til kortene, med en liten sjanse for jackpot. Trykk «Odds» i spillet for å se de nøyaktige sjansene før du åpner. Dunker kan ikke kjøpes.</p></details>
    <details><summary>Jeg har kjøpt noe, men det er ikke aktivt</summary><p>Åpne profilen og trykk «Restore». Du må være logget inn med samme Apple-konto som du kjøpte med. Et pass gjelder bare sesongen det ble kjøpt i.</p></details>
    <details><summary>Hvordan får jeg pengene tilbake?</summary><p>Kjøp håndteres av Apple. Be om refusjon på <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>

    <h2>Data</h2>
    <details><summary>Mister jeg fremgangen hvis jeg bytter telefon?</summary><p>Nei, så lenge du er logget inn i iCloud. Junk Kings lagrer skraphaugen din i din egen iCloud, og en ny telefon tilbyr å hente den første gang du åpner spillet. Kjøp kan alltid gjenopprettes med «Restore».</p></details>
    <details><summary>Hvordan sletter jeg dataene mine på nett?</summary><p>Åpne profilen og trykk «Delete my online data». Det fjerner basen, gjengmedlemskapet og chatlinjene dine i gjengen fra nett. Fremgangen på telefonen blir. Se <a href="personvern.html">personvernerklæringen</a> for detaljer.</p></details>'''),
}

PRIVACY = {
'en': ('Privacy Policy', 'What Junk Kings stores online, why, and how to delete it. No ads, no tracking and no analytics.', f'''    <h1>Privacy Policy</h1>
    <p class="meta">Effective {UPDATED['en']}</p>
    <p class="summary"><b>In short:</b> Junk Kings has no ads, no tracking and no analytics, and we never sell data. To let you raid other players and join gangs, the game stores your base, game name, trophies and gang activity in Apple’s iCloud (CloudKit) public database for this game. It is tied to an anonymous ID that Apple gives the game, not to your name, email or Apple Account. You can delete it from the game at any time. Everything else stays on your phone and in your own private iCloud, which only you can read.</p>

    <h2>Who we are</h2>
    <p>Junk Kings is a game for iPhone and iPad made by Knudegaard Apps (org. no. 938 917 523), Eineråsen 21D, 4790 Lillesand, Norway. Knudegaard Apps is the data controller. You can reach us through our <a href="{CONTACT['en']}">contact form</a>.</p>

    <h2>Stored on your phone</h2>
    <p>Your base, resources, cards, missions, statistics, settings and season progress are stored in the app’s private storage on your device. They can be included in your normal iCloud or computer backup, which Apple handles. They are removed if you delete the app.</p>
    <h2>Saved in your own iCloud</h2>
    <p>If you’re signed in to iCloud, a copy of the same progress is saved in the app’s private iCloud database. That database belongs to your Apple Account: we can’t read it, and other players can’t see it. It lets you continue on a new phone. You can delete it in the Settings app under your name › iCloud › Storage › Junk Kings.</p>

    <h2>Stored online (iCloud public database)</h2>
    <p>If you are signed in to iCloud, the game stores the following in the Junk Kings public database at Apple. Other players can see it in the game:</p>
    <ul>
      <li><b>Your base:</b> the layout and levels of your buildings, your game name, trophies and Diaper Level, so other players can raid it.</li>
      <li><b>Attack logs:</b> when you attack someone, a log of the battle (the cards played and when) is stored so the defender can watch the replay.</li>
      <li><b>Gang membership:</b> your game name, trophies, weekly stars, Diaper Level, role and a random game ID in the gang you join.</li>
      <li><b>Gang chat:</b> the ready-made phrases you post. You cannot type your own text.</li>
      <li><b>Reports:</b> if you report a player, the report (reason, the player and the chat line) is stored. Only our moderators can read it.</li>
    </ul>
    <p>Game names are made from fixed word lists (like “Sir Hubcap”), not typed in. Each record is linked to an anonymous user ID that Apple’s CloudKit creates for this game; we cannot see your name, email address or Apple Account. The legal basis is our contract with you (to provide the online parts of the game) and our legitimate interest in keeping the game fair and safe (moderation). Your base and gang data are kept until you delete them or stop playing; inactive gang memberships stop counting after two weeks. Data is stored by Apple (iCloud), which may process it outside the EEA under Apple’s safeguards.</p>

    <h2>Game Center</h2>
    <p>If you are signed in to Game Center, the game sends your trophies to the “Top kings” leaderboard and uses Game Center to find live duel opponents. During a live duel, the moves of both players are sent between the two phones through Game Center. Apple’s <a href="https://www.apple.com/legal/privacy/">privacy policy</a> applies. You can turn Game Center off in Settings → Game Center.</p>

    <h2>Notifications</h2>
    <p>If you allow it, the game schedules local notifications on your phone when a building is finished. They are created on the device; nothing is sent to us.</p>

    <h2>Purchases</h2>
    <p>The Junk Pass, Junk Pass+, the Founder’s Pack and throne skins are bought through the App Store. We never see your payment details. The game only checks with the App Store, on your device, what you own.</p>

    <h2>Children</h2>
    <p>Junk Kings is not made for young children. There is no free text, no ads and no tracking, and parents can limit purchases and Game Center with Screen Time.</p>

    <h2>Your rights and deleting data</h2>
    <p>Open your profile in the game and tap <b>“Delete my online data”</b>. It deletes your base, your gang membership and your gang chat lines from the public database. Attack logs on other players’ bases and reports you have sent can’t be deleted from the app; <a href="{CONTACT['en']}">contact us</a> and we will remove them. You can also ask us for access to or correction of your data. Deleting the app removes what is stored on your phone. You can complain to the Norwegian Data Protection Authority (<a href="https://www.datatilsynet.no/en/">Datatilsynet</a>).</p>

    <h2>Changes</h2>
    <p>If we change this policy, we’ll update this page and the date above.</p>

    <h2>Contact</h2>
    <p><a href="{CONTACT['en']}">Contact form at knudegaard.no</a></p>'''),
'nb': ('Personvern', 'Hva Junk Kings lagrer på nett, hvorfor og hvordan du sletter det. Ingen reklame, ingen sporing og ingen analyse.', f'''    <h1>Personvern</h1>
    <p class="meta">Gjelder fra {UPDATED['nb']}</p>
    <p class="summary"><b>Kort fortalt:</b> Junk Kings har ingen reklame, ingen sporing og ingen analyse, og vi selger aldri data. For at du skal kunne angripe andre spillere og være med i gjenger, lagrer spillet basen, spillnavnet, trofeene og gjengaktiviteten din i Apples iCloud (CloudKit), i en offentlig database for spillet. Det er knyttet til en anonym ID Apple gir spillet, ikke til navnet, e-posten eller Apple-kontoen din. Du kan slette det fra spillet når som helst. Alt annet blir på telefonen og i din egen private iCloud, som bare du kan lese.</p>

    <h2>Hvem vi er</h2>
    <p>Junk Kings er et spill for iPhone og iPad laget av Knudegaard Apps (org.nr. 938 917 523), Eineråsen 21D, 4790 Lillesand. Knudegaard Apps er behandlingsansvarlig. Du når oss via <a href="{CONTACT['nb']}">kontaktskjemaet</a>.</p>

    <h2>Lagret på telefonen</h2>
    <p>Basen, ressursene, kortene, oppdragene, statistikken, innstillingene og sesongfremgangen lagres i appens private lagring på enheten. De kan bli med i den vanlige sikkerhetskopien i iCloud eller på datamaskin, som Apple står for. De slettes hvis du sletter appen.</p>
    <h2>Lagret i din egen iCloud</h2>
    <p>Er du logget inn i iCloud, lagres en kopi av den samme fremgangen i appens private iCloud-database. Den tilhører Apple-kontoen din: vi kan ikke lese den, og andre spillere kan ikke se den. Den gjør at du kan fortsette på en ny telefon. Du kan slette den i Innstillinger-appen under navnet ditt › iCloud › Lagring › Junk Kings.</p>

    <h2>Lagret på nett (offentlig iCloud-database)</h2>
    <p>Er du logget inn i iCloud, lagrer spillet dette i Junk Kings’ offentlige database hos Apple. Andre spillere kan se det i spillet:</p>
    <ul>
      <li><b>Basen din:</b> oppsett og nivå på bygningene, spillnavn, trofeer og bleienivå, så andre kan angripe den.</li>
      <li><b>Angrepslogger:</b> når du angriper noen, lagres en logg av kampen (hvilke kort som ble spilt og når), så den som forsvarte kan se reprisen.</li>
      <li><b>Gjengmedlemskap:</b> spillnavn, trofeer, ukestjerner, bleienivå, rolle og en tilfeldig spill-ID i gjengen du blir med i.</li>
      <li><b>Gjengchat:</b> de ferdige frasene du sender. Du kan ikke skrive egen tekst.</li>
      <li><b>Rapporter:</b> rapporterer du en spiller, lagres rapporten (grunn, spilleren og chatlinjen). Bare moderatorene våre kan lese den.</li>
    </ul>
    <p>Spillnavn lages fra faste ordlister (som «Sir Hubcap») og skrives ikke inn. Hver post er knyttet til en anonym bruker-ID som Apples CloudKit lager for dette spillet; vi kan ikke se navnet, e-postadressen eller Apple-kontoen din. Behandlingsgrunnlaget er avtalen med deg (å levere spillets nettdeler) og vår berettigede interesse i å holde spillet rettferdig og trygt (moderering). Base og gjengdata beholdes til du sletter dem eller slutter å spille; inaktive gjengmedlemskap slutter å telle etter to uker. Dataene lagres hos Apple (iCloud), som kan behandle dem utenfor EØS med Apples garantier.</p>

    <h2>Game Center</h2>
    <p>Er du logget inn i Game Center, sender spillet trofeene dine til topplisten «Top kings» og bruker Game Center til å finne motstandere i live-dueller. Under en live-duell sendes trekkene til begge spillerne mellom de to telefonene via Game Center. Apples <a href="https://www.apple.com/no/legal/privacy/">personvernerklæring</a> gjelder. Du kan slå av Game Center under Innstillinger → Game Center.</p>

    <h2>Varsler</h2>
    <p>Gir du lov, lager spillet lokale varsler på telefonen når en bygning er ferdig. De lages på enheten; ingenting sendes til oss.</p>

    <h2>Kjøp</h2>
    <p>Junk Pass, Junk Pass+, Founder-pakken og troneskins kjøpes gjennom App Store. Vi ser aldri betalingsinformasjonen din. Spillet sjekker bare med App Store, på enheten din, hva du eier.</p>

    <h2>Barn</h2>
    <p>Junk Kings er ikke laget for små barn. Det finnes ingen fritekst, ingen reklame og ingen sporing, og foreldre kan begrense kjøp og Game Center med Skjermtid.</p>

    <h2>Dine rettigheter og sletting</h2>
    <p>Åpne profilen i spillet og trykk <b>«Delete my online data»</b>. Det sletter basen, gjengmedlemskapet og chatlinjene dine i gjengen fra den offentlige databasen. Angrepslogger på andres baser og rapporter du har sendt kan ikke slettes fra appen; <a href="{CONTACT['nb']}">kontakt oss</a>, så fjerner vi dem. Du kan også be om innsyn i eller retting av dataene dine. Sletter du appen, fjernes det som ligger på telefonen. Du kan klage til <a href="https://www.datatilsynet.no/">Datatilsynet</a>.</p>

    <h2>Endringer</h2>
    <p>Endrer vi erklæringen, oppdaterer vi denne siden og datoen over.</p>

    <h2>Kontakt</h2>
    <p><a href="{CONTACT['nb']}">Kontaktskjema på knudegaard.no</a></p>'''),
}

TERMS = {
'en': ('Terms of Use', 'Terms of use for Junk Kings, the Junk Pass and throne skins.', f'''    <h1>Terms of Use</h1>
    <p class="meta">Effective {UPDATED['en']}</p>
    <p class="summary">Junk Kings is licensed to you under Apple’s <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard Licensed Application End User License Agreement</a>. The points below add what is specific to Junk Kings.</p>

    <h2>Junk Pass</h2>
    <ul>
      <li>The Junk Pass is a non-renewing purchase that is valid for one season (six weeks). It does not renew automatically; you choose whether to buy it again next season.</li>
      <li>It opens the premium reward track for the season it was bought in. Sales close for the last week of each season.</li>
      <li>Junk Pass+ is the same kind of purchase. It also moves you 15 tiers ahead on the pass once, and gives that season’s Pass+ throne skin, which you keep. The Pass+ upgrade is for players who already bought the Junk Pass that season.</li>
      <li>Payment is charged to your Apple Account when you confirm the purchase. The price is shown in the App Store in your local currency before you buy.</li>
    </ul>

    <h2>Throne skins</h2>
    <p>Throne skins (such as Golden Throne, Royal Flush, Bouncy Throne, Fridge Fortress and Cart Chariot) are one-time purchases that change how your throne looks, to you and to players who raid you. They give no advantage in battle and can be restored on your devices with the same Apple Account.</p>

    <h2>Founder’s Pack</h2>
    <p>The Founder’s Pack is a one-time purchase sold for a limited time after launch. It gives the Founder’s Recliner throne and the Founder ring, which you keep, and the Junk Pass for the season it was bought in (the next season if bought during the last week).</p>

    <h2>Junk Bins</h2>
    <p>Junk Bins are earned by playing and have random contents. The exact odds are shown in the game before you open a bin. Bins can’t be bought with money.</p>

    <h2>Scrap, bolts and stickers</h2>
    <p>Scrap, bolts and stickers are earned in the game and can only be used in the game. They can’t be bought, sold or exchanged for money and have no value outside Junk Kings. Seasons reset bases, resources and card ranks as described in the game.</p>

    <h2>Fair play and community</h2>
    <p>Play fair. Don’t use tools, modified apps or clock tricks to cheat, and don’t harass other players. We may remove bases, gang memberships, chat lines or leaderboard entries, and moderators may ban accounts from gangs, when these rules are broken.</p>

    <h2>The app</h2>
    <p>We work hard to keep Junk Kings running well, but it is provided “as is”. Online features depend on iCloud and Game Center and may be unavailable at times. Features and balance may change over time. To the extent the law allows, we are not liable for indirect losses from using the app. Nothing in these terms limits your rights as a consumer under the law where you live.</p>

    <h2>Changes</h2>
    <p>If we change these terms, we’ll update this page and the date above.</p>

    <h2>Contact</h2>
    <p>Knudegaard Apps, Eineråsen 21D, 4790 Lillesand, Norway · <a href="{CONTACT['en']}">contact form</a></p>'''),
'nb': ('Vilkår', 'Vilkår for bruk av Junk Kings, Junk Pass og troneskins.', f'''    <h1>Vilkår for bruk</h1>
    <p class="meta">Gjelder fra {UPDATED['nb']}</p>
    <p class="summary">Junk Kings lisensieres til deg under Apples <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">standard lisensavtale for apper (EULA)</a>. Punktene under gjelder i tillegg for Junk Kings.</p>

    <h2>Junk Pass</h2>
    <ul>
      <li>Junk Pass er et kjøp som gjelder én sesong (seks uker) og ikke fornyes automatisk. Du velger selv om du vil kjøpe det igjen neste sesong.</li>
      <li>Det åpner premiesporet for sesongen det ble kjøpt i. Salget stenger den siste uka av hver sesong.</li>
      <li>Junk Pass+ er samme type kjøp. Det flytter deg i tillegg 15 trinn fram i passet én gang, og gir sesongens Pass+-troneskin, som du beholder. Pass+-oppgraderingen er for dem som allerede har kjøpt Junk Pass den sesongen.</li>
      <li>Beløpet trekkes fra Apple-kontoen din når du bekrefter kjøpet. Prisen vises i App Store i din valuta før du kjøper.</li>
    </ul>

    <h2>Troneskins</h2>
    <p>Troneskins (som Golden Throne, Royal Flush, Bouncy Throne, Fridge Fortress og Cart Chariot) er engangskjøp som endrer hvordan tronen ser ut, for deg og for spillere som angriper deg. De gir ingen fordel i kamp og kan gjenopprettes på enhetene dine med samme Apple-konto.</p>

    <h2>Founder-pakken</h2>
    <p>Founder-pakken er et engangskjøp som selges en begrenset tid etter lansering. Den gir tronen Founder’s Recliner og Founder-ringen, som du beholder, og Junk Pass for sesongen den ble kjøpt i (neste sesong hvis den kjøpes den siste uka).</p>

    <h2>Søppeldunker</h2>
    <p>Søppeldunker (Junk Bins) tjenes ved å spille og har tilfeldig innhold. De nøyaktige sjansene vises i spillet før du åpner en dunk. Dunker kan ikke kjøpes for penger.</p>

    <h2>Skrap, bolter og klistremerker</h2>
    <p>Skrap, bolter og klistremerker tjenes i spillet og kan bare brukes i spillet. De kan ikke kjøpes, selges eller veksles inn i penger og har ingen verdi utenfor Junk Kings. Sesongene nullstiller baser, ressurser og kortrang slik spillet beskriver.</p>

    <h2>Rettferdig spill</h2>
    <p>Spill rettferdig. Ikke bruk verktøy, endrede apper eller klokketriks for å jukse, og ikke plag andre spillere. Vi kan fjerne baser, gjengmedlemskap, chatlinjer eller plasseringer på topplisten, og moderatorer kan utestenge kontoer fra gjenger, når reglene brytes.</p>

    <h2>Appen</h2>
    <p>Vi jobber for at Junk Kings skal fungere godt, men appen leveres «som den er». Nettfunksjonene avhenger av iCloud og Game Center og kan være utilgjengelige av og til. Funksjoner og balanse kan endres over tid. Så langt loven tillater, er vi ikke ansvarlige for indirekte tap ved bruk av appen. Ingenting i disse vilkårene begrenser dine rettigheter som forbruker.</p>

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
