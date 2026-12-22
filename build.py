import json, os, shutil, html, re, datetime
from html.parser import HTMLParser
from urllib.parse import quote
from content import *
import extra, art; extra.apply(POSTS)
from problems import PROBLEMS
from plans import PLANS, SHOW_SAVINGS
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = ROOT + "/site"; PRE = ROOT + "/preview"
e = html.escape
PREVIEW = False

PATHS = {
 "home": t("/", "/tr/"), "dentistry": t("/general-dentistry/", "/tr/genel-dis-hekimligi/"),
 "about": t("/about/", "/tr/hakkimda/"), "languages": t("/hindi-urdu-speaking-dentist-istanbul/", "/tr/hintce-urduca-konusan-dis-hekimi-istanbul/"),
 "blog": t("/blog/", "/tr/blog/"), "problems": t("/dental-problems/", "/tr/dis-sorunlari/"), "plans": t("/plans/", "/tr/"), "contact": t("/contact/", "/tr/iletisim/"), "privacy": t("/privacy/", "/tr/gizlilik/")}
for p in POSTS: PATHS["post-" + p["id"]] = t(f"/blog/{p['slug']['en']}/", f"/tr/blog/{p['slug']['tr']}/")

EN_ONLY = {"plans"}   # pages with no Turkish version; their TR switch goes to the Turkish home page

def u(key, L, anchor=""):
    if L == "tr" and key in EN_ONLY: key = "home"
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
<p class="acts"><a class="btn" href="{wal(L)}" target="_blank" rel="noopener">{t("Book an appointment","Randevu alın")[L]}</a></p></div></section>'''

def group(L):
    return f'''<section class="band"><div class="in"><div class="join"><div><h2>{t("Join Daat ki Baat on WhatsApp","WhatsApp'ta Daat ki Baat grubuna katılın")[L]}</h2><p>{t("Daat ki Baat is my WhatsApp group. I keep posting dental facts and tips there, and I answer your questions. It's free, and you can leave at any time.","Daat ki Baat, WhatsApp grubum. Orada diş sağlığıyla ilgili bilgiler ve ipuçları paylaşıyor, sorularınızı yanıtlıyorum. Katılmak ücretsizdir ve istediğiniz zaman ayrılabilirsiniz.")[L]}</p><p class="small">{t("Other members of the group can see your phone number.","Gruptaki diğer üyeler telefon numaranızı görebilir.")[L]}</p></div><p class="acts"><a class="btn" href="{GROUP}" target="_blank" rel="noopener">{t("Join the group","Gruba katılın")[L]}</a></p></div></div></section>'''

def pct(n, L): return f"{n}%" if L == "en" else f"%{n}"

def plancards(L, full):
    out = []
    for p in PLANS:
        n = p["name"][L]; items = [x[L] for x in p["items"]]
        if SHOW_SAVINGS: items.append(t(f"{p['off']}% off any other treatment", f"Diğer tedavilerde %{p['off']} indirim")[L])
        tag = f'<span class="tag">{e(p["tag"][L])}</span>' if p["tag"] else ""
        li = "".join(f"<li>{e(x)}</li>" for x in items)
        price = ""
        if SHOW_SAVINGS and full:
            rows = "".join(f'<tr><th scope="row">{k}</th><td><b>{pct(x, L)}</b></td></tr>' for k, x in enumerate(p["saves"], 1))
            price = f'''<table><caption>{t("Saving compared with normal prices","Normal fiyatlara göre kazanç")[L]}</caption><thead><tr><th scope="col">{t("People","Kişi")[L]}</th><th scope="col">{t("You save","Kazancınız")[L]}</th></tr></thead><tbody>{rows}</tbody></table>'''
        elif SHOW_SAVINGS:
            x, y = pct(p["saves"][0], L), pct(p["saves"][-1], L)
            price = t(f'<p class="from"><b>Save {x}</b> for one person, {y} for five</p>', f'<p class="from"><b>{x} kazanç</b> bir kişi için, beş kişi için {y}</p>')[L]
        msg = t(f"Hello, I'd like to ask about the {n} plan.", f"Merhaba, {n} planı hakkında bilgi almak istiyorum.")[L]
        act = f'<a class="btn" href="{wa(msg)}" target="_blank" rel="noopener">{t(f"Ask about {n}", f"{n} planını sorun")[L]}</a>' if full else f'<a href="{u("plans", L, aid("plan-" + p["id"], L))}">{t(f"See the {n} plan", f"{n} planını inceleyin")[L]}</a>'
        h = "h2" if full else "h3"
        ident = f' id="{aid("plan-" + p["id"], L)}"' if full else ""
        out.append(f'<article class="plan{" top" if p["tag"] else ""}"{ident}><div class="ph"><{h}>{n}</{h}>{tag}</div><p class="each">{t("Each person gets","Kişi başı")[L]}</p><ul>{li}</ul>{price}<p class="pa">{act}</p></article>')
    return f'<div class="plans">{"".join(out)}</div>'

def planband(L):
    return f'''<section class="band"><div class="in"><div class="head"><h2>{t("Discover plans","Planları keşfedin")[L]}</h2><p><a href="{u("plans",L)}">{t("Compare all plans","Tüm planları karşılaştırın")[L]}</a></p></div>{plancards(L, False)}</div></section>'''

def plans(L):
    return f'''<section class="band top"><div class="in"><h1>{t("Discover plans","Planları keşfedin")[L]}</h1><p class="lede">{t("Three plans for one person or up to five people. Each person gets everything listed in the plan.","Bir kişiden beş kişiye kadar üç plan. Planda yazan her şey kişi başınadır.")[L]}</p></div></section>
