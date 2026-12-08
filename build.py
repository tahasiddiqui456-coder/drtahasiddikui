import json, os, shutil, html
from urllib.parse import quote
from content import *
import extra, art; extra.apply(POSTS)
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = ROOT + "/site"; PRE = ROOT + "/preview"
e = html.escape
PREVIEW = False
PREVIEW_NOTE = {L: f'<p class="sent" role="status" hidden>{x}</p>' for L, x in t("Preview only: nothing was sent. On the live site this goes to your enquiries.", "Yalnızca önizleme: hiçbir şey gönderilmedi.").items()}

PATHS = {
 "home": t("/", "/tr/"), "dentistry": t("/general-dentistry/", "/tr/genel-dis-hekimligi/"),
 "about": t("/about/", "/tr/hakkimda/"), "languages": t("/hindi-urdu-speaking-dentist-istanbul/", "/tr/hintce-urduca-konusan-dis-hekimi-istanbul/"),
 "blog": t("/blog/", "/tr/blog/"), "contact": t("/appointment/", "/tr/randevu/"),
 "privacy": t("/privacy/", "/tr/gizlilik/"), "thanks": t("/thank-you/", "/tr/tesekkurler/")}
for p in POSTS: PATHS["post-" + p["id"]] = t(f"/blog/{p['slug']['en']}/", f"/tr/blog/{p['slug']['tr']}/")

def u(key, L, anchor=""):
    if PREVIEW: return f"#{L}-{anchor or key}"
    return PATHS[key][L] + (f"#{anchor}" if anchor else "")
def aid(a, L): return f"{L}-{a}" if PREVIEW else a
def wa(msg): return f"https://wa.me/{PHONE}?text={quote(msg)}"
def wal(L): return wa(GREET[0][5] if L == "en" else GREET[3][5])

def md(src):
    out, ul = [], False
    for line in src.strip().split("\n"):
        if not line.startswith("- ") and ul: out.append("</ul>"); ul = False
        if line.startswith("## "): out.append(f"<h2>{e(line[3:])}</h2>")
        elif line.startswith("> "): out.append(f'<p class="short">{e(line[2:])}</p>')
        elif line.startswith("- "):
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{e(line[2:])}</li>")
        else: out.append(f"<p>{e(line)}</p>")
    if ul: out.append("</ul>")
    return "\n".join(out)

def boxes(L, full):
    grp = f"{L}-{'t' if full else 'h'}"
    r = ""
    for i, n, o, d, w in SERVICES:
        more = f'<p class="when"><b>{t("Come in when","Şu durumda gelin:")[L]}</b> {e(w[L])}</p>' if full else ""
        ident = f' id="{aid(i,L)}"' if full else ""
        r += f'<details class="box" name="{grp}"{ident}><summary>{art.icon(i)}<h3>{e(n[L])}</h3></summary><div><p>{e(d[L])}</p>{more}</div></details>'
    return f'<div class="boxes">{r}</div>'

def cta(L):
    return f'''<section class="band cta"><div class="in"><h2>{t("Tell us what's bothering you.","Sizi neyin rahatsız ettiğini bize anlatın.")[L]}</h2>
<p class="acts"><a class="btn" href="{u("contact",L)}">{t("Ask for an appointment","Randevu isteyin")[L]}</a> <a class="btn line" href="{wal(L)}" target="_blank" rel="noopener">WhatsApp</a></p></div></section>'''

