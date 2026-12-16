import json, os, re, sys, html, datetime
sys.path.insert(0, os.path.dirname(__file__))
from content import *

SITE = "https://digiwork.online/"
OUT = sys.argv[1]
PREVIEW = len(sys.argv) > 2 and sys.argv[2] == "preview"
TODAY = datetime.date.today().isoformat()
import hashlib
VER = {n: hashlib.md5(open(f"/home/claude/digiwork-site/assets/{n}","rb").read()).hexdigest()[:8] for n in ("site.css","site.js")}
E = html.escape
SV = {s["slug"]: s for s in SERVICES}
IN = {i["slug"]: i for i in INDUSTRIES}
PAGES = []  # (path, priority)
IICON = {"dentists":"tooth","clinics":"heart","gyms-and-coaches":"dumbbell","salons-and-spas":"scissors","restaurants":"cup","hotels":"bed","automotive":"car","travel-agencies":"plane","retail":"bag","real-estate":"home","law-firms":"scale","marketing-agencies":"mega","education":"cap","finance-and-accounting":"calc","recruitment":"brief","ecommerce":"cart","tech-and-saas":"code","manufacturing":"factory","logistics":"truck","construction":"hammer"}
def icard(i, more="See the plan →"): return f'<a href="@/industries/{i["slug"]}/">{g(IICON.get(i["slug"],"bolt"))}<b>{i["name"]}</b><span>{E(i["tag"])}</span><i>{more}</i></a>'


LOGO = '<svg width="36" height="36" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#0B1020"/><path d="M22 16v32h10a16 16 0 0 0 0-32z" fill="none" stroke="#fff" stroke-width="5"/><circle cx="22" cy="16" r="5" fill="#C6F432"/><circle cx="22" cy="48" r="5" fill="#C6F432"/><circle cx="48" cy="32" r="4.5" fill="#0B1020" stroke="#C6F432" stroke-width="2.5"/></svg>'
ORG = {"@type": "ProfessionalService", "@id": SITE + "#org", "name": "Digiwork", "alternateName": "Digiwork agency", "url": SITE,
       "logo": SITE + "assets/icon-512.png", "image": SITE + "assets/og.png", "email": "query@digiwork.online",
       "description": "Global AI agency that builds content, websites, AI assistants, n8n AI agents, CRMs and automations for businesses.",
       "areaServed": "Worldwide", "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"}, "founder": {"@type": "Person", "name": "Umer Raaj"},
       "sameAs": ["https://instagram.com/digiwork.ai"],
       "knowsAbout": ["AI automation", "n8n", "AI agents", "AI chatbots", "CRM", "Website design", "Social media content"]}

def g(k, cls="ic"):
    if k.startswith("app:"):
        return f'<span class="ic app"><img src="@/assets/icons/{k[4:]}.svg" alt="" width="22" height="22"></span>'
    return f'<span class="{cls}" data-g="{k}"></span>'

TOOLNAMES = {"n8n":"n8n","openai":"OpenAI","claude":"Claude","whatsapp":"WhatsApp","gmail":"Gmail","gsheets":"Google Sheets","hubspot":"HubSpot","shopify":"Shopify","slack":"Slack","stripe":"Stripe","instagram":"Instagram","gcal":"Google Calendar","notion":"Notion","airtable":"Airtable","calendly":"Calendly","meta":"Meta","tiktok":"TikTok","youtube":"YouTube","facebook":"Facebook","elevenlabs":"ElevenLabs","webflow":"Webflow","wordpress":"WordPress","woocommerce":"WooCommerce","ga":"Google Analytics","twilio":"Twilio","pipedrive":"Pipedrive","salesforce":"Salesforce","quickbooks":"QuickBooks","xero":"Xero","zapier":"Zapier","make":"Make","gdrive":"Google Drive","linkedin":"LinkedIn","zendesk":"Zendesk","gmaps":"Google Maps","mailchimp":"Mailchimp","telegram":"Telegram"}
def chip(k): return f'<span class="chip"><img src="@/assets/icons/{k}.svg" alt="" width="20" height="20">{TOOLNAMES[k]}</span>'
def tool(k, hidden=False): return f'<span class="tool"{" aria-hidden=\"true\"" if hidden else ""}><img src="@/assets/icons/{k}.svg" alt="" width="28" height="28">{TOOLNAMES[k]}</span>'

def book(label="Book a free 15-min call", cls="btn lime", where="page"):
    return f'<a class="{cls}" href="@/contact/#book" data-book="{where}">{label} <span class="ar">→</span></a>'