<section class="band"><div class="in">{plancards(L, True)}<p class="note">{t("Which treatment you need is decided after an examination.","Hangi tedaviye ihtiyacınız olduğuna muayeneden sonra karar verilir.")[L]}</p></div></section>{cta(L)}'''

def home(L):
    bl = "".join(f'<li><a href="{u("post-"+p["id"],L)}">{e(p["q"][L])}</a></li>' for p in POSTS[:4])
    return f'''<section class="slider" aria-roledescription="carousel" aria-label="{t("Highlights","Öne çıkanlar")[L]}"><div class="track" tabindex="0">
<div class="slide"><h1>{t("One stop for all your dental problems","Tüm diş sorunlarınız için tek adres")[L]}</h1><p>{t("From check-ups and fillings to root canals, implants and braces, your care is planned in one place.","Muayene ve dolgudan kanal tedavisi, implant ve diş teline kadar tedaviniz tek bir yerde planlanır.")[L]}</p><a class="btn" href="{u("dentistry",L)}">{t("See treatments","Tedavileri görün")[L]}</a>{art.one_stop(L)}</div>
<div class="slide s2"><h2>{t("Waiting until you go back home?","Memlekete dönmeyi mi bekliyorsunuz?")[L]}</h2><p>{t("A small cavity can become a root canal while you wait for your next trip. Get it checked now, while treatment may still be simple.","Küçük bir çürük, bir sonraki yolculuğunuzu beklerken kanal tedavisi gerektirebilir. Tedavi henüz basit olabilecekken şimdi kontrol ettirin.")[L]}</p><a class="btn" href="{wal(L)}" target="_blank" rel="noopener">{t("Book an appointment","Randevu alın")[L]}</a>{art.delay(L)}</div></div>
<div class="ctl"><button type="button" data-d="-1" aria-label="{t("Previous slide","Önceki")[L]}"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7"/></svg></button><span class="dots"><i class="on"></i><i></i></span><button type="button" data-d="1" aria-label="{t("Next slide","Sonraki")[L]}"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></svg></button></div></section>
<section class="band"><div class="in two"><h2>{NAME}</h2><div><p class="lede">{t("A dentist in Istanbul, with an emphasis on careful diagnosis and clear treatment planning. Each first visit begins with a thorough examination, followed by a discussion of the options suited to your needs. Consultations are available in English, Hindi, Urdu and Turkish.","İstanbul'da bir diş hekimi; özenli tanıya ve anlaşılır tedavi planlamasına önem veriyor. İlk randevu kapsamlı bir muayeneyle başlar, ardından ihtiyaçlarınıza uygun seçenekler birlikte değerlendirilir. Görüşmeler Türkçe, İngilizce, Hintçe ve Urduca yapılabilir.")[L]}</p><p><a href="{u("about",L)}">{t("More about me","Hakkımda daha fazlası")[L]}</a></p></div></div></section>
<section class="band soft"><div class="in"><div class="head"><h2>{t("Treatments","Tedaviler")[L]}</h2><p>{t("Tap a treatment to read about it.","Okumak için bir tedaviye dokunun.")[L]}</p></div>{boxes(L, False)}</div></section>
{planband(L) if L == "en" else ""}<section class="band{" soft" if L == "en" else ""}"><div class="in"><div class="head"><h2>{t("Questions patients ask","Hastaların sorduğu sorular")[L]}</h2><p><a href="{u("blog",L)}">{t("All questions","Tüm sorular")[L]}</a></p></div><ul class="qs">{bl}</ul></div></section>{group(L)}{cta(L)}'''

def dentistry(L):
    return f'''<section class="band top"><div class="in"><h1>{t("General dentistry in Şişli, Istanbul","Şişli, İstanbul'da genel diş hekimliği")[L]}</h1><p class="lede">{t("Every treatment starts with an examination. What suits you depends on what we find, so use this page as a guide, not a diagnosis.","Her tedavi muayeneyle başlar. Size neyin uygun olduğu bulgulara bağlıdır; bu sayfa bir tanı değil, yol göstericidir.")[L]}</p></div></section>
<section class="band"><div class="in">{boxes(L, True)}</div></section>{cta(L)}'''

def about(L):
    f = "".join(f"<div><dt>{e(a[L])}</dt><dd>{e(b[L])}</dd></div>" for a, b in ABOUT_FACTS)
    return f'''<section class="band top"><div class="in me"><figure class="photo"><img src="/{FACE}" width="400" height="400" alt="{t("Dr Taha Sıddıkuı, dentist in Şişli, Istanbul","Dr Taha Sıddıkuı, Şişli, İstanbul'da diş hekimi")[L]}"></figure><div><h1>{t("About Dr Taha Sıddıkuı","Dr Taha Sıddıkuı hakkında")[L]}</h1><p class="lede">{t("Dr Taha Sıddıkuı, dentist in Şişli, Istanbul","Dr Taha Sıddıkuı, Şişli, İstanbul'da diş hekimi")[L]}</p></div></div></section>
