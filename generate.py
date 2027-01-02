import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KEY='a66e1077-ba51-46a3-9730-51c0641c0327'
T={
'nb':dict(file='index.html',p='',lang='nb',other='en/',otherlabel='English',title='Knudegaard Apps – apputvikling i Lillesand',
 desc='Knudegaard Apps utvikler apper for iPhone, iPad og Android. Gjennomtenkte apper uten reklame og uten unødvendig datainnsamling.',
 eyebrow='Applikasjonsutvikling fra Lillesand',
 h1a='Apper som gjør hverdagen', h1b='litt enklere.',
 lead='Vi lager apper for iPhone, iPad og Android. Rolige, gjennomtenkte og uten reklame, og de samler aldri inn mer data enn de trenger.',
 cta1='Se appene', cta2='Kontakt oss',
 v=[('noads','Ingen reklame','Appene våre tjener penger på at de er gode, ikke på oppmerksomheten din.'),('lock','Personvern først','Mest mulig skjer på telefonen din. Vi selger aldri data.'),('pin','Laget i Norge','Utviklet i Lillesand, for brukere over hele verden.')],
 apps='Våre apper', appslead='Små verktøy og spill, hver med én tydelig jobb.',
 sk='Skann dokumenter, få dem lest høyt og lytt mens du gjør noe annet.', lt='Rydd bildebiblioteket raskt: duplikater, skjermbilder og store videoer.', wa='Ordspill der du bygger en bro av ord tvers over brettet. På norsk og engelsk.',
 jk='Bygg en skraphaug av papp og teip, plyndre naboene og vinn kortdueller mot ekte spillere. Ingen reklame, ingen betal-for-å-vinne.',
 orb='Én fjernkontroll for alle TV-er: Samsung, LG, Google TV, Sony, Roku, Apple TV og flere. Uten abonnement og uten reklame.',
 su='Bygg en pizzakjede med Madre, en gretten surdeig på 120 år. Dyrk, bak og server, og slå tvillingen Padre i pizzakrigen. Ingen reklame.',
 bu='Rolig trening hjemme med Bumper, en pensjonert kollisjonsdukke. Korte tester, vann gjennom dagen og enkel mat, uten tall og press. Ingen reklame.',
 fv='Hele veien til førerkort for bil: teori, skilt, prøver og øvelseskjøring. Korte leksjoner, og alt kan leses høyt. Ingen reklame.',
 sw='Rolig blokkpuslespill med gelébrikker: legg, fjern rader og spinn brikkene. Eventyr gjennom mange verdener, dagens puslespill og søte skapninger. Ingen reklame.',
 oh='Du er fisken. Svøm opp fra korallrevet, unngå kroker og garn, og samle 24 fisker, de fleste med sin egen kraft.',
 live='I App Store', soon='Kommer snart', visit='Besøk nettsiden →',
 ios='iPhone og iPad', android='Android', st_live='I App Store', st_play='På Google Play', ttname='Rampenissen', st_test='I testing', st_later='Kommer senere',
 ios_sum='Skanlio, Lumtidy, Wordarc, Off the Hook, Doughnasty, Rampenissen, Bumper og Swirlets ligger i App Store. Junk Kings, Orbit og Fri vei kommer snart.', android_sum='Skanlio, Lumtidy, Wordarc, Off the Hook, Doughnasty, Rampenissen, Junk Kings, Swirlets og Fri vei ligger på Google Play. De andre appene er sendt til Google og kommer snart.',
 company='Om selskapet', colead='Knudegaard Apps er et norsk enkeltpersonforetak som utvikler og gir ut sine egne apper.', nav=('Apper','Om oss','Kontakt'), tagline='Små, gjennomtenkte apper uten reklame. Laget i Lillesand.', fapps='Apper', fco='Selskap', orgl='Org.nr.', sec_apps='Apper', sec_co='Selskapet',
 f=[('Foretak','Knudegaard Apps'),('Bransje','Applikasjonsutvikling'),('Adresse','Eineråsen 21D, 4790 Lillesand, Norge'),('Org.nr.','938 917 523'),('Etablert','2026'),('Plattformer','iPhone, iPad og Android')],
 h='Kontakt oss', clead='Spørsmål om en app, samarbeid eller noe annet? Skriv til oss, så svarer vi så fort vi kan.',
 name='Navn', email='E-post', topic='Hva gjelder det?', general='Generell henvendelse', topicother='Noe annet', msg='Melding', send='Send melding', sending='Sender …',
 ok='Takk! Meldingen er sendt, og vi svarer så fort vi kan.', err='Noe gikk galt. Prøv igjen litt senere.',
 subject='Ny melding fra knudegaard.no', tt='Julekalenderspill: nissen Tufs lister seg rundt om natten og gjør rampestreker. 24 netter, ingen reklame.', getapp='App Store', getlabel='Last ned {} i App Store', getplay='Last ned {} på Google Play', url='/', locale='nb_NO', og='og.png', privtitle='Personvern – Knudegaard Apps', privdesc='Slik håndterer Knudegaard Apps personopplysninger på knudegaard.no.', privurl='/personvern.html', themel='Bytt mellom lyst og mørkt utseende', privacy='Personvern', privpath='personvern.html'),
'en':dict(file='en/index.html',p='../',lang='en',other='../',otherlabel='Norsk',title='Knudegaard Apps – app development in Lillesand, Norway',
 desc='Knudegaard Apps builds apps for iPhone, iPad and Android. Thoughtful apps with no ads and no unnecessary data collection.',
 eyebrow='Application development from Lillesand, Norway',
 h1a='Apps that make everyday life', h1b='a little easier.',
 lead='We build apps for iPhone, iPad and Android. Calm, thoughtful and ad-free, and they never collect more data than they need.',
 cta1='See the apps', cta2='Contact us',
 v=[('noads','No ads','Our apps earn money by being good, not by selling your attention.'),('lock','Privacy first','As much as possible happens on your phone. We never sell data.'),('pin','Made in Norway','Built in Lillesand, for people all over the world.')],
 apps='Our apps', appslead='Small tools and games, each with one clear job.',
 sk='Scan documents, have them read aloud and listen while you do something else.', lt='Tidy your photo library fast: duplicates, screenshots and large videos.', wa='A word game where you build a bridge of words across the board. In English and Norwegian.',
 jk='Build a junkyard out of cardboard and duct tape, raid the neighbours and win card duels against real players. No ads, no pay-to-win.',
 orb='One remote for every TV: Samsung, LG, Google TV, Sony, Roku, Apple TV and more. No subscription and no ads.',
 su='Build a pizzeria chain with Madre, a grumpy 120-year-old sourdough starter. Grow, bake and serve, and beat her twin Padre in the pizza feud. No ads.',
 bu='Calm workouts at home with Bumper, a retired crash test dummy. Short tests, water through the day and simple food, with no numbers and no pressure. No ads.',
 fv='Theory, signs, tests and driving practice for a Norwegian car licence. Short lessons, and everything can be read aloud. No ads.',
 sw='A calm block puzzle with jelly pieces: place, clear lines and spin the blocks. Adventures across many worlds, a daily puzzle and cute critters. No ads.',
 oh='You’re the fish. Swim up from the reef, dodge hooks and nets, and collect 24 fish, most with a power of their own.',
 live='On the App Store', soon='Coming soon', visit='Visit the website →',
 ios='iPhone and iPad', android='Android', st_live='On the App Store', st_play='On Google Play', ttname='Tiptoe Tufs', st_test='In testing', st_later='Coming later',
 ios_sum='Skanlio, Lumtidy, Wordarc, Off the Hook, Doughnasty, Tiptoe Tufs, Bumper and Swirlets are on the App Store. Junk Kings, Orbit and Fri vei are coming soon.', android_sum='Skanlio, Lumtidy, Wordarc, Off the Hook, Doughnasty, Tiptoe Tufs, Junk Kings, Swirlets and Fri vei are on Google Play. The other apps have been submitted to Google and are coming soon.',
 company='Company details', colead='Knudegaard Apps is a Norwegian sole proprietorship that builds and publishes its own apps.', nav=('Apps','About','Contact'), tagline='Small, thoughtful apps with no ads. Made in Lillesand, Norway.', fapps='Apps', fco='Company', orgl='Org. no.', sec_apps='Apps', sec_co='Company',
 f=[('Company','Knudegaard Apps'),('Industry','Application development'),('Address','Eineråsen 21D, 4790 Lillesand, Norway'),('Org. no.','938 917 523'),('Founded','2026'),('Platforms','iPhone, iPad and Android')],
 h='Contact us', clead='Questions about an app, a partnership or anything else? Write to us and we’ll get back to you as soon as we can.',
 name='Name', email='Email', topic='What is it about?', general='General enquiry', topicother='Something else', msg='Message', send='Send message', sending='Sending …',
 ok='Thank you! Your message has been sent, and we’ll reply as soon as we can.', err='Something went wrong. Please try again later.',
 subject='New message from knudegaard.no', tt='An advent calendar game: Tufs the elf sneaks around at night playing pranks. 24 nights, no ads.', getapp='App Store', getlabel='Download {} on the App Store', getplay='Get {} on Google Play', url='/en/', locale='en_US', og='og-en.png', privtitle='Privacy – Knudegaard Apps', privdesc='How Knudegaard Apps handles personal data on knudegaard.no.', privurl='/en/privacy.html', themel='Switch between light and dark appearance', privacy='Privacy', privpath='privacy.html'),
}
ICON={
 'noads':'<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
 'lock':'<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
 'pin':'<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>'}