def home(L):
    bl = "".join(f'<li><a href="{u("post-"+p["id"],L)}">{e(p["q"][L])}</a></li>' for p in POSTS[:4])
    return f'''<section class="slider" aria-roledescription="carousel" aria-label="{t("Highlights","Öne çıkanlar")[L]}"><div class="track" tabindex="0">
<div class="slide"><h1>{t("One stop for all your dental problems","Tüm diş sorunlarınız için tek adres")[L]}</h1><p>{t("From check-ups and fillings to root canals, implants and braces, your care is planned in one place in Şişli, Istanbul.","Muayene ve dolgudan kanal tedavisi, implant ve diş teline kadar tedaviniz İstanbul, Şişli'de tek bir yerde planlanır.")[L]}</p><a class="btn" href="{u("dentistry",L)}">{t("See treatments","Tedavileri görün")[L]}</a>{art.one_stop(L)}</div>
<div class="slide s2"><h2>{t("Waiting until you go back home?","Memlekete dönmeyi mi bekliyorsunuz?")[L]}</h2><p>{t("A small cavity can become a root canal while you wait for your next trip. Get it checked now, while treatment may still be simple.","Küçük bir çürük, bir sonraki yolculuğunuzu beklerken kanal tedavisi gerektirebilir. Tedavi henüz basit olabilecekken şimdi kontrol ettirin.")[L]}</p><a class="btn" href="{u("contact",L)}">{t("Ask for an appointment","Randevu isteyin")[L]}</a>{art.delay(L)}</div></div>
<div class="ctl"><button type="button" data-d="-1" aria-label="{t("Previous slide","Önceki")[L]}"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><span class="dots"><i class="on"></i><i></i></span><button type="button" data-d="1" aria-label="{t("Next slide","Sonraki")[L]}"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div></section>
<section class="band"><div class="in two"><h2>{NAME}</h2><div><p class="lede">{t("I'm a dentist in Istanbul, with an emphasis on careful diagnosis and clear treatment planning. Each first visit begins with a thorough examination, followed by a discussion of the options suited to your needs. Consultations are available in English, Hindi, Urdu and Turkish.","İstanbul'da diş hekimiyim; özenli tanıya ve anlaşılır tedavi planlamasına önem veriyorum. İlk randevu kapsamlı bir muayeneyle başlar, ardından ihtiyaçlarınıza uygun seçenekler birlikte değerlendirilir. Görüşmeler Türkçe, İngilizce, Hintçe ve Urduca yapılabilir.")[L]}</p><p><a href="{u("about",L)}">{t("More about me","Hakkımda daha fazlası")[L]}</a></p></div></div></section>
<section class="band soft"><div class="in"><div class="head"><h2>{t("Treatments","Tedaviler")[L]}</h2><p>{t("Tap a treatment to read about it.","Okumak için bir tedaviye dokunun.")[L]}</p></div>{boxes(L, False)}</div></section>
<section class="band"><div class="in"><div class="head"><h2>{t("Questions patients ask","Hastaların sorduğu sorular")[L]}</h2><p><a href="{u("blog",L)}">{t("All questions","Tüm sorular")[L]}</a></p></div><ul class="qs">{bl}</ul></div></section>{cta(L)}'''

def dentistry(L):
    return f'''<section class="band top"><div class="in"><h1>{t("General dentistry in Şişli, Istanbul","Şişli, İstanbul'da genel diş hekimliği")[L]}</h1><p class="lede">{t("Every treatment starts with an examination. What suits you depends on what we find, so use this page as a guide, not a diagnosis.","Her tedavi muayeneyle başlar. Size neyin uygun olduğu bulgulara bağlıdır; bu sayfa bir tanı değil, yol göstericidir.")[L]}</p></div></section>
<section class="band"><div class="in">{boxes(L, True)}</div></section>{cta(L)}'''

def about(L):
    f = "".join(f"<div><dt>{e(a[L])}</dt><dd>{e(b[L])}</dd></div>" for a, b in ABOUT_FACTS)
    return f'''<section class="band top"><div class="in"><h1>{t("About Dr Taha Sıddıkuı","Dr Taha Sıddıkuı hakkında")[L]}</h1></div></section>
<section class="band"><div class="in two rev"><div class="prose">{"".join(f"<p>{e(x)}</p>" for x in ABOUT[L])}</div><dl class="facts">{f}</dl></div></section>{cta(L)}'''