<section class="band"><div class="in two rev"><div class="prose">{md(ABOUT[L])}</div><dl class="facts">{f}</dl></div></section>{cta(L)}'''

def languages(L):
    fq = "".join(f"<article><h2>{e(q[L])}</h2><div><p>{e(a[L])}</p></div></article>" for q, a in LANG_FAQ)
    def nat(x, c, d): return f'<div lang="{c}" dir="{d}" class="nat"><h2>{x[0]}</h2>{"".join(f"<p>{p}</p>" for p in x[1])}</div>'
    return f'''<section class="band top"><div class="in"><h1>{t("Hindi and Urdu speaking dentist in Istanbul","İstanbul'da Hintçe ve Urduca konuşan diş hekimi")[L]}</h1><p class="lede">{t("If you are from India or Pakistan and living, studying or staying in Istanbul, you can explain your problem in the language you think in. I trained in India and see patients in Şişli.","Hindistan veya Pakistan'dansanız ve İstanbul'da yaşıyor, okuyor ya da kalıyorsanız, sorununuzu düşündüğünüz dilde anlatabilirsiniz. Hindistan'da eğitim aldım ve Şişli'de hasta görüyorum.")[L]}</p></div></section>
<div class="nats">{nat(HI,"hi","ltr")}{nat(UR,"ur","rtl")}</div>
<section class="band"><div class="in list">{fq}</div></section>{group(L)}{cta(L)}'''

def blog(L):
    li = "".join(f'<li><a href="{u("post-"+p["id"],L)}">{e(p["q"][L])}</a><p>{e(p["d"][L])}</p></li>' for p in POSTS)
    return f'''<section class="band top"><div class="in"><h1>{t("Questions patients ask, answered","Hastaların sorduğu sorular ve cevapları")[L]}</h1><p class="lede">{t("The short answer first, then the reasons.","Önce kısa cevap, sonra nedenleri.")[L]}</p></div></section>
<section class="band"><div class="in"><ul class="qs big">{li}</ul></div></section>
<section class="band soft"><div class="in"><h2>{t("Common dental problems, answered","Sık görülen diş sorunları ve cevapları")[L]}</h2><p class="lede">{t("Short answers to 200 questions patients ask, from a broken tooth to bleeding gums. Choose a topic.","Kırık bir dişten kanayan diş etlerine, hastaların sorduğu 200 soruya kısa cevaplar. Bir konu seçin.")[L]}</p>{jump(L, True)}</div></section>{group(L)}{cta(L)}'''

def jump(L, away=False):
    href = (lambda g: u("problems", L, g["id"][L])) if away else (lambda g: "#" + aid(g["id"][L], L))
    return f'<nav class="jump" aria-label="{t("Topics","Konular")[L]}">' + "".join(f'<a href="{href(g)}">{e(g["h"][L])}</a>' for g in PROBLEMS) + "</nav>"

def problems(L):
    more = {"languages": t("Read about appointments in Hindi and Urdu","Hintçe ve Urduca randevular hakkında okuyun")}
    n, out = 0, []
    for g in PROBLEMS:
        qs = ""
        for q, a, link in g["items"]:
            n += 1
            m = f'<p class="more"><a href="{u(link,L)}">{(more[link] if link in more else t("Read the full answer","Cevabın tamamını okuyun"))[L]}</a></p>' if link else ""
            qs += f'<details class="qa" id="{aid("q"+str(n),L)}"><summary>{e(q[L])}</summary><div><p>{e(a[L])}</p>{m}</div></details>'
        out.append(f'<section class="pgrp" id="{aid(g["id"][L],L)}" aria-labelledby="{aid(g["id"][L],L)}-h"><h2 id="{aid(g["id"][L],L)}-h">{e(g["h"][L])}</h2>{qs}<p class="grpbook"><a href="{wal(L)}" target="_blank" rel="noopener">{t("Book an appointment on WhatsApp","WhatsApp\'tan randevu alın")[L]}</a></p></section>')
    return f'''<section class="band top"><div class="in"><p class="crumb"><a href="{u("blog",L)}">Blog</a></p><h1>{t("Common dental problems, answered","Sık görülen diş sorunları ve cevapları")[L]}</h1><p class="lede">{t("Find your problem and tap the question to read a short answer. This is general information and cannot replace an examination.","Sorununuzu bulun ve kısa cevabı okumak için soruya dokunun. Bu genel bir bilgilendirmedir ve muayenenin yerini tutmaz.")[L]}</p>{jump(L)}</div></section>