def svg(k): return f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'
SITE='https://knudegaard.no'
CSSV='16'
# Valgene i kontaktskjemaet: ?app=<nøkkel> i lenken forhåndsvelger appen
APPS=[('skanlio','Skanlio'),('lumtidy','Lumtidy'),('wordarc','Wordarc'),('offthehook','Off the Hook'),('tiptoetufs','Tiptoe Tufs'),('junkkings','Junk Kings'),('orbit','Orbit'),('starterup','Doughnasty'),('swirlets','Swirlets'),('bumper','Bumper'),('frivei','Fri vei')]
THEME_INIT="<script>try{var m=localStorage.getItem('theme');if(m)document.documentElement.dataset.theme=m}catch(e){}</script>"
MOON='<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
SUN='<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>'
COMMON_JS="""document.querySelector('.theme').addEventListener('click', () => {
  const r = document.documentElement, dark = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  r.dataset.theme = dark ? 'light' : 'dark';
  try { localStorage.setItem('theme', r.dataset.theme); } catch (e) {}
});
const tb = document.querySelector('.topbar'), onS = () => tb.classList.toggle('scrolled', scrollY > 12); addEventListener('scroll', onS, { passive: true }); onS();"""

def head(t, p, title, desc, path, alts=None, og=True):
    alt=''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{u}">' for l,u in (alts or []))
    ogt=''
    if og:
        ogt=f'''<meta property="og:type" content="website"><meta property="og:site_name" content="Knudegaard Apps"><meta property="og:locale" content="{t['locale']}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/{t['og']}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Knudegaard Apps">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}{path}">{alt}
'''
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#071c31">
{ogt}{THEME_INIT}
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css?v={CSSV}">'''