def languages(L):
    fq = "".join(f"<article><h2>{e(q[L])}</h2><div><p>{e(a[L])}</p></div></article>" for q, a in LANG_FAQ)
    def nat(x, c, d): return f'<div lang="{c}" dir="{d}" class="nat"><h2>{x[0]}</h2>{"".join(f"<p>{p}</p>" for p in x[1])}</div>'
    return f'''<section class="band top"><div class="in"><h1>{t("Hindi and Urdu speaking dentist in Istanbul","İstanbul'da Hintçe ve Urduca konuşan diş hekimi")[L]}</h1><p class="lede">{t("If you are from India or Pakistan and living, studying or staying in Istanbul, you can explain your problem in the language you think in. I trained in India and see patients in Şişli.","Hindistan veya Pakistan'dansanız ve İstanbul'da yaşıyor, okuyor ya da kalıyorsanız, sorununuzu düşündüğünüz dilde anlatabilirsiniz. Hindistan'da eğitim aldım ve Şişli'de hasta görüyorum.")[L]}</p></div></section>
<div class="nats">{nat(HI,"hi","ltr")}{nat(UR,"ur","rtl")}</div>
<section class="band"><div class="in list">{fq}</div></section>{cta(L)}'''

def blog(L):
    li = "".join(f'<li><a href="{u("post-"+p["id"],L)}">{e(p["q"][L])}</a><p>{e(p["d"][L])}</p></li>' for p in POSTS)
    return f'''<section class="band top"><div class="in"><h1>{t("Questions patients ask, answered","Hastaların sorduğu sorular ve cevapları")[L]}</h1><p class="lede">{t("The short answer first, then the reasons.","Önce kısa cevap, sonra nedenleri.")[L]}</p></div></section>
<section class="band"><div class="in"><ul class="qs big">{li}</ul></div></section>{cta(L)}'''

def post(p, L):
    i = POSTS.index(p); more = [POSTS[(i + k) % len(POSTS)] for k in (1, 2, 3)]
    src = "".join(f'<li><a href="{s}" rel="noopener" target="_blank">{e(n)}</a></li>' for n, s in p["s"])
    mo = "".join(f'<li><a href="{u("post-"+m["id"],L)}">{e(m["q"][L])}</a></li>' for m in more)
    return f'''<article><header class="band top"><div class="in"><p class="crumb"><a href="{u("blog",L)}">Blog</a></p><h1>{e(p["q"][L])}</h1><p>{NAME}, <time datetime="{DATE}">{t("8 December 2026","8 Aralık 2026")[L]}</time></p></div></header>
<div class="band"><div class="in two rev"><div class="prose">{md(p["b"][L])}<p class="note">{t("This is general information. It cannot replace an examination.","Bu genel bir bilgilendirmedir. Muayenenin yerini tutmaz.")[L]}</p></div>
<aside><h2>{t("Sources","Kaynaklar")[L]}</h2><ul>{src}</ul><h2>{t("Read next","Sıradaki sorular")[L]}</h2><ul>{mo}</ul></aside></div></div></article>{cta(L)}'''