<section class="band"><div class="in">{"".join(out)}</div></section>{group(L)}{cta(L)}'''

def post(p, L):
    i = POSTS.index(p); more = [POSTS[(i + k) % len(POSTS)] for k in (1, 2, 3)]
    src = "".join(f'<li><a href="{s}" rel="noopener" target="_blank">{e(n)}</a></li>' for n, s in p["s"])
    mo = "".join(f'<li><a href="{u("post-"+m["id"],L)}">{e(m["q"][L])}</a></li>' for m in more)
    return f'''<article><header class="band top"><div class="in"><p class="crumb"><a href="{u("blog",L)}">Blog</a></p><h1>{e(p["q"][L])}</h1><p>{NAME}, <time datetime="{DATE}">{t("8 December 2026","8 Aralık 2026")[L]}</time></p></div></header>
<div class="band"><div class="in two rev"><div class="prose">{md(p["b"][L])}<p class="note">{t("This is general information. It cannot replace an examination.","Bu genel bir bilgilendirmedir. Muayenenin yerini tutmaz.")[L]}</p></div>
<aside><h2>{t("Sources","Kaynaklar")[L]}</h2><ul>{src}</ul><h2>{t("Read next","Sıradaki sorular")[L]}</h2><ul>{mo}</ul></aside></div></div></article>{cta(L)}'''

def contact(L):
    return f'''<section class="band top"><div class="in"><h1>{t("Contact","İletişim")[L]}</h1><p class="lede">{t("The easiest way to reach me is WhatsApp. Tell me what's bothering you, your name and some times that suit you, and I'll reply to arrange an appointment.","Bana ulaşmanın en kolay yolu WhatsApp. Sizi neyin rahatsız ettiğini, adınızı ve size uygun birkaç zamanı yazın; randevu ayarlamak için size dönüş yapacağım.")[L]}</p></div></section>