def topbar(t, p, home, other, solid=False):
    a = home or ''
    h = home or './'
    return f'''<header class="topbar{' solid' if solid else ''}"><div class="wrap bar">
  <a class="brand" href="{h}"><img class="mark" src="{p}assets/logo.svg" alt="" width="40" height="40">Knudegaard Apps</a>
  <nav><a class="hide-sm" href="{a}#apper">{t['nav'][0]}</a><a class="hide-sm" href="{a}#selskap">{t['nav'][1]}</a><a class="hide-sm" href="{a}#kontakt">{t['nav'][2]}</a><button class="theme" type="button" aria-label="{t['themel']}" title="{t['themel']}">{MOON}{SUN}</button><a class="lang" href="{other}">{t['otherlabel']}</a></nav>
</div></header>'''

def footer(t, p, home, other, priv):
    a = home or ''
    h = home or './'
    return f'''<footer class="site"><div class="wrap">
  <div class="fgrid">
    <div class="fbrand"><a class="brand" href="{h}"><img class="mark" src="{p}assets/logo.svg" alt="" width="36" height="36">Knudegaard Apps</a><p>{t['tagline']}</p></div>
    <div><h4>{t['fapps']}</h4><a href="https://skanlio.app/">Skanlio</a><a href="https://lumtidy.app/">Lumtidy</a><a href="https://wordarc.app/">Wordarc</a><a href="{p}offthehook/">Off the Hook</a><a href="{p}tiptoetufs/">{t['ttname']}</a><a href="{p}junkkings/">Junk Kings</a><a href="{p}orbit/{'nb/' if t['lang']=='nb' else ''}">Orbit</a><a href="{p}starterup/{'nb/' if t['lang']=='nb' else ''}">Doughnasty</a><a href="{p}swirlets/{'nb/' if t['lang']=='nb' else ''}">Swirlets</a><a href="{p}bumper/{'nb/' if t['lang']=='nb' else ''}">Bumper</a><a href="{p}frivei/{"en/" if t["lang"]=="en" else ""}">Fri vei</a></div>
    <div><h4>{t['fco']}</h4><a href="{a}#kontakt">{t['nav'][2]}</a><a href="{priv}">{t['privacy']}</a><a href="{other}">{t['otherlabel']}</a></div>
  </div>
  <div class="fbottom"><span>© 2026 Knudegaard Apps</span><span>{t['orgl']} 938 917 523 · Eineråsen 21D, 4790 Lillesand</span></div>
</div></footer>'''