def header():
    mega = "".join(f'<a href="@/services/{s["slug"]}/">{g(s["icon"])}<span><b>{s["name"]}</b><small>{E(s["short"])}</small></span></a>' for s in SERVICES)
    mob = "".join(f'<a class="sub" href="@/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div id="prog"></div><div class="cur" id="cur"></div><div class="cur-ring" id="ring"></div>
<header class="top"><div class="wrap">
 <a class="logo" href="@/" aria-label="Digiwork agency home">{LOGO}digiwork <span>agency</span></a>
 <nav class="main" aria-label="Main">
  <div class="dd"><button type="button" aria-expanded="false" aria-controls="mega">Services <i></i></button>
   <div class="mega" id="mega">{mega}<a class="all" href="@/services/"><b>See all services</b><span>→</span></a></div></div>
  <a href="@/services/n8n-ai-agents/">AI agents</a>
  <a href="@/industries/">Industries</a>
  <a href="@/pricing/">Pricing</a>
  <a href="@/about/">About</a>
  {book("Book a 15-min call","btn","header").replace(' <span class="ar">→</span>','')}
  <button id="menuBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><i></i></button>
 </nav></div>
 <div id="mnav"><a href="@/services/">Services</a>{mob}<a href="@/industries/">Industries</a><a href="@/pricing/">Pricing</a><a href="@/free-ai-audit/">Free AI audit</a><a href="@/about/">About</a><a href="@/contact/">Contact</a>{book("Book a 15-min call","btn lime","menu")}</div>
</header>'''

def footer():
    sv = "".join(f'<a href="@/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)
    ind = "".join(f'<a href="@/industries/{i["slug"]}/">{i["name"]}</a>' for i in INDUSTRIES[:6])
    return f'''<footer class="foot"><div class="wrap">
 <div class="big rv">digiwork <span>agency</span></div>
 <div class="fcols">
  <div><a class="logo" href="@/">{LOGO}digiwork <span>agency</span></a><p style="margin-top:14px">AI digital workers for your business. A global, fully remote AI agency.</p>
   <p style="margin-top:14px"><a href="mailto:query@digiwork.online">query@digiwork.online</a><a href="https://instagram.com/digiwork.ai" target="_blank" rel="noopener">Instagram @digiwork.ai</a><a href="#" data-wa hidden>WhatsApp</a></p></div>
  <div><b>Services</b>{sv}<a href="@/services/">All services</a></div>
  <div><b>Industries</b>{ind}<a href="@/industries/">All industries</a></div>
  <div><b>Company</b><a href="@/about/">About</a><a href="@/pricing/">Pricing</a><a href="@/free-ai-audit/">Free AI audit</a><a href="@/resources/automation-checklist/">Automation checklist</a><a href="@/contact/">Contact</a></div>
  <div><b>Address</b><p>Dubai<br>United Arab Emirates</p><p style="margin-top:10px">Working with clients worldwide, fully remote.</p></div>
 </div>
 <div class="frow"><span>© <span data-year>{TODAY[:4]}</span> Digiwork · <a href="@/privacy/">Privacy</a> · <a href="@/terms/">Terms</a></span><span>Product names and logos are trademarks of their owners.</span></div>
</div></footer>
<a class="wa" id="wa" href="#" aria-label="Chat with Digiwork on WhatsApp" target="_blank" rel="noopener"><img src="@/assets/icons/whatsapp-white.svg" alt="" width="30" height="30"></a>'''

def faq_block(items, title="Questions, answered", cls=""):
    d = "".join(f'<details{"" if i else " open"}><summary>{E(q)}</summary><p>{E(a)}</p></details>' for i, (q, a) in enumerate(items))
    return f'<section class="faq {cls}" id="faq"><div class="wrap"><h2 class="rv">{title}</h2><div class="rv">{d}</div></div></section>'

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(trail)]}

def crumbs(trail):
    out = []
    for i, (n, p) in enumerate(trail):
        out.append(f'<span aria-current="page">{E(n)}</span>' if i == len(trail) - 1 else f'<a href="@/{p}">{E(n)}</a><span aria-hidden="true">/</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(out) + '</nav>'

NEEDS = [s["name"] for s in SERVICES] + ["Brand design", "Not sure yet"]
def contact_form(kind="contact", title_btn="Send my message"):
    opts = "".join(f"<option>{E(n)}</option>" for n in NEEDS)
    return f'''<form class="f" data-form="{kind}" action="https://api.web3forms.com/submit" method="POST" novalidate>
 <input type="hidden" name="access_key" value="f41b9970-cf64-4e04-beb6-42fc974b6282"><input type="hidden" name="redirect" value="https://digiwork.online/resources/automation-checklist/?sent=1">
 <input type="hidden" name="_next" value="https://digiwork.online/resources/automation-checklist/?sent=1">
 <input type="hidden" name="_subject" value="New {kind} enquiry from digiwork.online"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
 <label class="hp" aria-hidden="true">Leave empty<input name="_honey" tabindex="-1" autocomplete="off"></label>
 <div class="row2"><label>Your name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div>
 <label>Business and country<input name="business" required placeholder="e.g. Dental clinic, Dubai"></label>
 <label>What do you need?<select name="need">{opts}</select></label>
 <label>Which task takes most of your time? (optional)<textarea name="message"></textarea></label>
 <button class="btn" type="submit">{title_btn} <span class="ar">→</span></button>
 <p class="fmsg" role="status">We reply by email, usually within one working day.</p>
</form>'''

def cta_form(h="Tell us what to automate first", p="Share your business and the task that takes most of your time. We'll reply with a time for a free 15-minute call and a first idea of what we'd build."):
    return f'''<section class="cta" id="book"><div class="wrap split2 top">
 <div class="rv"><h2>{h}</h2><p style="font-size:19px;margin-top:20px;max-width:40ch">{p}</p>
  <div class="alt"><span>Email: <a href="mailto:query@digiwork.online">query@digiwork.online</a></span><span>Instagram: <a href="https://instagram.com/digiwork.ai" target="_blank" rel="noopener">@digiwork.ai</a></span><a href="#" data-wa hidden>Message us on WhatsApp</a></div></div>
 <div class="rv" style="--d:.1s">{contact_form()}</div></div></section>'''

def cta_band(h="Ready to hand your simple work to AI?", p="Book a free 15-minute call, or get a free AI audit of your business first."):
    return f'''<section class="cta"><div class="wrap band rv"><div><h2>{h}</h2><p style="font-size:18px;margin-top:14px;max-width:46ch">{p}</p></div>
 <div class="ctas">{book(where="band")}<a class="btn ghost" href="@/free-ai-audit/">Get a free AI audit</a></div></div></section>'''

def agents_section(only=None, title="AI agents that run whole workflows, start to finish", sub="Pick an agent to watch its n8n flow run, from trigger to finished action.", link=True):
    o = f' data-only="{",".join(map(str, only))}"' if only else ""
    more = '<p style="margin-top:28px"><a class="btn ghost" href="@/services/n8n-ai-agents/">See all 10 agent types <span class="ar">→</span></a></p>' if link else ""
    return f'''<section class="dark" id="agents"><div class="wrap">
 <div class="sec-head rv"><div><p class="chips" style="margin-bottom:18px">{chip("n8n")}</p><h2>{title}</h2></div><p>{sub}</p></div>
 <div class="picker rv" id="picker" role="group" aria-label="Choose an agent type"{o}></div>
 <div class="canvas rv"><div class="bar"><b id="aName"></b><span class="run"><i></i><span id="aRun" aria-live="off">Running</span></span></div>
  <div class="flow" id="flow"></div><div class="about-agent"><p id="aDesc"></p><div class="chips" id="aApps" aria-label="Apps this agent connects to"></div></div></div>{more}
</div></section>'''

def tools_strip():
    a = ["n8n","openai","claude","whatsapp","gmail","gsheets","hubspot","shopify","slack","stripe","instagram","gcal"]
    b = ["notion","airtable","calendly","meta","tiktok","youtube","elevenlabs","webflow","wordpress","salesforce","twilio","ga"]
    row = lambda l: "".join(tool(k) for k in l) + "".join(tool(k, True) for k in l)
    return f'<section class="tools" aria-label="Tools we work with"><p>We build on the tools you already use</p><div class="marq"><div class="tr">{row(a)}</div></div><div class="marq rev"><div class="tr">{row(b)}</div></div></section>'

def visual(kind, s=None):
    if kind == "phone":
        return '''<div class="phone" aria-hidden="true"><div class="bar"><span id="pLabel">01 · Idea</span><span>Reel 07</span></div><div class="pg"><b id="pProg"></b></div><div class="hd">This month's reels</div><div class="cd" id="pRows"></div><div class="cap"><mark id="pCap">In the edit</mark></div></div>'''
    if kind in ("site", "chat"):
        lines = s if isinstance(s, list) else [["q","Are you open on Saturday?"],["a","Yes, 10am to 4pm. Want me to book you in?"],["q","Yes please, 11am"],["a","Booked ✓ See you Saturday at 11."]]
        return f'''<div><div class="site" aria-hidden="true"><div class="tb"><i></i><i></i><i></i><span>yourbusiness.com</span></div><div class="bd"><div class="hb"></div><div class="blk" style="width:70%"></div><div class="blk" style="width:50%"></div><div class="blk" style="width:62%"></div>
 <div class="chat" data-chat='{E(json.dumps(lines, ensure_ascii=False))}'></div></div></div><p class="sample" style="color:var(--slate)">Example conversation.</p></div>'''
    if kind == "pipe":
        return '''<div><div class="panel" aria-hidden="true"><div class="top"><span>Your pipeline</span><span class="live">Syncing</span></div><div class="pipe" id="pipe">
 <div class="col"><b>New <span>3</span></b><div class="lead"><b>Hina S.</b><small>Teeth whitening</small><span class="tag">New</span></div><div class="lead"><b>Bilal A.</b><small>Website + chat</small><span class="tag">New</span></div></div>
 <div class="col"><b>Qualified <span>2</span></b><div class="lead"><b>Fatima Z.</b><small>Monthly reels</small><span class="tag">Hot</span></div></div>
 <div class="col"><b>Booked <span>2</span></b><div class="lead"><b>Daniel P.</b><small>15-min call, Tue</small><span class="tag">Call</span></div></div></div></div><p class="sample" style="color:var(--slate)">Example data.</p></div>'''
    if kind == "feed":
        return '''<div class="panel fade-in" style="--d:.3s" aria-label="Example feed of tasks handled by Digiwork AI workers"><div class="top"><span>Your digital workers</span><span class="live">Working now</span></div><ul class="feed" id="feed"></ul>
 <div class="foot"><span><strong id="fCount">0</strong>tasks done today</span><span style="text-align:right"><strong>0</strong>manual follow-ups</span></div><p class="sample">Example feed, for illustration.</p></div>'''
    return ""

def page(path, title, desc, body, lds=(), prio="0.7", noindex=False, data=""):
    url = SITE + path
    ld = json.dumps({"@context": "https://schema.org", "@graph": [ORG] + list(lds)}, ensure_ascii=False) if lds or path == "" else json.dumps({"@context":"https://schema.org","@graph":[ORG]})
    doc = f'''<!DOCTYPE html>
<html lang="en" data-type="service">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="page-type" content="service"><meta name="site-kind" content="other">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="Digiwork"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{SITE}assets/og.png">
<meta name="theme-color" content="#0B1020">
<link rel="icon" href="@/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="@/assets/apple-touch-icon.png">
<link rel="preload" href="@/assets/fonts/space-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="@/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="@/assets/site.css?v={VER['site.css']}">
<script type="application/ld+json">{ld}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-5XXWYBC40Q"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-5XXWYBC40Q');</script>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
{header()}
<main id="main">
{body}
</main>
{footer()}
{'<script>window.DW_INDEX=1</script>' if PREVIEW else ''}{data}
<script src="@/assets/site.js?v={VER['site.js']}"></script>
</body>
</html>'''
    depth = path.count("/")
    pre = "../" * depth
    def fix(m):
        attr, p = m.group(1), m.group(2)
        frag = ""
        if "#" in p: p, frag = p.split("#", 1); frag = "#" + frag
        target = pre + p
        if PREVIEW and (p == "" or p.endswith("/")): target += "index.html"
        if target == "": target = "./"
        return f'{attr}="{target}{frag}"'
    doc = re.sub(r'(href|src)="@/([^"]*)"', fix, doc)
    fp = os.path.join(OUT, path, "index.html") if not path.endswith(".html") else os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(doc)
    if not noindex: PAGES.append((path, prio))

# ---------------- HOME ----------------
svc_cards = "".join(f'''<a class="card{" hot" if i==0 else ""}" href="@/services/{s["slug"]}/">{g(s["icon"])}<h3>{s["name"]}</h3><p>{E(s["short"])}</p>
 <span class="apps">{"".join(f'<img src="@/assets/icons/{t}.svg" alt="" width="26" height="26">' for t in s["tools"][:4])}</span><span class="more">Learn more <span class="ar">→</span></span></a>''' for i, s in enumerate(SERVICES))
svc_cards += '<a class="card" href="@/free-ai-audit/"><span class="ic light" data-g="search"></span><h3>Not sure where to start?</h3><p>Get a free AI audit. We list the three tasks in your business worth automating first.</p><span class="more">Get my free audit <span class="ar">→</span></span></a>'
ind_pills = lambda l: "".join(f'<a class="pill" href="@/industries/{i["slug"]}/">{i["name"]}</a>' for i in l) + "".join(f'<a class="pill" href="@/industries/{i["slug"]}/" tabindex="-1" aria-hidden="true">{i["name"]}</a>' for i in l)
home = f'''
<section class="hero dots"><div class="wrap">
 <div><h1 class="split">Hand your simple work <em>to AI.</em></h1>
  <p class="lede fade-in" style="--d:.5s">Digiwork is a global AI agency. We build the content, websites, AI assistants and fully automated n8n agents that run the repetitive parts of your business, so your team can focus on the work only people can do.</p>
  <div class="ctas fade-in" style="--d:.65s">{book(where="hero")}<a class="btn ghost" href="#agents">See AI agents at work</a></div>
  <p class="note fade-in" style="--d:.8s">Fully remote. Businesses of every size, in any country.</p></div>
 {visual("feed")}
</div></section>
{tools_strip()}
<section id="services"><div class="wrap">
 <div class="sec-head rv"><h2>What we build for you</h2><p>Start with one system or combine several. Each one is built around your business, your tools and your brand.</p></div>
 <div class="grid">{svc_cards}</div>
 <p style="margin-top:28px"><a class="tlink" href="@/services/">See all 17 services →</a></p>
</div></section>
{agents_section()}
<section class="white" id="how"><div class="wrap">
 <div class="sec-head rv"><h2>How we work</h2><p>We start with the task that wastes the most of your time, automate it, then move to the next one.</p></div>
 <ol class="steps"><li class="rv"><h3>15-minute call</h3><p>You tell us how your business runs and which tasks eat your time.</p></li><li class="rv" style="--d:.08s"><h3>Plan</h3><p>We pick what to automate first and send you a clear plan and a fixed price.</p></li><li class="rv" style="--d:.16s"><h3>Build</h3><p>We build it, test it with real cases and connect it to your tools.</p></li><li class="rv" style="--d:.24s"><h3>Launch and improve</h3><p>We train your team, watch every run and keep improving it.</p></li></ol>
 <div class="rules three"><div><b>You own it</b><p>Everything runs on your accounts, or we host it for you.</p></div><div><b>A person where it matters</b><p>Sensitive steps wait for your approval before anything goes out.</p></div><div><b>Plain language</b><p>No jargon. Every system comes with a short walkthrough for your team.</p></div></div>
</div></section>
<section id="who"><div class="wrap"><div class="sec-head rv"><h2>Made for every kind of business</h2><p>If your team repeats the same task every day, we can probably automate it. Pick your industry to see what we'd build.</p></div></div>
 <div class="marq"><div class="tr">{ind_pills(INDUSTRIES[::2])}</div></div><div class="marq rev"><div class="tr">{ind_pills(INDUSTRIES[1::2])}</div></div>
 <div class="wrap"><div class="rules three"><div class="rv"><b>Answer every lead</b><p>Messages, calls and form fills get a reply in seconds, at any hour.</p></div><div class="rv" style="--d:.08s"><b>Stay visible</b><p>Content goes out on schedule without you filming and editing every day.</p></div><div class="rv" style="--d:.16s"><b>Know your numbers</b><p>Leads, sales and follow-ups live in one place instead of chats and notebooks.</p></div></div></div>
</section>
<section class="dark"><div class="wrap split2">
 <div class="rv"><h2>Not sure what to automate first?</h2><p class="lede" style="margin:20px 0 28px">Tick the tasks your team still does by hand in our free checklist, or tell us about your business and get a free AI audit: the three tasks worth automating first, and how.</p>
  <div class="ctas"><a class="btn lime" href="@/free-ai-audit/">Get a free AI audit <span class="ar">→</span></a><a class="btn ghost" href="@/resources/automation-checklist/">Open the checklist</a></div></div>
 <ul class="feed rv" style="min-height:0" aria-label="What the audit covers">
  <li>{g("search")}<span><b>Where your hours go</b><small>The repetitive tasks in your day</small></span><span class="done">1</span></li>
  <li>{g("ai")}<span><b>What AI can take over</b><small>The three best tasks to start with</small></span><span class="done">2</span></li>
  <li>{g("flow")}<span><b>How we'd build it</b><small>The tools and the steps</small></span><span class="done">3</span></li></ul>
</div></section>
{faq_block(HOME_FAQ)}
{cta_form()}
'''
page("", "Digiwork: AI agency for content, websites, AI agents and automation",
     "Digiwork is a global AI agency. We build reels, websites, AI chat and voice assistants, n8n AI agents and custom CRMs that run the repetitive work in your business. Book a free 15-minute call.",
     home, [{"@type": "WebSite", "@id": SITE + "#web", "url": SITE, "name": "Digiwork", "publisher": {"@id": SITE + "#org"}}, faq_ld(HOME_FAQ)], "1.0")

# ---------------- SERVICES HUB ----------------
hub = f'''<section class="phero solo dots"><div class="wrap"><div>{crumbs([("Home",""),("Services","services/")])}
 <h1 class="split">Everything we build, <em>in one place</em></h1><p class="lede fade-in">Seventeen services in five groups. Pick one to start, or combine them into one connected system.</p>
 <div class="ctas fade-in" style="--d:.5s">{book(where="hub")}<a class="btn ghost" href="@/free-ai-audit/">Get a free AI audit</a></div></div></div></section>
<section class="white" style="padding-top:64px"><div class="wrap"><div class="tabs" id="tabs" role="group" aria-label="Filter services by category"></div><div class="grid" id="grid"></div></div></section>
{cta_band()}'''
page("services/", "AI automation, content and website services | Digiwork", "All Digiwork services: content creation, websites, AI chat and voice assistants, n8n AI agents, custom CRMs, lead generation, booking and reporting automation.",
     hub, [crumbs_ld([("Home",""),("Services","services/")])], "0.9", data=f"<script>window.DW_SERVICES={json.dumps(HUB)}</script>")

# ---------------- SERVICE PAGES ----------------
for s in SERVICES:
    trail = [("Home",""),("Services","services/"),(s["name"],f'services/{s["slug"]}/')]
    pains = "".join(f'<li><span><b>{E(a)}</b><span>{E(b)}</span></span></li>' for a, b in s["pains"])
    deliver = "".join(f'<div class="card rv" style="--d:{i*.05:.2f}s"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(s["deliver"]))
    steps = "".join(f'<li class="rv" style="--d:{i*.08:.2f}s"><h3>{E(a)}</h3><p>{E(b)}</p></li>' for i, (a, b) in enumerate(s["steps"]))
    inds = [i for i in INDUSTRIES if any(b[2] == s["slug"] for b in i["builds"])]
    indl = "".join(icard(i) for i in inds[:8])
    vis = "" if s["visual"] == "flow" else visual(s["visual"])
    solo = " solo" if s["visual"] == "flow" else ""
    others = "".join(f'<a class="card" href="@/services/{o["slug"]}/">{g(o["icon"])}<h3>{o["name"]}</h3><p>{E(o["short"])}</p><span class="more">Learn more <span class="ar">→</span></span></a>' for o in SERVICES if o["slug"] != s["slug"])
    body = f'''<section class="phero dots{solo}"><div class="wrap"><div>{crumbs(trail)}
 <h1 class="split">{E(s["h1"])}</h1><p class="lede fade-in">{E(s["lede"])}</p>
 <div class="ctas fade-in" style="--d:.5s">{book(where=s["slug"])}<a class="btn ghost" href="#what">See what's included</a></div>
 <div class="chips fade-in" style="--d:.7s;margin-top:26px">{"".join(chip(t) for t in s["tools"][:6])}</div></div>
 {f'<div class="fade-in" style="--d:.3s">{vis}</div>' if vis else ""}</div></section>
{agents_section(link=False, title="Pick an agent and watch it work", sub="Ten agent types we build most. Each one runs on n8n and connects to the apps you already use.") if s["visual"]=="flow" else ""}
<section class="white"><div class="wrap split2 top"><div class="rv"><h2>Sound familiar?</h2><p class="lede" style="margin-top:18px">The problems we hear on almost every first call.</p></div><ul class="xlist rv">{pains}</ul></div></section>
<section id="what"><div class="wrap"><div class="sec-head rv"><h2>What you get</h2><p>Every part is built for your business and handed over with a plain-language walkthrough.</p></div><div class="grid">{deliver}</div></div></section>
<section class="dark"><div class="wrap"><div class="sec-head rv"><h2>How it works</h2><p>From the first call to a system that runs on its own.</p></div><ol class="steps">{steps}</ol></div></section>
<section class="white"><div class="wrap"><div class="sec-head rv"><h2>Built on tools you trust</h2><p>We connect to the apps your business already runs on, and recommend the right ones where you have none.</p></div><div class="chips rv">{"".join(chip(t) for t in s["tools"])}</div></div></section>
{f'<section><div class="wrap"><div class="sec-head rv"><h2>Popular with</h2><p>See exactly what we build for your industry.</p></div><div class="ind rv">{indl}</div></div></section>' if indl else ""}
{faq_block(s["faq"])}
<section class="white"><div class="wrap"><div class="sec-head rv"><h2>Combine it with</h2><p>Every service works on its own and connects to the others.</p></div><div class="grid four">{others}</div></div></section>
{cta_form(h={"content-creation":"Let's plan your content","websites":"Let's plan your new website","ai-assistants":"Let's build your AI assistant","n8n-ai-agents":"Let's build your first AI agent","crm-and-automation":"Let's organise your leads"}[s["slug"]], p="Tell us about your business and what you need. We'll reply with a time for a free 15-minute call and a first idea of what we'd build.")}'''
    page(f'services/{s["slug"]}/', s["title"], s["desc"], body,
         [crumbs_ld(trail), {"@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"], "provider": {"@id": SITE + "#org"}, "areaServed": "Worldwide", "url": SITE + f'services/{s["slug"]}/'}, faq_ld(s["faq"])], "0.9")

# ---------------- INDUSTRIES ----------------
cards = "".join(f'<h2 class="grp rv">{E(gn)}</h2><div class="ind rv">' + "".join(icard(i) for i in INDUSTRIES if i.get("grp")==gi) + '</div>' for gi, gn in enumerate(GROUPS))
ib = f'''<section class="phero solo dots"><div class="wrap"><div>{crumbs([("Home",""),("Industries","industries/")])}
 <h1 class="split">AI automation for <em>your industry</em></h1><p class="lede fade-in">From local clinics to tech companies and manufacturers, every business repeats different tasks. Pick yours to see the problems we solve, the systems we build and an AI agent running a real flow.</p></div></div></section>
<section class="white" style="padding-top:64px"><div class="wrap">{cards}
 <p style="margin-top:28px" class="muted">Don't see yours? We work with any business that repeats the same tasks every day. <a class="tlink" href="@/contact/">Tell us about yours →</a></p></div></section>
<section class="dark"><div class="wrap split2"><div class="rv"><h2>Bigger teams, bigger systems</h2><p class="lede" style="margin-top:18px">For tech companies, manufacturers, logistics firms and multi-branch businesses, we build automation that fits how larger teams work.</p><div class="ctas" style="margin-top:28px">{book(where="enterprise")}</div></div>
 <ul class="feed rv" style="min-height:0"><li>{g("cloud")}<span><b>Self-hosted n8n</b><small>Runs in your own cloud, so data stays with you</small></span><span class="done">✓</span></li><li>{g("lock")}<span><b>Access you control</b><small>Agents only see the systems you connect</small></span><span class="done">✓</span></li><li>{g("hand")}<span><b>Approval steps</b><small>A person signs off on sensitive actions</small></span><span class="done">✓</span></li><li>{g("chart")}<span><b>Run logs and monitoring</b><small>Every run recorded and watched</small></span><span class="done">✓</span></li></ul></div></section>
{cta_band()}'''
page("industries/", "AI automation by industry | Digiwork", "AI assistants, n8n agents, websites and content for 20 industries, from clinics, salons and restaurants to tech companies, manufacturers, logistics firms and agencies.", ib, [crumbs_ld([("Home",""),("Industries","industries/")])], "0.8")

for i in INDUSTRIES:
    trail = [("Home",""),("Industries","industries/"),(i["name"],f'industries/{i["slug"]}/')]
    pains = "".join(f'<li><span><b>{E(a)}</b><span>{E(b)}</span></span></li>' for a, b in i["pains"])
    builds = "".join(f'<a class="card{" hot" if k==0 else ""}" href="@/services/{sl}/">{g(SV[sl]["icon"])}<h3>{E(a)}</h3><p>{E(b)}</p><span class="more">{SV[sl]["name"]} <span class="ar">→</span></span></a>' for k, (a, b, sl) in enumerate(i["builds"]))
    title = f'{i["h1"]} | Digiwork'
    desc = i["lede"]
    body = f'''<section class="phero dots"><div class="wrap"><div>{crumbs(trail)}
 <h1 class="split">{E(i["h1"])}</h1><p class="lede fade-in">{E(i["lede"])}</p>
 <div class="ctas fade-in" style="--d:.5s">{book(where=i["slug"])}<a class="btn ghost" href="#agents">Watch an agent work</a></div></div>
 <div class="fade-in" style="--d:.3s">{visual("chat", i["chat"])}</div></div></section>
<section class="white"><div class="wrap split2 top"><div class="rv"><h2>What slows {i.get("low",i["name"].lower())} down</h2><p class="lede" style="margin-top:18px">The same problems come up on almost every call with {i.get("low",i["name"].lower())}.</p></div><ul class="xlist rv">{pains}</ul></div></section>
<section><div class="wrap"><div class="sec-head rv"><h2>What we build for {i.get("low",i["name"].lower())}</h2><p>Start with the one that saves the most time, then connect the rest.</p></div><div class="grid two">{builds}</div></div></section>
{agents_section(only=i["agents"], title=f"Agents that fit {i.get('low',i['name'].lower())}", sub="Three n8n agents we'd start with. Pick one to watch its flow run.")}
{faq_block(i["faq"])}
{cta_band(h="Let's automate your " + {"dentists":"clinic","clinics":"clinic","real-estate":"agency","restaurants":"restaurant","gyms-and-coaches":"gym","salons-and-spas":"salon","law-firms":"firm","ecommerce":"store","tech-and-saas":"company","marketing-agencies":"agency","manufacturing":"operations","logistics":"operations","construction":"projects","hotels":"guest experience","education":"admissions","finance-and-accounting":"firm","automotive":"dealership","travel-agencies":"agency","recruitment":"hiring","retail":"shop"}.get(i["slug"],"business"), p="Book a free 15-minute call, or get a free AI audit first.")}'''
    page(f'industries/{i["slug"]}/', title, desc, body, [crumbs_ld(trail), faq_ld(i["faq"])], "0.8")

# ---------------- PRICING ----------------
tr = [("Home",""),("Pricing","pricing/")]
pricing = f'''<section class="phero solo dots"><div class="wrap"><div>{crumbs(tr)}
 <h1 class="split">Simple ways to work with us</h1><p class="lede fade-in">Pick a one-time build, a connected system, or a monthly partner. Every project gets a fixed price after a free 15-minute call, so you know the full cost before we start.</p></div></div></section>
<section style="padding-top:24px"><div class="wrap"><div class="plans">
 <div class="plan rv"><h3>Single build</h3><p class="for">One system that fixes one problem.</p><div class="price">Fixed quote after a 15-min call</div>
  <ul class="ticks"><li>A website, AI assistant, CRM or one n8n agent</li><li>Connected to your existing tools</li><li>Plain-language walkthrough for your team</li><li>Support after launch</li></ul>{book("Book a call","btn ghost","plan-single")}</div>
 <div class="plan hot rv" style="--d:.08s"><h3>Business system</h3><p class="for">Several systems that work together.</p><div class="price">Fixed quote after a 15-min call</div>
  <ul class="ticks"><li>Website, AI assistant and CRM, connected</li><li>n8n agents for leads, booking and follow-ups</li><li>Reports on one dashboard</li><li>Team training and support after launch</li></ul>{book("Book a call","btn lime","plan-system")}</div>
 <div class="plan rv" style="--d:.16s"><h3>Monthly partner</h3><p class="for">Ongoing content and automation.</p><div class="price">Monthly plan, quoted after a call</div>
  <ul class="ticks"><li>Reels and posts made every month</li><li>Monitoring and fixes for every workflow</li><li>A new automation or improvement each month</li><li>Monthly report and review call</li></ul>{book("Book a call","btn ghost","plan-monthly")}</div>
</div></div></section>
<section class="white"><div class="wrap split2 top"><div class="rv"><h2>What sets the price</h2><p class="lede" style="margin-top:18px">We price by what we build, not by the hour.</p></div>
 <ul class="ticks rv" style="margin:0"><li>How many apps and channels we connect</li><li>How many pages, agents or workflows you need</li><li>Languages the assistant should reply in</li><li>How much content you want each month</li><li>Whether we host and monitor it, or you do</li></ul></div></section>
{faq_block(PRICING_FAQ)}
{cta_band(h="Get your fixed price", p="Book a free 15-minute call and we'll send a plan with a fixed price.")}'''
page("pricing/", "Pricing and plans | Digiwork", "Work with Digiwork as a single build, a connected business system or a monthly partner. Every project gets a fixed price after a free 15-minute call.", pricing, [crumbs_ld(tr), faq_ld(PRICING_FAQ)], "0.8")

# ---------------- ABOUT ----------------
tr = [("Home",""),("About","about/")]
about = f'''<section class="phero solo dots"><div class="wrap"><div>{crumbs(tr)}
 <h1 class="split">We build <em>digital workers</em> for businesses</h1><p class="lede fade-in">Digiwork is a global AI agency based in Dubai and founded by Umer Raaj. We take the repetitive work off business owners' plates with content, websites, AI assistants, n8n agents and CRMs that run on their own.</p></div></div></section>
<section class="white"><div class="wrap"><div class="sec-head rv"><h2>How we work</h2><p>Five rules behind every system we build.</p></div>
 <div class="rules" style="margin-top:0"><div class="rv"><b>Start with the biggest time-waster</b><p>We fix the task that costs you the most hours first, then move on.</p></div><div class="rv" style="--d:.06s"><b>You own everything</b><p>Your accounts, your data, your files. Nothing is locked to us.</p></div><div class="rv" style="--d:.12s"><b>A person where it matters</b><p>Agents ask for approval before anything sensitive goes out.</p></div><div class="rv" style="--d:.18s"><b>Plain language</b><p>No jargon in calls, plans or handovers.</p></div></div>
 <div class="rules three" style="margin-top:16px"><div class="rv"><b>We watch what we build</b><p>Every workflow is monitored, and we fix what breaks.</p></div><div class="rv"><b>Fixed prices</b><p>You know the full cost before we start.</p></div><div class="rv"><b>Anywhere</b><p>We work remotely with businesses in any country and time zone.</p></div></div></div></section>
{tools_strip()}
<section><div class="wrap split2"><div class="rv"><h2>Where we are</h2><p class="lede" style="margin-top:18px">Digiwork is based in Dubai and works fully remotely with businesses in any country and time zone.</p></div>
 <div class="ind rv" style="grid-template-columns:1fr"><a href="@/contact/"><b>Dubai, United Arab Emirates</b><span>query@digiwork.online · Calls on video, in your time zone</span><i>Contact us →</i></a></div></div></section>
{cta_band(h="Let's talk about your business")}'''
page("about/", "About Digiwork | Global AI agency", "Digiwork is a global AI agency based in Dubai and founded by Umer Raaj. We build content, websites, AI assistants, n8n agents and CRMs that take repetitive work off your plate.", about, [crumbs_ld(tr)], "0.6")

# ---------------- CONTACT ----------------
tr = [("Home",""),("Contact","contact/")]
contact = f'''<section class="phero dots" id="book"><div class="wrap" style="align-items:start"><div>{crumbs(tr)}
 <h1 class="split">Book a free <em>15-minute call</em></h1><p class="lede fade-in">Tell us about your business and the task that takes most of your time. We'll reply with a time for a call and a first idea of what we'd build.</p>
 <ul class="ticks fade-in" style="--d:.5s"><li>No cost and no commitment</li><li>A clear plan and a fixed price after the call</li><li>Calls on video, at a time that suits your time zone</li></ul>
 <div class="facts fade-in" style="--d:.6s"><span>Dubai, United Arab Emirates</span><span><a href="mailto:query@digiwork.online">query@digiwork.online</a></span><span><a href="https://instagram.com/digiwork.ai" target="_blank" rel="noopener">Instagram @digiwork.ai</a></span><span data-wa-wrap hidden><a href="#" data-wa>WhatsApp</a></span></div></div>
 <div class="fade-in" style="--d:.3s">{contact_form()}</div></div></section>
<section class="white"><div class="wrap"><div class="sec-head rv"><h2>What happens next</h2><p>Three steps from your message to a working system.</p></div>
 <ol class="steps"><li class="rv"><h3>We reply</h3><p>By email with a few times for the call.</p></li><li class="rv" style="--d:.08s"><h3>15-minute call</h3><p>We learn how your business runs and where time is lost.</p></li><li class="rv" style="--d:.16s"><h3>Your plan</h3><p>What we'd build first, how, and a fixed price.</p></li><li class="rv" style="--d:.24s"><h3>We build</h3><p>Only once you've said yes.</p></li></ol></div></section>'''
page("contact/", "Contact Digiwork | Book a free 15-minute call", "Book a free 15-minute call with Digiwork. Tell us about your business and we'll reply with a first idea of what we'd automate and a fixed price.", contact, [crumbs_ld(tr)], "0.8")

# ---------------- FREE AI AUDIT ----------------
tr = [("Home",""),("Free AI audit","free-ai-audit/")]
audit = f'''<section class="phero dots"><div class="wrap" style="align-items:start"><div>{crumbs(tr)}
 <h1 class="split">Get a free <em>AI audit</em> of your business</h1><p class="lede fade-in">Tell us how your business runs. We'll send you a short written plan: the three tasks worth automating first, the tools we'd use, and how long each would take to build.</p>
 <ul class="ticks fade-in" style="--d:.5s"><li>Free, with no call needed</li><li>Written for your business, not a template</li><li>Sent by email, usually within two working days</li></ul>
 <p class="fade-in muted" style="--d:.6s;margin-top:22px">Want a head start? <a class="tlink" href="@/resources/automation-checklist/">Tick your tasks in the checklist</a> and they'll be added here.</p></div>
 <div class="fade-in" style="--d:.3s"><form class="f" data-form="audit" action="https://api.web3forms.com/submit" method="POST" novalidate>
 <input type="hidden" name="access_key" value="f41b9970-cf64-4e04-beb6-42fc974b6282"><input type="hidden" name="redirect" value="https://digiwork.online/resources/automation-checklist/?sent=1">
  <input type="hidden" name="_next" value="https://digiwork.online/resources/automation-checklist/?sent=1">
  <input type="hidden" name="_subject" value="Free AI audit request from digiwork.online"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
  <label class="hp" aria-hidden="true">Leave empty<input name="_honey" tabindex="-1" autocomplete="off"></label>
  <div class="row2"><label>Your name<input name="name" required autocomplete="name"></label><label>Email<input name="email" type="email" required autocomplete="email"></label></div>
  <div class="row2"><label>Business and country<input name="business" required placeholder="e.g. Salon, Dubai"></label><label>Team size<select name="team"><option>Just me</option><option>2 to 5</option><option>6 to 20</option><option>21 to 50</option><option>More than 50</option></select></label></div>
  <label>Website or Instagram (optional)<input name="website" placeholder="e.g. instagram.com/yourbusiness"></label>
  <label>Which tasks does your team repeat every day?<textarea name="tasks" id="auditTasks" required placeholder="e.g. answering price questions on WhatsApp, booking appointments, sending reminders"></textarea></label>
  <button class="btn lime" type="submit">Send me my free audit <span class="ar">→</span></button><p class="fmsg" role="status">We only use your details to send your audit.</p></form></div></div></section>
<section class="white"><div class="wrap"><div class="sec-head rv"><h2>What's in your audit</h2><p>One page, in plain language, that you can act on with or without us.</p></div>
 <div class="grid"><div class="card rv">{g("search")}<h3>Where your hours go</h3><p>The repetitive tasks in your business, and roughly how often they happen.</p></div><div class="card rv" style="--d:.06s">{g("ai")}<h3>The three to start with</h3><p>The tasks AI can take over most safely and with the biggest effect.</p></div><div class="card rv" style="--d:.12s">{g("flow")}<h3>How we'd build them</h3><p>The tools, the steps and how long each would take.</p></div></div></div></section>'''
page("free-ai-audit/", "Free AI audit for your business | Digiwork", "Get a free AI audit: a short written plan with the three tasks in your business worth automating first, the tools to use and how long each takes to build.", audit, [crumbs_ld(tr)], "0.8")

# ---------------- CHECKLIST ----------------
tr = [("Home",""),("Automation checklist","resources/automation-checklist/")]
groups = "".join(f'<fieldset class="rv"><legend>{E(t)}</legend>' + "".join(f'<label><input type="checkbox" value="{E(a)}"><span>{E(a)}{f"<small>{E(b)}</small>" if b else ""}</span></label>' for a, b in items) + '</fieldset>' for t, items in CHECKLIST)
n = sum(len(x[1]) for x in CHECKLIST)
check = f'''<section class="phero solo dots"><div class="wrap"><div>{crumbs(tr)}
 <h1 class="split">{n} business tasks you can <em>automate with AI</em></h1><p class="fmsg ok" id="sentNote" hidden style="margin:0 0 22px;max-width:640px;font-size:16px">✓ Thanks, your message reached us at query@digiwork.online. We'll reply by email, usually within one working day. Want to talk sooner? <a data-book="after-send" href="@/contact/#book" style="font-weight:700">Pick a time for your 15-min call →</a></p>
 <p class="lede fade-in">Tick every task your team still does by hand. Your score shows how much work an AI system could take over, and you can send the list for a free audit.</p></div></div></section>
<section style="padding-top:24px"><div class="wrap split2 top cl">
 <div class="check" id="checklist">{groups}</div>
 <aside class="score" aria-live="polite"><span>Tasks you could automate</span><strong><span id="sNum">0</span><small style="font-size:22px;color:var(--mist)"> / {n}</small></strong><div class="barx"><b id="sBar"></b></div><p id="sMsg" style="color:var(--mist)"></p>
  <a class="btn lime" href="@/free-ai-audit/">Get a free audit for these <span class="ar">→</span></a><button class="btn ghost" type="button" id="sReset">Clear my ticks</button></aside>
</div></section>
{cta_band()}'''
page("resources/automation-checklist/", f"{n} business tasks you can automate with AI (checklist) | Digiwork", f"A free checklist of {n} everyday business tasks AI can take over, from replying to leads and booking appointments to invoices and weekly reports.", check,
     [crumbs_ld(tr), {"@type": "HowTo", "name": "Find the business tasks you can automate with AI", "step": [{"@type": "HowToStep", "name": t, "text": "; ".join(a for a, b in items)} for t, items in CHECKLIST]}], "0.7")

# ---------------- LEGAL ----------------
def prose(path, h, title, desc, secs):
    tr = [("Home",""),(h, path)]
    b = "".join(f'<h2>{E(t)}</h2>' + "".join(f"<p>{E(p)}</p>" for p in ps) for t, ps in secs)
    page(path, title, desc, f'<section class="phero solo"><div class="wrap"><div>{crumbs(tr)}<h1>{h}</h1><p class="muted" style="margin-top:16px">Last updated {TODAY}</p></div></div></section><section style="padding-top:0"><div class="wrap"><div class="prose">{b}</div></div></section>', [crumbs_ld(tr)], "0.3")

prose("privacy/", "Privacy policy", "Privacy policy | Digiwork", "How Digiwork collects, uses and protects the information you send through digiwork.online.", [
 ("Who we are", ["Digiwork is an AI agency. You can reach us at query@digiwork.online. This policy explains what happens to the information you share on digiwork.online."]),
 ("What we collect", ["When you fill in a form we receive what you type: usually your name, email, business, and the details of your request.", "If analytics is switched on, we receive anonymous information about how the site is used, such as pages visited and the device type."]),
 ("How we use it", ["We use your details only to reply to you, prepare your audit or plan, and deliver the work you ask for. We don't sell your information or share it with anyone for their own marketing."]),
 ("Services that help us", ["Forms are delivered to our inbox by FormSubmit. Our email runs on Google Workspace. The site is hosted on GitHub Pages. If analytics is switched on, it uses Google Analytics. Each of these services processes data under its own privacy terms."]),
 ("How long we keep it", ["We keep enquiries for as long as we need them to work with you, and delete them when you ask us to."]),
 ("Your choices", ["You can ask us what we hold about you, ask us to correct it, or ask us to delete it, by emailing query@digiwork.online."]),
 ("Changes", ["If we change this policy, we update the date at the top of this page."]),
])
prose("terms/", "Terms of use", "Terms of use | Digiwork", "The terms for using digiwork.online.", [
 ("Using this site", ["digiwork.online describes the services of Digiwork. You may browse it, share its pages and use the free checklist for your own business."]),
 ("Our services", ["Every project is agreed in writing before work starts, with its scope, price and timeline. Those project terms apply to the work, not this page."]),
 ("Examples on the site", ["Conversations, feeds, pipelines and numbers shown on this site are examples to explain how our systems work. They are not real customer data."]),
 ("Third-party names", ["Product names and logos belong to their owners. We show them to name tools we work with, not to suggest endorsement."]),
 ("Contact", ["Questions about these terms: query@digiwork.online."]),
])

# ---------------- THANK YOU + 404 ----------------
page("404.html", "Page not found | Digiwork", "This page doesn't exist.", f'''<section class="phero solo dots" style="padding:96px 0 120px"><div class="wrap"><div>
 <h1>This page doesn't exist.</h1><p class="lede" style="margin:20px 0 30px">The link may be old or mistyped. Try one of these instead.</p>
 <div class="ctas"><a class="btn lime" href="@/">Go to the home page</a><a class="btn ghost" href="@/services/">See our services</a></div></div></div></section>''', noindex=True)

# 404 must use absolute paths because GitHub serves it at any URL
if not PREVIEW:
    p = os.path.join(OUT, "404.html"); t = open(p).read()
    t = re.sub(r'(href|src)="(?!https?:|#|mailto:)([^"]*)"', lambda m: f'{m.group(1)}="/{m.group(2).lstrip("./")}"', t)
    open(p, "w").write(t)

# ---------------- SEO FILES ----------------
sm = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
llms = f"""# Digiwork

> Digiwork is a global, fully remote AI agency founded by Umer Raaj. It builds content, websites, AI chat and voice assistants, n8n AI agent workflows, custom CRMs and automations for businesses of every size. Contact: query@digiwork.online.

Digiwork is based in Dubai, United Arab Emirates, and works remotely with businesses in any country. Assistants reply in English, Arabic, Urdu and Hindi. Every project gets a fixed price after a free 15-minute call. Clients own their accounts, data and workflows.

## Services
""" + "\n".join(f"- [{s['name']}]({SITE}services/{s['slug']}/): {s['short']}" for s in SERVICES) + """

## Industries
""" + "\n".join(f"- [{i['name']}]({SITE}industries/{i['slug']}/): {i['lede']}" for i in INDUSTRIES) + f"""

## Get started
- [Book a free 15-minute call]({SITE}contact/)
- [Free AI audit]({SITE}free-ai-audit/)
- [Automation checklist]({SITE}resources/automation-checklist/)
- [Pricing and plans]({SITE}pricing/)
"""
open(os.path.join(OUT, "llms.txt"), "w").write(llms)
open(os.path.join(OUT, "CNAME"), "w").write("digiwork.online")
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print(len(PAGES), "indexed pages")