def contact(L):
    opts = t(["My tooth hurts", "My gums bleed or swell", "Something broke", "I'm missing a tooth", "I want a check-up or cleaning", "I want straighter or whiter teeth", "Something else"],
             ["Dişim ağrıyor", "Diş etim kanıyor veya şişiyor", "Bir şey kırıldı", "Dişim eksik", "Muayene veya temizlik istiyorum", "Daha düzgün veya beyaz diş istiyorum", "Başka bir şey"])[L]
    r = "".join(f'<label class="pick"><input type="radio" name="problem" value="{e(o)}" required><span>{e(o)}</span></label>' for o in opts)
    langs = "".join(f"<option>{g[0]}</option>" for g in (GREET if L == "en" else GREET[::-1]))
    return f'''<section class="band top"><div class="in"><h1>{t("What is bothering you?","Sizi ne rahatsız ediyor?")[L]}</h1><p class="lede">{t("This is a request, not a confirmed booking. We will reply with possible times in Şişli.","Bu bir taleptir, kesinleşmiş randevu değildir. Şişli'deki uygun saatlerle size dönüş yapacağız.")[L]}</p></div></section>
<section class="band"><div class="in two rev"><form name="enquiry-{L}" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="{u("thanks",L)}">
<input type="hidden" name="form-name" value="enquiry-{L}"><p class="hp"><label>Leave empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<fieldset><legend>{t("Choose the closest one","En yakın olanı seçin")[L]}</legend><div class="picks">{r}</div></fieldset>
<label for="n-{L}">{t("Your name","Adınız")[L]}<input id="n-{L}" name="name" required autocomplete="name"></label>
<label for="p-{L}">{t("Phone or WhatsApp, with country code","Telefon veya WhatsApp, ülke koduyla")[L]}<input id="p-{L}" name="phone" type="tel" required autocomplete="tel" placeholder="+90"></label>
<label for="l-{L}">{t("Language you prefer","Tercih ettiğiniz dil")[L]}<select id="l-{L}" name="language">{langs}</select></label>
<label for="w-{L}">{t("Days or times that suit you (optional)","Size uygun gün veya saatler (isteğe bağlı)")[L]}<input id="w-{L}" name="when"></label>
<label for="m-{L}">{t("Anything else (optional)","Eklemek istedikleriniz (isteğe bağlı)")[L]}<textarea id="m-{L}" name="message" rows="4"></textarea></label>
<label class="ok"><input type="checkbox" name="consent" value="yes" required><span>{t("I have read the","")[L]} <a href="{u("privacy",L)}">{t("privacy notice","Aydınlatma metnini")[L]}</a> {t("and give my explicit consent to my details, including health information, being used to answer this enquiry and stored outside Türkiye.","okudum; sağlık verilerim dahil bilgilerimin bu talebi yanıtlamak için işlenmesine ve yurt dışında saklanmasına açık rıza veriyorum.")[L]}</span></label>
<button class="btn">{t("Send request","Talebi gönder")[L]}</button>{PREVIEW_NOTE[L] if PREVIEW else ""}</form>
<aside><h2>WhatsApp</h2><p><a href="{wal(L)}" target="_blank" rel="noopener">{PHONE_SHOW}</a></p><h2>{t("Where","Yer")[L]}</h2><p>{t("Şişli, Istanbul. We will send the exact address once a time is agreed.","Şişli, İstanbul. Saati kararlaştırınca tam adresi göndereceğiz.")[L]}</p>
<h2>{t("If it is an emergency","Acil durumda")[L]}</h2><p>{t("Do not wait for a reply. With spreading swelling, trouble breathing or swallowing, or bleeding that will not stop, call 112 or go to an emergency department.","Yanıt beklemeyin. Yayılan şişlik, nefes alma veya yutma güçlüğü ya da durmayan kanama varsa 112'yi arayın veya acil servise gidin.")[L]}</p></aside></div></section>'''

def simple(h, body): return f'<section class="band top"><div class="in"><h1>{h}</h1></div></section><section class="band"><div class="in prose">{body}</div></section>'