ALTS=[('nb','/'),('en','/en/'),('x-default','/')]
for k,t in T.items():
    p=t['p']
    vals=''.join(f'<div class="value reveal"><span class="vicon" aria-hidden="true">{svg(e)}</span><h3>{a}</h3><p>{b}</p></div>' for e,a,b in t['v'])
    facts=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in t['f'])
    ST={'live':('live',t['st_live']),'play':('live',t['st_play']),'test':('test',t['st_test']),'soon':('soon',t['soon']),'later':('',t['st_later'])}
    def chip(label,status):
        c,s=ST[status]
        return f'<li class="plat {c}"><span>{label}</span><b>{s}</b></li>'
    def card(cls,img,name,text,url,ios,android,appid=None,playid=None):
        dl='<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg>'
        links=[]
        if appid: links.append(f'<a class="store" href="https://apps.apple.com/app/id{appid}" aria-label="{t["getlabel"].format(name)}">{dl}{t["getapp"]}</a>')
        if playid: links.append(f'<a class="store" href="https://play.google.com/store/apps/details?id={playid}" aria-label="{t["getplay"].format(name)}">{dl}Google Play</a>')
        store=f'<span class="stores">{"".join(links)}</span>' if links else '<span class="arrow" aria-hidden="true">→</span>'
        return f'''<div class="app {cls} reveal">
  <div class="apphead"><img src="{p}assets/{img}.png" alt="" width="56" height="56"><a class="cardlink" href="{url}"><strong>{name}</strong></a>{store}</div>
  <p>{text}</p>
  <ul class="plats">{chip(t['ios'],ios)}{chip(t['android'],'play' if android=='live' else android) if android else ''}</ul>
</div>'''
    html=head(t,p,t['title'],t['desc'],t['url'],ALTS)+f'''
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"Knudegaard Apps","url":"{SITE}/","logo":"{SITE}/brand/symbol-512.png","address":{{"@type":"PostalAddress","streetAddress":"Eineråsen 21D","postalCode":"4790","addressLocality":"Lillesand","addressCountry":"NO"}},"identifier":"938917523"}}</script>
</head>
<body>
{topbar(t,p,None,t['other'])}
<section class="hero">
  <div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div>
  <div class="wrap">
    <div class="herogrid">
      <div>
        <p class="eyebrow">{t['eyebrow']}</p>
        <h1>{t['h1a']} <span class="grad">{t['h1b']}</span></h1>
        <p class="lead">{t['lead']}</p>
        <div class="ctas"><a class="btn primary" href="#apper">{t['cta1']}</a><a class="btn ghost" href="#kontakt">{t['cta2']}</a></div>
      </div>
      <div class="stack" aria-hidden="true">
        <img class="i1" src="{p}assets/skanlio.png" alt="">
        <img class="i2" src="{p}assets/lumtidy.png" alt="">
        <img class="i3" src="{p}assets/wordarc.png" alt="">
        <img class="i4" src="{p}assets/offthehook.png" alt="">
        <img class="i5" src="{p}assets/tiptoetufs.png" alt="">
      </div>
    </div>
  </div>
</section>
<main class="wrap">
  <section class="values">{vals}</section>

  <div class="sechead reveal" id="apper"><h2>{t['apps']}</h2><p class="sublead">{t['appslead']}</p></div>
  <div class="apps">
    {card('skanlio','skanlio','Skanlio',t['sk'],'https://skanlio.app/','live','live','6831059399','app.skanlio')}
    {card('lumtidy','lumtidy','Lumtidy',t['lt'],'https://lumtidy.app/','live','live','6837622107','com.lumtidy.app')}
    {card('wordarc','wordarc','Wordarc',t['wa'],'https://wordarc.app/','live','live','6838085353','com.wordarc.app')}
    {card('offthehook','offthehook','Off the Hook',t['oh'],p+'offthehook/','live','live','6839263580','com.offthehook.game')}
    {card('tiptoetufs','tiptoetufs',t['ttname'],t['tt'],p+'tiptoetufs/','live','live','6840378287','no.knudegaard.rampenissen')}
    {card('junkkings','junkkings','Junk Kings',t['jk'],p+'junkkings/','soon','live',None,'no.knudegaard.junkkings')}
    {card('orbit','orbit','Orbit',t['orb'],p+'orbit/'+('nb/' if t['lang']=='nb' else ''),'soon',None)}
    {card('starterup','starterup','Doughnasty',t['su'],p+'starterup/'+('nb/' if t['lang']=='nb' else ''),'live','live','6842380526','no.knudegaard.doughempire')}
    {card('swirlets','swirlets','Swirlets',t['sw'],p+'swirlets/'+('nb/' if t['lang']=='nb' else ''),'live','live','6843801541','no.knudegaard.swirlets')}
    {card('bumper','bumper','Bumper',t['bu'],p+'bumper/'+('nb/' if t['lang']=='nb' else ''),'live','test','6845032893')}
    {card('frivei','frivei','Fri vei',t['fv'],p+'frivei/'+('en/' if t['lang']=='en' else ''),'soon','live',None,'no.knudegaard.frivei')}
  </div>

  <div class="twocol">
    <section class="reveal" id="selskap">
      <h2>{t['company']}</h2>
      <p class="sublead">{t['colead']}</p>
      <dl class="facts">{facts}</dl>
    </section>
    <section class="reveal">
      <h2 id="kontakt">{t['h']}</h2>
      <p class="sublead">{t['clead']}</p>
      <form class="contact" action="https://api.web3forms.com/submit" method="POST">
        <input type="hidden" name="access_key" value="{KEY}">
        <input type="hidden" name="subject" value="{t['subject']}">
        <input type="hidden" name="from_name" value="knudegaard.no">
        <input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="row2"><label>{t['name']}<input name="name" autocomplete="name" required maxlength="100"></label>
        <label>{t['email']}<input type="email" name="email" autocomplete="email" required maxlength="200"></label></div>
        <label>{t['topic']}<select name="topic"><option value="{t['general']}">{t['general']}</option>{''.join(f'<option value="{n}" data-app="{k}">{t["ttname"] if k=="tiptoetufs" else n}</option>' for k,n in APPS)}<option value="{t['topicother']}">{t['topicother']}</option></select></label>
        <label>{t['msg']}<textarea name="message" rows="5" required maxlength="5000"></textarea></label>
        <button type="submit">{t['send']}</button>
        <p class="status" role="status" aria-live="polite"></p>
      </form>
    </section>
  </div>
</main>
{footer(t,p,None,t['other'],t['privpath'])}
<script>
{COMMON_JS}
const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}), {{ threshold: 0.12 }}) : null;
document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));
const topic = document.querySelector('form.contact select');
const wanted = new URLSearchParams(location.search).get('app');
const pick = [...topic.options].find(o => o.dataset.app && o.dataset.app === wanted);
if (pick) pick.defaultSelected = true;
document.querySelector('form.contact').addEventListener('submit', async (e) => {{
  e.preventDefault();
  const f = e.target, b = f.querySelector('button'), s = f.querySelector('.status');
  f.elements.subject.value = '{t['subject']}: ' + topic.value;
  b.disabled = true; b.textContent = '{t['sending']}'; s.textContent = ''; s.className = 'status';
  try {{
    const r = await fetch(f.action, {{ method: 'POST', headers: {{ 'Accept': 'application/json' }}, body: new FormData(f) }});
    const j = await r.json();
    if (!r.ok || !j.success) throw new Error();
    f.reset(); s.textContent = '{t['ok']}'; s.classList.add('ok');
  }} catch {{
    s.textContent = '{t['err']}'; s.classList.add('err');
  }} finally {{
    b.disabled = false; b.textContent = '{t['send']}';
  }}
}});
</script></body>
</html>
'''
    open(t['file'],'w').write(html)