<section class="band"><div class="in"><dl class="facts">
<div><dt>WhatsApp</dt><dd><a href="{wal(L)}" target="_blank" rel="noopener">{PHONE_SHOW}</a></dd></div>
<div><dt>{t("Phone","Telefon")[L]}</dt><dd><a href="tel:+{PHONE}">{PHONE_SHOW}</a></dd></div>
<div><dt>{t("Where","Yer")[L]}</dt><dd>{t("Şişli, Istanbul. I'll send the exact address once we agree on a time.","Şişli, İstanbul. Bir zamanda anlaştığımızda tam adresi gönderirim.")[L]}</dd></div>
<div><dt>{t("WhatsApp group","WhatsApp grubu")[L]}</dt><dd><a href="{GROUP}" target="_blank" rel="noopener">Daat ki Baat</a>: {t("dental facts, tips and answers to your questions","diş sağlığı bilgileri, ipuçları ve sorularınıza cevaplar")[L]}</dd></div>
<div><dt>{t("Languages","Diller")[L]}</dt><dd>{t("English, Hindi, Urdu, Turkish","İngilizce, Hintçe, Urduca, Türkçe")[L]}</dd></div>
</dl><p class="note">{t("For a medical emergency, such as swelling that is spreading or trouble breathing or swallowing, call 112.","Yayılan şişlik veya nefes alma ya da yutkunma güçlüğü gibi acil bir durumda 112'yi arayın.")[L]}</p></div></section>{cta(L)}'''

def simple(h, body): return f'<section class="band top"><div class="in"><h1>{h}</h1></div></section><section class="band"><div class="in prose">{body}</div></section>'

def pages(L):
    P = [("home", t("Indian-Trained Dentist in Istanbul | Dr Taha Sıddıkuı", "Şişli Diş Hekimi Dr Taha Sıddıkuı | İstanbul")[L],
      t("General dentist in Şişli, Istanbul, trained in India. Appointments in English, Hindi, Urdu and Turkish. Read about treatments or book on WhatsApp.", "Şişli, İstanbul'da genel diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe randevu. Tedaviler hakkında bilgi alın veya WhatsApp'tan randevu alın.")[L], home(L)),
     ("dentistry", t("General Dentistry in Şişli, Istanbul | Dr Taha Sıddıkuı", "Genel Diş Hekimliği, Şişli | Dr Taha Sıddıkuı")[L],
      t("Root canals, fillings, cleaning, implants, veneers, whitening, braces and Invisalign, explained simply by an English, Hindi and Urdu speaking dentist.", "Kanal tedavisi, dolgu, diş taşı temizliği, implant, lamine, beyazlatma, diş teli ve Invisalign hakkında sade bilgiler.")[L], dentistry(L)),
     ("about", t("About Dr Taha Sıddıkuı, Dentist in Istanbul", "Dr Taha Sıddıkuı Hakkında | Diş Hekimi, İstanbul")[L],
      t("Dentist trained in Bengaluru, India, with a fellowship in implantology. Based in Istanbul and speaks English, Hindi, Urdu and Turkish.", "Bengaluru, Hindistan'da eğitim almış, implantoloji fellowship programına katılmış diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe konuşur.")[L], about(L)),
     ("languages", t("Hindi & Urdu Speaking Dentist in Istanbul | Dr Taha", "Hintçe ve Urduca Konuşan Diş Hekimi, İstanbul")[L],
      t("Looking for an Indian dentist or a Hindi or Urdu speaking dentist in Istanbul? Dr Taha Sıddıkuı trained in India and sees patients in Şişli.", "İstanbul'da Hintçe veya Urduca konuşan diş hekimi mi arıyorsunuz? Dr Taha Sıddıkuı Hindistan'da eğitim aldı ve Şişli'de hasta görüyor.")[L], languages(L)),
     ("blog", t("Dental Questions Answered | Dr Taha Sıddıkuı", "Diş Sağlığı Soruları ve Cevapları | Dr Taha Sıddıkuı")[L],
      t("Short, clear answers to the dental questions patients really ask, from toothache that vanishes to whether cleaning loosens teeth.", "Kendiliğinden geçen diş ağrısından temizliğin dişleri sallayıp sallamadığına, hastaların gerçekten sorduğu sorulara kısa cevaplar.")[L], blog(L)),
     ("problems", t("Common Dental Problems Answered | Dr Taha Sıddıkuı", "Sık Görülen Diş Sorunları ve Cevapları | Dr Taha")[L],
      t("Toothache, a broken tooth, bleeding gums, wisdom teeth and more: 200 questions patients ask, answered simply by a dentist in Şişli, Istanbul.", "Diş ağrısı, kırık diş, kanayan diş eti, yirmilik dişler ve daha fazlası: hastaların sorduğu 200 soruya Şişli'deki bir diş hekiminden sade cevaplar.")[L], problems(L)),
     ("plans", t("Dental Plans in Şişli, Istanbul | Dr Taha Sıddıkuı", "Diş Tedavi Planları, Şişli | Dr Taha Sıddıkuı")[L],
      t("Compare the Regular, Gold and Premium dental plans for one to five people: cleaning, fillings or root canal, check-ups, X-rays and more.", "Bir ila beş kişilik Regular, Gold ve Premium planlarını karşılaştırın: temizlik, dolgu veya kanal tedavisi, muayene, röntgen ve daha fazlası.")[L], plans(L)),
     ("contact", t("Contact Dr Taha Sıddıkuı | Dentist in Şişli, Istanbul", "İletişim | Dr Taha Sıddıkuı, Şişli Diş Hekimi")[L],
      t("Book an appointment on WhatsApp in English, Hindi, Urdu or Turkish. General dentist in Şişli, Istanbul.", "İngilizce, Hintçe, Urduca veya Türkçe olarak WhatsApp'tan randevu alın. Şişli, İstanbul'da genel diş hekimi.")[L], contact(L)),
     ("privacy", t("Privacy Notice | Dr Taha Sıddıkuı", "KVKK Aydınlatma Metni | Dr Taha Sıddıkuı")[L], t("How appointment messages sent from this website are handled.", "Bu siteden gönderilen randevu mesajlarının nasıl işlendiği.")[L], simple(t("Privacy notice", "KVKK aydınlatma metni")[L], md(PRIVACY[L])))]
    for p in POSTS: P.append(("post-" + p["id"], p["q"][L] + (" | Dr Taha" if len(p["q"][L]) < 58 else ""), p["d"][L], post(p, L)))
    return [x for x in P if L == "en" or x[0] not in EN_ONLY]

PHOTO = "dr-taha-siddikui.jpg"; FACE = "dr-taha-siddikui-face.jpg"   # round head-and-shoulders crop shown beside the About heading   # portrait on the About page and in the structured data
CSS = open(ROOT + "/style.css", encoding="utf8").read()
import hashlib; CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]   # changes whenever the styling changes, so browsers fetch the new file
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Noto+Nastaliq+Urdu:wght@400;600&family=Playfair+Display:wght@500;600&family=Tiro+Devanagari+Hindi&display=swap">'
SLIDEJS = "document.querySelectorAll('.slider').forEach(s=>{const k=s.querySelector('.track'),d=[...s.querySelectorAll('.dots i')],n=d.length,at=()=>Math.round(k.scrollLeft/(k.clientWidth||1)),go=i=>k.scrollTo({left:((i+n)%n)*k.clientWidth,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});k.addEventListener('scroll',()=>d.forEach((x,i)=>x.classList.toggle('on',i===at())));s.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>go(at()+ +b.dataset.d)));k.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();go(at()+(e.key==='ArrowRight'?1:-1))}})});"
OPENJS = "<script>{const o=()=>{const d=document.getElementById(location.hash.slice(1));if(d&&d.tagName==='DETAILS')d.open=true};addEventListener('hashchange',o);o()}</script>"
NAV = [("dentistry", t("Treatments", "Tedaviler")), ("plans", t("Plans", "Planlar")), ("about", t("About", "Hakkımda")), ("blog", t("Blog", "Blog"))]

def shell(key, L, body):
    o = "tr" if L == "en" else "en"
    sec = "blog" if key.startswith("post-") or key == "problems" else key
    nav = "".join(f'<a href="{u(k,L)}"{" aria-current=page" if k == sec else ""}>{n[L]}</a>' for k, n in NAV if L == "en" or k not in EN_ONLY)
    return f'''<header class="site"><div class="in"><a class="brand" href="{u("home",L)}">{NAME}</a><nav aria-label="{t("Main","Ana menü")[L]}">{nav}</nav><span class="sw" role="group" aria-label="Language / Dil"><a href="{u(key,"en")}" lang="en" hreflang="en" title="English"{" aria-current=true" if L=="en" else ""}>EN</a><a href="{u(key,"tr")}" lang="tr" hreflang="tr" title="Türkçe"{" aria-current=true" if L=="tr" else ""}>TR</a></span></div></header>