def pages(L):
    P = [("home", t("Indian-Trained Dentist in Istanbul | Dr Taha Sıddıkuı", "Şişli Diş Hekimi Dr Taha Sıddıkuı | İstanbul")[L],
      t("General dentist in Şişli, Istanbul, trained in India. Appointments in English, Hindi, Urdu and Turkish. Read about treatments or send an enquiry.", "Şişli, İstanbul'da genel diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe randevu. Tedaviler hakkında bilgi alın veya talep gönderin.")[L], home(L)),
     ("dentistry", t("General Dentistry in Şişli, Istanbul | Dr Taha Sıddıkuı", "Genel Diş Hekimliği, Şişli | Dr Taha Sıddıkuı")[L],
      t("Root canals, fillings, cleaning, implants, veneers, whitening, braces and Invisalign, explained simply by an English, Hindi and Urdu speaking dentist.", "Kanal tedavisi, dolgu, diş taşı temizliği, implant, lamine, beyazlatma, diş teli ve Invisalign hakkında sade bilgiler.")[L], dentistry(L)),
     ("about", t("About Dr Taha Sıddıkuı, Dentist in Istanbul", "Dr Taha Sıddıkuı Hakkında | Diş Hekimi, İstanbul")[L],
      t("Dentist trained in Bengaluru, India, with a fellowship in implantology. Based in Istanbul and speaks English, Hindi, Urdu and Turkish.", "Bengaluru, Hindistan'da eğitim almış, implantoloji fellowship programına katılmış diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe konuşur.")[L], about(L)),
     ("languages", t("Hindi & Urdu Speaking Dentist in Istanbul | Dr Taha", "Hintçe ve Urduca Konuşan Diş Hekimi, İstanbul")[L],
      t("Looking for an Indian dentist or a Hindi or Urdu speaking dentist in Istanbul? Dr Taha Sıddıkuı trained in India and sees patients in Şişli.", "İstanbul'da Hintçe veya Urduca konuşan diş hekimi mi arıyorsunuz? Dr Taha Sıddıkuı Hindistan'da eğitim aldı ve Şişli'de hasta görüyor.")[L], languages(L)),
     ("blog", t("Dental Questions Answered | Dr Taha Sıddıkuı", "Diş Sağlığı Soruları ve Cevapları | Dr Taha Sıddıkuı")[L],
      t("Short, clear answers to the dental questions patients really ask, from toothache that vanishes to whether cleaning loosens teeth.", "Kendiliğinden geçen diş ağrısından temizliğin dişleri sallayıp sallamadığına, hastaların gerçekten sorduğu sorulara kısa cevaplar.")[L], blog(L)),
     ("contact", t("Dentist Appointment in Şişli, Istanbul | Dr Taha Sıddıkuı", "Randevu Talebi, Şişli | Dr Taha Sıddıkuı")[L],
      t("Ask for a dental appointment in Şişli, Istanbul, in English, Hindi, Urdu or Turkish.", "Şişli, İstanbul'da İngilizce, Hintçe, Urduca veya Türkçe diş hekimi randevusu isteyin.")[L], contact(L)),
     ("privacy", t("Privacy Notice | Dr Taha Sıddıkuı", "KVKK Aydınlatma Metni | Dr Taha Sıddıkuı")[L], t("How enquiries sent through this website are handled.", "Bu site üzerinden gönderilen taleplerin nasıl işlendiği.")[L], simple(t("Privacy notice", "KVKK aydınlatma metni")[L], md(PRIVACY[L]))),
     ("thanks", t("Request sent | Dr Taha Sıddıkuı", "Talep gönderildi | Dr Taha Sıddıkuı")[L], "", simple(t("Thank you, your request was sent", "Teşekkürler, talebiniz gönderildi")[L], f'<p>{t("We will contact you on the number you gave.", "Verdiğiniz numaradan size ulaşacağız.")[L]}</p><p><a href="{u("blog",L)}">{t("Read the questions patients ask","Hastaların sorduğu soruları okuyun")[L]}</a></p>'))]
    for p in POSTS: P.append(("post-" + p["id"], p["q"][L] + (" | Dr Taha" if len(p["q"][L]) < 58 else ""), p["d"][L], post(p, L)))
    return P