# Personvernsidene: samme topp og bunn som forsiden, teksten i <main> beholdes
import re
PRIV_ALTS=[('nb','/personvern.html'),('en','/en/privacy.html'),('x-default','/personvern.html')]
for k,f,other in [('nb','personvern.html','en/privacy.html'),('en','en/privacy.html','../personvern.html')]:
    t=T[k]; p=t['p']
    body=re.search(r'<main class="[^"]*prose[^"]*">(.*?)</main>', open(f).read(), re.S).group(1)
    home='./'   # personvernsiden ligger i samme mappe som sin egen forside
    html=head(t,p,t['privtitle'],t['privdesc'],t['privurl'],PRIV_ALTS)+f'''
</head>
<body class="plain">
{topbar(t,p,home,other,solid=True)}
<main class="wrap prose">{body}</main>
{footer(t,p,home,other,t['privpath'])}
<script>
{COMMON_JS}
</script></body>
</html>
'''
    open(f,'w').write(html)

# 404-side (GitHub Pages viser /404.html for alle ukjente adresser), absolutte stier
t=T['nb']
html=head(t,'/','Fant ikke siden – Knudegaard Apps','Siden du lette etter finnes ikke.','/404.html',og=False)+f'''
<meta name="robots" content="noindex">
</head>
<body class="plain">
{topbar(t,'/','/','/en/',solid=True)}
<main class="wrap prose notfound">
  <p class="code">404</p>
  <h1>Fant ikke siden</h1>
  <p class="sublead">Siden du lette etter finnes ikke, eller den er flyttet.<br><span lang="en">This page doesn’t exist or has moved.</span></p>
  <div class="ctas"><a class="btn primary" href="/">Til forsiden</a><a class="btn ghost" href="/#apper">Se appene</a></div>
</main>
{footer(t,'/','/','/en/','/personvern.html')}
<script>
{COMMON_JS}
</script></body>
</html>
'''
open('404.html','w').write(html)