<main>{body}</main><footer class="site"><div class="in"><div><b>{NAME}</b><br>{t("General dentist, Şişli, Istanbul","Genel diş hekimi, Şişli, İstanbul")[L]}<br><a href="{SAME_AS[0]}" target="_blank" rel="noopener me">Instagram</a> · <a href="{SAME_AS[1]}" target="_blank" rel="noopener me">LinkedIn</a><br><a href="{GROUP}" target="_blank" rel="noopener">{t("WhatsApp group: Daat ki Baat","WhatsApp grubu: Daat ki Baat")[L]}</a></div><div>{t("English, Hindi, Urdu, Turkish","İngilizce, Hintçe, Urduca, Türkçe")[L]}<br><a href="{u("contact",L)}">{t("Contact","İletişim")[L]}</a><br><a href="tel:+{PHONE}">{PHONE_SHOW}</a></div><div><a href="{u("languages",L)}">{t("Hindi and Urdu speaking dentist","Hintçe ve Urduca konuşan diş hekimi")[L]}</a><br><a href="{u("problems",L)}">{t("Common dental problems","Sık görülen diş sorunları")[L]}</a><br><a href="{u("privacy",L)}">{t("Privacy notice","KVKK aydınlatma metni")[L]}</a></div></div></footer>'''

def ld(key, L, title, desc):
    url = SITE + PATHS[key][L]; pid = SITE + "/#taha"
    person = {"@type": "Person", "@id": pid, "name": "Taha Sıddıkuı", "honorificPrefix": "Dr", "alternateName": ["Taha Siddikui", "Dr Taha Siddikui"], "jobTitle": "Dentist", "url": SITE + "/",
      "image": {"@type": "ImageObject", "@id": SITE + "/#photo", "url": SITE + "/" + PHOTO, "contentUrl": SITE + "/" + PHOTO, "width": 720, "height": 1080, "caption": "Dr Taha Sıddıkuı, dentist in Şişli, Istanbul"},
      "knowsLanguage": ["en", "hi", "ur", "tr"], "alumniOf": {"@type": "CollegeOrUniversity", "name": "Ramaiah University of Applied Sciences", "address": "Bengaluru, India"},
      "workLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": "Şişli", "addressRegion": "İstanbul", "addressCountry": "TR"}}}
    person["telephone"] = "+" + PHONE
    if SAME_AS: person["sameAs"] = SAME_AS
    dentist = {"@type": ["Dentist", "LocalBusiness"], "@id": SITE + "/#dentist", "name": NAME, "url": SITE + "/", "telephone": "+" + PHONE,
      "description": "Indian-trained general dentist in Şişli, Istanbul, seeing patients in English, Hindi, Urdu and Turkish. Appointments are booked on WhatsApp.",
      "image": SITE + "/share.png", "logo": SITE + "/icon.svg",
      "address": {"@type": "PostalAddress", "addressLocality": "Şişli", "addressRegion": "İstanbul", "addressCountry": "TR"},
      "areaServed": {"@type": "City", "name": "Istanbul"}, "availableLanguage": ["English", "Hindi", "Urdu", "Turkish"],
      "contactPoint": {"@type": "ContactPoint", "telephone": "+" + PHONE, "contactType": "appointments", "availableLanguage": ["English", "Hindi", "Urdu", "Turkish"], "url": wal(L)},
      "employee": {"@id": pid}}
    if SAME_AS: dentist["sameAs"] = SAME_AS
    person["worksFor"] = {"@id": SITE + "/#dentist"}
    g = [person, dentist]
    if key == "home": g.append({"@type": "WebSite", "url": SITE + "/", "name": NAME, "inLanguage": ["en", "tr"]})
    if key == "about": g.append({"@type": "ProfilePage", "url": url, "mainEntity": {"@id": pid}})
    if key == "languages": g.append({"@type": "FAQPage", "inLanguage": L, "mainEntity": [{"@type": "Question", "name": q[L], "acceptedAnswer": {"@type": "Answer", "text": a[L]}} for q, a in LANG_FAQ]})
    if key == "problems":
        g.append({"@type": "FAQPage", "url": url, "inLanguage": L, "author": {"@id": pid}, "mainEntity": [{"@type": "Question", "name": q[L], "acceptedAnswer": {"@type": "Answer", "text": a[L]}} for gr in PROBLEMS for q, a, _ in gr["items"]]})
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Blog", "item": SITE + PATHS["blog"][L]}, {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": url}]})
    if key.startswith("post-"):
        g.append({"@type": "BlogPosting", "headline": title.split(" | ")[0], "description": desc, "datePublished": DATE, "inLanguage": L, "author": {"@id": pid}, "mainEntityOfPage": url, "image": SITE + "/share.png"})
        g.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Blog", "item": SITE + PATHS["blog"][L]}, {"@type": "ListItem", "position": 2, "name": title.split(" | ")[0], "item": url}]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace("</", "<\\/")

class _MD(HTMLParser):
    SKIP = {"svg", "script", "style", "button", "noscript"}
    def __init__(self):
        super().__init__(); self.out, self.skip, self.href, self.atext, self.cur, self.nav, self.page = [], 0, None, "", "", 0, SITE
    def flush(self, prefix=""):
        t_ = " ".join(self.cur.split())
        if t_: self.out.append(prefix + t_)
        self.cur = ""
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in self.SKIP: self.skip += 1; return
        if self.skip: return
        if tag in ("h1", "h2", "h3", "p", "li", "summary", "dt", "dd", "div", "section", "details", "ul", "article", "aside", "header"): self.flush(getattr(self, "pre", ""))
        self.pre = {"h1": "# ", "h2": "## ", "h3": "### ", "summary": "### ", "li": "- ", "dt": "**", "dd": ""}.get(tag, "")
        if tag == "nav": self.flush(self.pre); self.nav += 1
        if tag == "a": self.href, self.atext = a.get("href", ""), ""
        if tag == "br": self.cur += " "
        if tag in ("tr", "table"): self.flush(self.pre); self.pre = "- " if tag == "tr" else ""
    def handle_endtag(self, tag):
        if tag in self.SKIP: self.skip -= 1; return
        if self.skip: return
        if tag == "a" and self.href is not None:
            h = self.href if self.href.startswith(("http", "tel:", "mailto:")) else (self.page + self.href if self.href.startswith("#") else SITE + self.href)
            self.cur += f"[{' '.join(self.atext.split())}]({h})"; self.href = None
            if self.nav: self.flush("- ")
            return
        if tag == "nav": self.nav -= 1
        if tag == "dt": self.cur += "**"
        if tag in ("th", "td"): self.cur += " | "
        if tag in ("tr", "caption"): self.cur = self.cur.rstrip(" |"); self.flush(self.pre); self.pre = ""
        if tag in ("h1", "h2", "h3", "p", "li", "summary", "dt", "dd"): self.flush(self.pre); self.pre = ""
    def handle_data(self, d):
        if self.skip: return
        if self.href is not None: self.atext += d
        else: self.cur += d

def tomd(body, page=SITE):
    p = _MD(); p.pre = ""; p.page = page; p.feed(body); p.flush(p.pre)
    out = []
    for line in p.out:
        if line.startswith(("#", "**")) and out and out[-1] != "": out.append("")
        out.append(line)
        if line.startswith("#"): out.append("")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(x if not (x and not x.startswith(("-", "#"))) else x + ("" if x.startswith(("-", "#")) else "\n") for x in out)).strip() + "\n"

def llms():
    md_url = lambda k, L: SITE + PATHS[k][L] + "index.md"
    by = {(k, L): (ti, d) for k, L, ti, d in mdl}
    r = [f"# {NAME}", "", "> Indian-trained general dentist in Şişli, Istanbul (Türkiye). Sees patients in English, Hindi, Urdu and Turkish. Appointments are booked on WhatsApp.", "",
         f"- Profession: dentist (general dentistry), studied in Bengaluru, India (Ramaiah University of Applied Sciences), fellowship in implantology",
         f"- Location: Şişli, Istanbul, Türkiye",
         f"- Languages: English, Hindi, Urdu, Turkish",
         f"- Book an appointment: WhatsApp {PHONE_SHOW} ({wa('Hello')})",
         f"- WhatsApp group: Daat ki Baat ({GROUP}), where Dr Taha posts dental facts and tips and answers questions",
         f"- Profiles: Instagram {SAME_AS[0]} · LinkedIn {SAME_AS[1]}",
         f"- Website languages: English and Turkish; every page has a Markdown version at index.md", ""]
    def sec(h, keys, L):
        r.append(f"## {h}"); r.append("")
        for k in keys:
            ti, d = by[(k, L)]; r.append(f"- [{ti}]({md_url(k, L)}): {d}")
        r.append("")
    main = ["home", "dentistry", "plans", "about", "languages", "problems", "blog", "contact"]
    sec("Main pages", main, "en")
    sec("Blog posts", ["post-" + p["id"] for p in POSTS], "en")
    sec("Türkçe sayfalar", [k for k in main if k not in EN_ONLY] + ["post-" + p["id"] for p in POSTS], "tr")
    r.append("## Optional"); r.append("")
    ti, d = by[("privacy", "en")]; r.append(f"- [{ti}]({md_url('privacy', 'en')}): {d}")
    r.append(f"- [Sitemap]({SITE}/sitemap.xml): all pages with English and Turkish alternates")
    return "\n".join(r) + "\n"

HTACCESS = """# Served by Apache/LiteSpeed hosting (Hostinger)
ErrorDocument 404 /404.html
<IfModule mod_mime.c>
  AddType "text/markdown; charset=utf-8" .md
  AddType "text/plain; charset=utf-8" .txt
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  <FilesMatch "\\.html$">
    Header add Link '</llms.txt>; rel="describedby"; type="text/plain"'
    Header add Link '<index.md>; rel="alternate"; type="text/markdown"'
    Header append Vary "Accept"
  </FilesMatch>
</IfModule>
<IfModule mod_rewrite.c>
  RewriteEngine On
  # Agents that ask for Markdown get the page's index.md
  RewriteCond %{HTTP:Accept} text/markdown [NC]
  RewriteCond %{REQUEST_URI} /$
  RewriteCond %{DOCUMENT_ROOT}%{REQUEST_URI}index.md -f
  RewriteRule ^(.*)$ /$1index.md [L]
</IfModule>
"""

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf8").write(s)

shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
smap, mdl = [], []
TODAY = datetime.date.today().isoformat()
for L in ("en", "tr"):
    for key, title, desc, body in pages(L):
        url = SITE + PATHS[key][L]; hide = False
        alt = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{PATHS[key][y]}">' for x, y in (("en", "en"), ("tr", "tr"), ("x-default", "en")) if not (y == "tr" and key in EN_ONLY))
        write(OUT + PATHS[key][L] + "index.html", f'''<!DOCTYPE html>