CSS = open(ROOT + "/style.css", encoding="utf8").read()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Noto+Nastaliq+Urdu:wght@400;600&family=Playfair+Display:wght@500;600&family=Tiro+Devanagari+Hindi&display=swap">'
SLIDEJS = "document.querySelectorAll('.slider').forEach(s=>{const k=s.querySelector('.track'),d=[...s.querySelectorAll('.dots i')],n=d.length,at=()=>Math.round(k.scrollLeft/(k.clientWidth||1)),go=i=>k.scrollTo({left:((i+n)%n)*k.clientWidth,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});k.addEventListener('scroll',()=>d.forEach((x,i)=>x.classList.toggle('on',i===at())));s.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>go(at()+ +b.dataset.d)));k.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();go(at()+(e.key==='ArrowRight'?1:-1))}})});"
OPENJS = "<script>{const o=()=>{const d=document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS')d.open=true};addEventListener('hashchange',o);o()}</script>"
NAV = [("dentistry", t("Treatments", "Tedaviler")), ("about", t("About", "Hakkımda")), ("blog", t("Blog", "Blog"))]

def shell(key, L, body):
    o = "tr" if L == "en" else "en"
    sec = "blog" if key.startswith("post-") else key
    nav = "".join(f'<a href="{u(k,L)}"{" aria-current=page" if k == sec else ""}>{n[L]}</a>' for k, n in NAV)
    return f'''<header class="site"><div class="in"><a class="brand" href="{u("home",L)}">{NAME}</a><nav aria-label="{t("Main","Ana menü")[L]}">{nav}</nav><span class="sw" role="group" aria-label="Language / Dil"><a href="{u(key,"en")}" lang="en" hreflang="en" title="English"{" aria-current=true" if L=="en" else ""}>EN</a><a href="{u(key,"tr")}" lang="tr" hreflang="tr" title="Türkçe"{" aria-current=true" if L=="tr" else ""}>TR</a></span></div></header>
<main>{body}</main><footer class="site"><div class="in"><div><b>{NAME}</b><br>{t("General dentist, Şişli, Istanbul","Genel diş hekimi, Şişli, İstanbul")[L]}</div><div>{t("English, Hindi, Urdu, Turkish","İngilizce, Hintçe, Urduca, Türkçe")[L]}<br>WhatsApp {PHONE_SHOW}</div><div><a href="{u("languages",L)}">{t("Hindi and Urdu speaking dentist","Hintçe ve Urduca konuşan diş hekimi")[L]}</a><br><a href="{u("privacy",L)}">{t("Privacy notice","KVKK aydınlatma metni")[L]}</a></div></div></footer>'''

def ld(key, L, title, desc):
    url = SITE + PATHS[key][L]; pid = SITE + "/#taha"
    person = {"@type": "Person", "@id": pid, "name": "Taha Sıddıkuı", "honorificPrefix": "Dr", "alternateName": ["Taha Siddikui", "Dr Taha Siddikui"], "jobTitle": "Dentist", "url": SITE + "/",
      "knowsLanguage": ["en", "hi", "ur", "tr"], "alumniOf": {"@type": "CollegeOrUniversity", "name": "Ramaiah University of Applied Sciences", "address": "Bengaluru, India"},
      "workLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": "Şişli", "addressRegion": "İstanbul", "addressCountry": "TR"}}}
    g = [person]
    if key == "home": g.append({"@type": "WebSite", "url": SITE + "/", "name": NAME, "inLanguage": ["en", "tr"]})
    if key == "about": g.append({"@type": "ProfilePage", "url": url, "mainEntity": {"@id": pid}})
    if key == "languages": g.append({"@type": "FAQPage", "inLanguage": L, "mainEntity": [{"@type": "Question", "name": q[L], "acceptedAnswer": {"@type": "Answer", "text": a[L]}} for q, a in LANG_FAQ]})
    if key.startswith("post-"):
        g.append({"@type": "BlogPosting", "headline": title.split(" | ")[0], "description": desc, "datePublished": DATE, "inLanguage": L, "author": {"@id": pid}, "mainEntityOfPage": url, "image": SITE + "/share.png"})
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Blog", "item": SITE + PATHS["blog"][L]}, {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": url}]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf8").write(s)

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
smap = []
for L in ("en", "tr"):
    for key, title, desc, body in pages(L):
        url = SITE + PATHS[key][L]; hide = key == "thanks"
        alt = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{PATHS[key][y]}">' for x, y in (("en", "en"), ("tr", "tr"), ("x-default", "en")))
        write(OUT + PATHS[key][L] + "index.html", f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if hide else f'<link rel="canonical" href="{url}">{alt}'}