# Sitemap og robots
import datetime
today=datetime.date.today().isoformat()
urls=['/','/en/','/apps/','/offthehook/','/offthehook/nb/','/tiptoetufs/','/tiptoetufs/privacy.html','/tiptoetufs/nb/','/tiptoetufs/nb/personvern.html','/junkkings/','/junkkings/privacy.html','/junkkings/support.html','/junkkings/nb/','/junkkings/nb/personvern.html','/orbit/','/orbit/privacy.html','/orbit/support.html','/orbit/terms.html','/orbit/nb/','/orbit/nb/personvern.html','/orbit/nb/hjelp.html','/orbit/nb/vilkar.html','/starterup/','/starterup/privacy.html','/starterup/nb/','/starterup/nb/personvern.html','/swirlets/','/swirlets/privacy.html','/swirlets/nb/','/swirlets/nb/personvern.html','/bumper/','/bumper/nb/','/bumper/privacy.html','/bumper/nb/personvern.html','/frivei/','/frivei/en/','/frivei/personvern.html','/frivei/en/privacy.html','/frivei/vilkar.html','/frivei/en/terms.html','/personvern.html','/en/privacy.html']
def alt(u):
    m={'/':ALTS,'/en/':ALTS,'/personvern.html':PRIV_ALTS,'/en/privacy.html':PRIV_ALTS}.get(u)
    return ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{x}"/>' for l,x in m) if m else ''
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
sm+=''.join(f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{today}</lastmod>{alt(u)}\n  </url>\n' for u in urls)+'</urlset>\n'
open('sitemap.xml','w').write(sm)
open('robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')

import shutil; shutil.copy('assets/logo.svg','assets/favicon.svg')