<html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}">{'<meta name="robots" content="noindex">' if hide else f'<link rel="canonical" href="{url}">{alt}'}
<meta property="og:type" content="{"article" if key.startswith("post-") else "website"}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/{PHOTO if key == "about" else "share.png"}"><meta property="og:locale" content="{"en_GB" if L == "en" else "tr_TR"}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/icon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="/style.css?v={CSSV}"><script type="application/ld+json">{ld(key, L, title, desc)}</script></head><body>
{shell(key, L, body)}{OPENJS if key in ("dentistry", "problems") else ""}{"<script>{" + SLIDEJS + "}</script>" if key == "home" else ""}</body></html>''')
        write(OUT + PATHS[key][L] + "index.md", f"# {title}\n\n> {desc}\n\nCanonical: {url}\n\n" + tomd(body, url))
        mdl.append((key, L, title.split(" | ")[0], desc))
        if not hide:
            smap.append(f'<url><loc>{url}</loc><lastmod>{TODAY}</lastmod><xhtml:link rel="alternate" hreflang="en" href="{SITE}{PATHS[key]["en"]}"/>' + ("" if key in EN_ONLY else f'<xhtml:link rel="alternate" hreflang="tr" href="{SITE}{PATHS[key]["tr"]}"/>') + (f'<image:image><image:loc>{SITE}/{PHOTO}</image:loc></image:image>' if key == "about" else "") + '</url>')
write(OUT + "/style.css", CSS)
if os.path.exists(ROOT + "/share.png"): shutil.copy(ROOT + "/share.png", OUT)
shutil.copy(ROOT + "/" + PHOTO, OUT); shutil.copy(ROOT + "/" + FACE, OUT)
write(OUT + "/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(smap) + "\n</urlset>\n")
write(OUT + "/robots.txt", f"# Content signals: https://contentsignals.org/\nUser-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
write(OUT + "/llms.txt", llms())
# Google Search Console ownership file: keep it, or the site stops being verified
write(OUT + "/googlec655f6b0cb11e474.html", "google-site-verification: googlec655f6b0cb11e474.html")
write(OUT + "/.htaccess", HTACCESS)
write(OUT + "/icon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#111"/><path d="M20 14c-8 0-10 9-7 17 2 6 3 19 8 19s4-13 11-13 6 13 11 13 6-13 8-19c3-8 1-17-7-17-5 0-7 3-12 3s-7-3-12-3z" fill="#fff"/></svg>')
write(OUT + "/404.html", f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found</title><meta name="robots" content="noindex">{FONTS}<link rel="stylesheet" href="/style.css?v={CSSV}"></head><body>' + shell("home", "en", simple("This page does not exist", '<p><a href="/">Go to the home page</a> or <a href="/tr/">Türkçe ana sayfa</a>.</p>')) + "</body></html>")
write(OUT + "/netlify.toml", '[build]\n  publish = "."\n[[headers]]\n  for = "/*"\n  [headers.values]\n    X-Content-Type-Options = "nosniff"\n    Referrer-Policy = "strict-origin-when-cross-origin"\n')

# single-file private preview: same pages, routed on the hash
PREVIEW = True
views = "".join(f'<div data-view id="{L}-{k}" lang="{L}" data-title="{e(ti)}"{"" if (L, k) == ("en", "home") else " hidden"}>{shell(k, L, b)}</div>' for L in ("en", "tr") for k, ti, _, b in pages(L))
write(PRE + "/index.html", f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dr Taha Website Draft</title>
<meta name="claude:search" content="Draft of a personal website for a general dentist in Istanbul, in English and Turkish. Visitors read about treatments, the dentist and common dental questions, and book an appointment on WhatsApp. White, light grey and navy, with a two-slide banner, icons and treatment boxes that open. Also: dental website, clinic landing page, dental blog.">
{FONTS}<style>{CSS}</style></head><body>{views}<script>{{
const vs=[...document.querySelectorAll('[data-view]')];
const go=()=>{{const id=location.hash.slice(1)||'en-home',el=document.getElementById(id)||document.getElementById('en-home'),v=el.closest('[data-view]')||vs[0];
vs.forEach(x=>x.hidden=x!==v);document.documentElement.lang=v.lang;if(el===v)scrollTo(0,0);else el.scrollIntoView()}};
addEventListener('hashchange',go);go();{SLIDEJS}}}</script></body></html>''')
print(len(smap), "indexable pages")