<meta property="og:type" content="{"article" if key.startswith("post-") else "website"}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/share.png"><meta property="og:locale" content="{"en_GB" if L == "en" else "tr_TR"}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="/style.css"><script type="application/ld+json">{ld(key, L, title, desc)}</script></head><body>
{shell(key, L, body)}{OPENJS if key == "dentistry" else ""}{"<script>{" + SLIDEJS + "}</script>" if key == "home" else ""}</body></html>''')
        if not hide:
            smap.append(f'<url><loc>{url}</loc><lastmod>{DATE}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}{PATHS[key]["en"]}"/><xhtml:link rel="alternate" hreflang="tr" href="{SITE}{PATHS[key]["tr"]}"/></url>')
write(OUT + "/style.css", CSS)
if os.path.exists(ROOT + "/share.png"): shutil.copy(ROOT + "/share.png", OUT)
write(OUT + "/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(smap) + "\n</urlset>\n")
write(OUT + "/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
write(OUT + "/icon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1e3163"/><path d="M20 14c-8 0-10 9-7 17 2 6 3 19 8 19s4-13 11-13 6 13 11 13 6-13 8-19c3-8 1-17-7-17-5 0-7 3-12 3s-7-3-12-3z" fill="#fff"/></svg>')
write(OUT + "/404.html", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title><meta name="robots" content="noindex">{FONTS}<link rel="stylesheet" href="/style.css"></head><body>' + shell("home", "en", simple("This page does not exist", '<p><a href="/">Go to the home page</a> or <a href="/tr/">Türkçe ana sayfa</a>.</p>')) + "</body></html>")
write(OUT + "/netlify.toml", '[build]\n  publish = "."\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Content-Type-Options = "nosniff"\n    Referrer-Policy = "strict-origin-when-cross-origin"\n')

# single-file private preview: same pages, routed on the hash
PREVIEW = True
views = "".join(f'<div data-view id="{L}-{k}" lang="{L}" data-title="{e(ti)}"{"" if (L, k) == ("en", "home") else " hidden"}>{shell(k, L, b)}</div>' for L in ("en", "tr") for k, ti, _, b in pages(L))
write(PRE + "/index.html", f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dr Taha Website Draft</title>
<meta name="claude:search" content="Draft of a personal website for a general dentist in Istanbul, in English and Turkish. Visitors read about treatments, the dentist and common dental questions, and fill in an appointment request. White, light grey and navy, with a two-slide banner, icons and treatment boxes that open. Also: dental website, clinic landing page, dental blog.">
{FONTS}<style>{CSS}</style></head><body>{views}<script>{{
const vs=[...document.querySelectorAll('[data-view]')];
const go=()=>{{const id=location.hash.slice(1)||'en-home',el=document.getElementById(id)||document.getElementById('en-home'),v=el.closest('[data-view]')||vs[0];
vs.forEach(x=>x.hidden=x!==v);document.documentElement.lang=v.lang;if(el===v)scrollTo(0,0);else el.scrollIntoView()}};
addEventListener('hashchange',go);go();{SLIDEJS}
document.querySelectorAll('form').forEach(f=>f.addEventListener('submit',ev=>{{ev.preventDefault();f.querySelector('.sent').hidden=false}}));
}}</script></body></html>''')
print(len(smap), "indexable pages")
