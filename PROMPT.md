# Build the website of Dr Taha Sıddıkuı, dentist in Istanbul

Build this website exactly as specified. Use the wording in section 7 word for word, in both languages. Do not invent text, reviews, credentials, prices or opening hours. Everything you need is in this file.

## 1. What it is
A personal website for a dentist who sees patients in Şişli, Istanbul. Patients read about treatments and send an appointment request. It must be found when people search for an Indian-trained dentist, or a Hindi or Urdu speaking dentist, in Istanbul. Never name a clinic. The location is only "Şişli, Istanbul".

- Name, always spelled: Dr Taha Sıddıkuı
- WhatsApp: +90 546 908 54 74 (https://wa.me/905469085474, with a prefilled greeting in the page language)
- Languages spoken: English, Hindi, Urdu, Turkish

## 2. Technical
- Static multi-page HTML and CSS, no framework. Keep words in one content file and generate the pages with a small script, so edits are easy. Output goes to `site/`.
- Every page exists in English and Turkish, each at its own URL. JavaScript only for the home slider and for opening a treatment box from a link.
- Host on Netlify. Keep the site URL in one setting (currently https://drtahasiddikui.netlify.app) so it can change when I buy a domain. Do not publish until I say so.
- Must work at 360 px wide with no sideways scrolling, have visible keyboard focus, 44 px tap targets, and respect reduced motion.

## 3. Pages
| Page | English | Turkish |
|---|---|---|
| Home | / | /tr/ |
| Treatments | /general-dentistry/ | /tr/genel-dis-hekimligi/ |
| About | /about/ | /tr/hakkimda/ |
| Hindi and Urdu page | /hindi-urdu-speaking-dentist-istanbul/ | /tr/hintce-urduca-konusan-dis-hekimi-istanbul/ |
| Blog list | /blog/ | /tr/blog/ |
| Appointment | /appointment/ | /tr/randevu/ |
| Privacy (KVKK) | /privacy/ | /tr/gizlilik/ |
| Thank you (noindex) | /thank-you/ | /tr/tesekkurler/ |
| Blog post: toothache-stopped | /blog/toothache-went-away/ | /tr/blog/dis-agrisi-kendiliginden-gecti/ |
| Blog post: scaling-loose | /blog/does-teeth-cleaning-loosen-teeth/ | /tr/blog/dis-tasi-temizligi-disleri-sallar-mi/ |
| Blog post: root-canal-pain | /blog/does-a-root-canal-hurt/ | /tr/blog/kanal-tedavisi-acitir-mi/ |
| Blog post: knocked-out | /blog/knocked-out-tooth-what-to-do/ | /tr/blog/yerinden-cikan-dis-ne-yapmali/ |
| Blog post: chai-teeth | /blog/what-tea-does-to-your-teeth/ | /tr/blog/cay-dislere-ne-yapar/ |
| Blog post: bleeding-gums | /blog/gums-bleed-when-brushing/ | /tr/blog/fircalarken-dis-eti-kanamasi/ |
| Blog post: wisdom-teeth | /blog/do-wisdom-teeth-need-to-come-out/ | /tr/blog/yirmilik-dis-cekilmeli-mi/ |
| Blog post: whitening-enamel | /blog/does-whitening-ruin-teeth/ | /tr/blog/dis-beyazlatma-zararli-mi/ |

Also make a 404 page.

## 4. Design
- Calm, professional, light. Always light, even when the phone is in dark mode.
- Colours: white #ffffff, text #222f4b, secondary text #55607a, navy #1e3163 (buttons, links, bottom section), navy hover #2c4586, light grey #eff1f4, lines #d8dce4, slide 1 background #dfe3e9, slide 2 background #e9e6e4, footer #17264d. Red #c8544a only for the inflamed nerve in the slide 2 drawing.
- Type: Playfair Display for headings, Figtree for text, Tiro Devanagari Hindi for Hindi, Noto Nastaliq Urdu for Urdu (right to left).
- No stock photos, no emojis, no sales tone.
- The exact stylesheet is in section 8 and the exact drawings are in section 9. Use them.

**Header:** name on the left; Treatments, About, Blog; then an EN | TR switch that stays on the same page. No appointment button and no Hindi/Urdu tab in the header. On phones the menu links sit on a second row.

**Home, top to bottom**
1. Two-slide banner, centred text, swipeable (CSS scroll snap), with previous/next buttons, dots and arrow keys. No autoplay. Slide 1: headline, one sentence, "See treatments" button, a large tooth ringed by eight treatment icons. Slide 2: headline, one sentence, "Ask for an appointment" button, three teeth showing a cavity getting deeper.
2. Introduction: name on the left, paragraph and "More about me" link on the right.
3. Treatments: 12 white boxes on light grey, 4 columns on desktop, 3 on tablet, 2 on phones. Each has a line icon, the name and a plus sign. Tapping one opens it across the full row with a short description, and closes the one that was open. Use `<details name="...">`, so it works without JavaScript.
4. Questions patients ask: the first four blog questions, with a link to all.
5. Bottom section in navy: the heading "Tell us what's bothering you." / "Sizi neyin rahatsız ettiğini bize anlatın." with only two buttons under it: "Ask for an appointment" / "Randevu isteyin" and WhatsApp. No text between them. It repeats at the bottom of Treatments, About, Blog, every post and the Hindi and Urdu page.
6. Footer: name, "General dentist, Şişli, Istanbul", languages, WhatsApp number, a small link to the Hindi and Urdu page, and the privacy notice.

**Treatments page:** the same 12 boxes, but each also shows "Come in when ...".
**Blog post:** question as the headline, author and date, short answer in larger type, full answer, a note that it is general information, sources and three more questions at the side.
**Hindi and Urdu page:** linked only from the footer. A Hindi block and an Urdu block side by side, then four questions.

## 5. Appointment form
Netlify Forms, one form per language (`enquiry-en`, `enquiry-tr`), with a honeypot field. Fields: problem (radio buttons, required), name (required), phone (required), preferred language, suitable times (optional), message (optional), consent checkbox (required, linked to the privacy notice). It goes to the thank-you page. Turn on form detection in Netlify before the first deploy.

## 6. Search setup
- A unique title and description for each page (section 7), canonical link, hreflang en / tr / x-default, Open Graph tags, a 1200x630 share image, sitemap.xml with language alternates, and robots.txt.
- JSON-LD: Person on every page (jobTitle Dentist, knowsLanguage en, hi, ur, tr, alumniOf Ramaiah University of Applied Sciences, workLocation Şişli, alternateName "Taha Siddikui"), WebSite on Home, ProfilePage on About, FAQPage on the Hindi and Urdu page, BlogPosting and BreadcrumbList on posts.
- Say "dentist", never "doctor" as a profession, and "Indian-trained".
- Turkish health advertising rules apply: no discounts, patient photos, testimonials or "best" claims.

## 7. All wording
### Titles and descriptions
- `/` Indian-Trained Dentist in Istanbul | Dr Taha Sıddıkuı / General dentist in Şişli, Istanbul, trained in India. Appointments in English, Hindi, Urdu and Turkish. Read about treatments or send an enquiry.
- `/tr/` Şişli Diş Hekimi Dr Taha Sıddıkuı | İstanbul / Şişli, İstanbul'da genel diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe randevu. Tedaviler hakkında bilgi alın veya talep gönderin.
- `/general-dentistry/` General Dentistry in Şişli, Istanbul | Dr Taha Sıddıkuı / Root canals, fillings, cleaning, implants, veneers, whitening, braces and Invisalign, explained simply by an English, Hindi and Urdu speaking dentist.
- `/tr/genel-dis-hekimligi/` Genel Diş Hekimliği, Şişli | Dr Taha Sıddıkuı / Kanal tedavisi, dolgu, diş taşı temizliği, implant, lamine, beyazlatma, diş teli ve Invisalign hakkında sade bilgiler.
- `/about/` About Dr Taha Sıddıkuı, Dentist in Istanbul / Dentist trained in Bengaluru, India, with a fellowship in implantology. Based in Istanbul and speaks English, Hindi, Urdu and Turkish.
- `/tr/hakkimda/` Dr Taha Sıddıkuı Hakkında | Diş Hekimi, İstanbul / Bengaluru, Hindistan'da eğitim almış, implantoloji fellowship programına katılmış diş hekimi. İngilizce, Hintçe, Urduca ve Türkçe konuşur.
- `/hindi-urdu-speaking-dentist-istanbul/` Hindi & Urdu Speaking Dentist in Istanbul | Dr Taha / Looking for an Indian dentist or a Hindi or Urdu speaking dentist in Istanbul? Dr Taha Sıddıkuı trained in India and sees patients in Şişli.
- `/tr/hintce-urduca-konusan-dis-hekimi-istanbul/` Hintçe ve Urduca Konuşan Diş Hekimi, İstanbul / İstanbul'da Hintçe veya Urduca konuşan diş hekimi mi arıyorsunuz? Dr Taha Sıddıkuı Hindistan'da eğitim aldı ve Şişli'de hasta görüyor.
- `/blog/` Dental Questions Answered | Dr Taha Sıddıkuı / Short, clear answers to the dental questions patients really ask, from toothache that vanishes to whether cleaning loosens teeth.
- `/tr/blog/` Diş Sağlığı Soruları ve Cevapları | Dr Taha Sıddıkuı / Kendiliğinden geçen diş ağrısından temizliğin dişleri sallayıp sallamadığına, hastaların gerçekten sorduğu sorulara kısa cevaplar.
- `/appointment/` Dentist Appointment in Şişli, Istanbul | Dr Taha Sıddıkuı / Ask for a dental appointment in Şişli, Istanbul, in English, Hindi, Urdu or Turkish.
- `/tr/randevu/` Randevu Talebi, Şişli | Dr Taha Sıddıkuı / Şişli, İstanbul'da İngilizce, Hintçe, Urduca veya Türkçe diş hekimi randevusu isteyin.
- `/privacy/` Privacy Notice | Dr Taha Sıddıkuı / How enquiries sent through this website are handled.
- `/tr/gizlilik/` KVKK Aydınlatma Metni | Dr Taha Sıddıkuı / Bu site üzerinden gönderilen taleplerin nasıl işlendiği.
- `/thank-you/` Request sent | Dr Taha Sıddıkuı
- `/tr/tesekkurler/` Talep gönderildi | Dr Taha Sıddıkuı
- `/blog/toothache-went-away/` My toothache went away on its own. Am I fine? | Dr Taha / A tooth that suddenly stops hurting is not always good news. Here is why, and what to do.
- `/tr/blog/dis-agrisi-kendiliginden-gecti/` Diş ağrım kendiliğinden geçti. Sorun bitti mi? | Dr Taha / Aniden susan bir diş her zaman iyi haber değildir. Nedenini ve ne yapmanız gerektiğini okuyun.
- `/blog/does-teeth-cleaning-loosen-teeth/` Does teeth cleaning make your teeth loose? | Dr Taha / Almost every family has someone who says so. What is really happening after a scaling.
- `/tr/blog/dis-tasi-temizligi-disleri-sallar-mi/` Diş taşı temizliği dişleri sallar mı? | Dr Taha / Hemen her ailede bunu söyleyen biri vardır. Temizlikten sonra gerçekte ne oluyor?
- `/blog/does-a-root-canal-hurt/` Does a root canal hurt as much as people say? | Dr Taha / The pain in the stories usually belongs to the infection, not the treatment.
- `/tr/blog/kanal-tedavisi-acitir-mi/` Kanal tedavisi söylendiği kadar acıtır mı? | Dr Taha / Anlatılan ağrı çoğu zaman tedaviye değil, enfeksiyona aittir.
- `/blog/knocked-out-tooth-what-to-do/` My tooth got knocked out. What do I do right now? | Dr Taha / The next few minutes matter. Read this before you need it.
- `/tr/blog/yerinden-cikan-dis-ne-yapmali/` Dişim yerinden çıktı. Şu an ne yapmalıyım? | Dr Taha / Önümüzdeki birkaç dakika önemli. İhtiyacınız olmadan önce okuyun.
- `/blog/what-tea-does-to-your-teeth/` I drink five teas a day. What is it doing to my teeth? | Dr Taha / Chai or çay, the tea itself is not the main problem.
- `/tr/blog/cay-dislere-ne-yapar/` Günde beş bardak çay içiyorum. Dişlerime ne oluyor? | Dr Taha / Çayın kendisi asıl sorun değil.
- `/blog/gums-bleed-when-brushing/` My gums bleed when I brush. Should I stop brushing there? | Dr Taha / Stopping feels sensible. It usually makes things worse.
- `/tr/blog/fircalarken-dis-eti-kanamasi/` Fırçalarken diş etim kanıyor. Orayı fırçalamayı bırakmalı mıyım? / Bırakmak mantıklı gelir. Genellikle durumu kötüleştirir.
- `/blog/do-wisdom-teeth-need-to-come-out/` Do my wisdom teeth really have to come out? | Dr Taha / Having them is not a reason to remove them.
- `/tr/blog/yirmilik-dis-cekilmeli-mi/` Yirmilik dişlerimi gerçekten çektirmem gerekiyor mu? | Dr Taha / Var olmaları, çekilmeleri için bir neden değildir.
- `/blog/does-whitening-ruin-teeth/` Will whitening ruin my teeth? | Dr Taha / What is normal, what is not, and why charcoal is not a shortcut.
- `/tr/blog/dis-beyazlatma-zararli-mi/` Diş beyazlatma dişlerime zarar verir mi? | Dr Taha / Ne normal, ne değil ve kömür neden kestirme yol değil.

### Home, English
```text
[H1] One stop for all your dental problems
From check-ups and fillings to root canals, implants and braces, your care is planned in one place in Şişli, Istanbul.
[button] See treatments
[H2] Waiting until you go back home?
A small cavity can become a root canal while you wait for your next trip. Get it checked now, while treatment may still be simple.
[button] Ask for an appointment
[H2] Dr Taha Sıddıkuı
I'm a dentist in Istanbul, with an emphasis on careful diagnosis and clear treatment planning. Each first visit begins with a thorough examination, followed by a discussion of the options suited to your needs. Consultations are available in English, Hindi, Urdu and Turkish.
More about me
[H2] Treatments
Tap a treatment to read about it.
(12 treatment boxes, listed below)
[H2] Questions patients ask
All questions
My toothache went away on its own. Am I fine?
Does teeth cleaning make your teeth loose?
Does a root canal hurt as much as people say?
My tooth got knocked out. What do I do right now?
```

### Home, Turkish
```text
[H1] Tüm diş sorunlarınız için tek adres
Muayene ve dolgudan kanal tedavisi, implant ve diş teline kadar tedaviniz İstanbul, Şişli'de tek bir yerde planlanır.
[button] Tedavileri görün
[H2] Memlekete dönmeyi mi bekliyorsunuz?
Küçük bir çürük, bir sonraki yolculuğunuzu beklerken kanal tedavisi gerektirebilir. Tedavi henüz basit olabilecekken şimdi kontrol ettirin.
[button] Randevu isteyin
[H2] Dr Taha Sıddıkuı
İstanbul'da diş hekimiyim; özenli tanıya ve anlaşılır tedavi planlamasına önem veriyorum. İlk randevu kapsamlı bir muayeneyle başlar, ardından ihtiyaçlarınıza uygun seçenekler birlikte değerlendirilir. Görüşmeler Türkçe, İngilizce, Hintçe ve Urduca yapılabilir.
Hakkımda daha fazlası
[H2] Tedaviler
Okumak için bir tedaviye dokunun.
(12 treatment boxes, listed below)
[H2] Hastaların sorduğu sorular
Tüm sorular
Diş ağrım kendiliğinden geçti. Sorun bitti mi?
Diş taşı temizliği dişleri sallar mı?
Kanal tedavisi söylendiği kadar acıtır mı?
Dişim yerinden çıktı. Şu an ne yapmalıyım?
```

### Appointment, English
```text
[H1] What is bothering you?
This is a request, not a confirmed booking. We will reply with possible times in Şişli.
Choose the closest one
[option] My tooth hurts
[option] My gums bleed or swell
[option] Something broke
[option] I'm missing a tooth
[option] I want a check-up or cleaning
[option] I want straighter or whiter teeth
[option] Something else
Your name
Phone or WhatsApp, with country code
Language you prefer
[select option] English
[select option] हिन्दी
[select option] اردو
[select option] Türkçe
Days or times that suit you (optional)
Anything else (optional)
I have read the privacy notice and give my explicit consent to my details, including health information, being used to answer this enquiry and stored outside Türkiye.
[button] Send request
[H2] WhatsApp
+90 546 908 54 74
[H2] Where
Şişli, Istanbul. We will send the exact address once a time is agreed.
[H2] If it is an emergency
Do not wait for a reply. With spreading swelling, trouble breathing or swallowing, or bleeding that will not stop, call 112 or go to an emergency department.
```

### Appointment, Turkish
```text
[H1] Sizi ne rahatsız ediyor?
Bu bir taleptir, kesinleşmiş randevu değildir. Şişli'deki uygun saatlerle size dönüş yapacağız.
En yakın olanı seçin
[option] Dişim ağrıyor
[option] Diş etim kanıyor veya şişiyor
[option] Bir şey kırıldı
[option] Dişim eksik
[option] Muayene veya temizlik istiyorum
[option] Daha düzgün veya beyaz diş istiyorum
[option] Başka bir şey
Adınız
Telefon veya WhatsApp, ülke koduyla
Tercih ettiğiniz dil
[select option] Türkçe
[select option] اردو
[select option] हिन्दी
[select option] English
Size uygun gün veya saatler (isteğe bağlı)
Eklemek istedikleriniz (isteğe bağlı)
Aydınlatma metnini okudum; sağlık verilerim dahil bilgilerimin bu talebi yanıtlamak için işlenmesine ve yurt dışında saklanmasına açık rıza veriyorum.
[button] Talebi gönder
[H2] WhatsApp
+90 546 908 54 74
[H2] Yer
Şişli, İstanbul. Saati kararlaştırınca tam adresi göndereceğiz.
[H2] Acil durumda
Yanıt beklemeyin. Yayılan şişlik, nefes alma veya yutma güçlüğü ya da durmayan kanama varsa 112'yi arayın veya acil servise gidin.
```

### About, English
```text
[H1] About Dr Taha Sıddıkuı
I'm a general dentist based in Istanbul. I see patients in Şişli, and I speak English, Hindi, Urdu and Turkish.
I studied dentistry in India, at Ramaiah University of Applied Sciences in Bengaluru, and completed my internship there in 2025. Working in a teaching hospital meant seeing a bit of everything: root canals, fillings, gum treatment, minor surgery, dentures and children's dentistry.
After that I did a fellowship in implantology, also in India. It changed how I plan treatment. I learned to look at the whole mouth and the whole person before deciding what to do with one tooth.
I have also worked on research into cleft palate surgery, looking at how children's speech turns out after repair. It taught me to ask what the evidence really says, and to say so when the answer is not clear.
Then I moved to Istanbul, and learned what it is like to explain a problem in a language you are still learning. Describing pain is hard enough in your own language. If English, Hindi, Urdu or Turkish is easier for you, use it.
When you come in, I will show you what I see, tell you your options, including leaving things alone, and give you time to decide.
Work
General dentistry
Where
Şişli, Istanbul
Languages
English, Hindi, Urdu, Turkish
Degree
Bachelor of Dental Surgery (BDS), Bengaluru, India
Further training
Fellowship in implantology, India
```

### About, Turkish
```text
[H1] Dr Taha Sıddıkuı hakkında
İstanbul'da yaşayan bir genel diş hekimiyim. Hastalarımı Şişli'de görüyorum; İngilizce, Hintçe, Urduca ve Türkçe konuşuyorum.
Diş hekimliğini Hindistan'da, Bengaluru'daki Ramaiah Uygulamalı Bilimler Üniversitesi'nde okudum ve stajımı 2025'te orada tamamladım. Eğitim hastanesinde çalışmak her şeyden biraz görmek demekti: kanal tedavisi, dolgu, diş eti tedavisi, küçük cerrahi işlemler, protez ve çocuk diş hekimliği.
Ardından yine Hindistan'da implantoloji alanında bir fellowship programına katıldım. Tedavi planlama şeklimi değiştirdi. Tek bir diş için karar vermeden önce ağzın tamamına ve kişinin bütününe bakmayı öğrendim.
Yarık damak cerrahisi üzerine, onarımdan sonra çocukların konuşmasının nasıl geliştiğini inceleyen bir araştırmada da çalıştım. Bu bana kanıtların gerçekte ne söylediğini sormayı ve cevap net değilse bunu açıkça söylemeyi öğretti.
Sonra İstanbul'a taşındım ve hâlâ öğrenmekte olduğunuz bir dilde derdinizi anlatmanın nasıl bir şey olduğunu gördüm. Ağrıyı anlatmak kendi dilinizde bile zor. İngilizce, Hintçe, Urduca veya Türkçe, hangisi kolayınıza geliyorsa onu konuşun.
Geldiğinizde ne gördüğümü gösterir, hiçbir şey yapmamak da dahil seçeneklerinizi anlatır ve karar vermeniz için size zaman tanırım.
Çalışma alanı
Genel diş hekimliği
Yer
Şişli, İstanbul
Diller
İngilizce, Hintçe, Urduca, Türkçe
Eğitim
Diş hekimliği lisansı (BDS), Bengaluru, Hindistan
Ek eğitim
İmplantoloji fellowship programı, Hindistan
```

### Hindi and Urdu page, English
```text
[H1] Hindi and Urdu speaking dentist in Istanbul
If you are from India or Pakistan and living, studying or staying in Istanbul, you can explain your problem in the language you think in. I trained in India and see patients in Şişli.
[H2] हिन्दी बोलने वाले डेंटिस्ट, इस्तांबुल
नमस्ते, मैं डॉ. ताहा हूँ। मैंने भारत के बेंगलुरु में डेंटिस्ट्री की पढ़ाई की है और अब इस्तांबुल के शिशली इलाके में मरीज़ देखता हूँ।
दाँत में दर्द हो, मसूड़ों से खून आता हो या बस चेक-अप कराना हो, आप अपनी बात हिन्दी में बता सकते हैं। मैं जाँच और इलाज के विकल्प भी हिन्दी में समझाऊँगा।
[H2] استنبول میں اردو بولنے والے ڈینٹسٹ
السلام علیکم، میں ڈاکٹر طہٰ ہوں۔ میں نے بھارت کے شہر بنگلورو سے ڈینٹسٹری کی تعلیم حاصل کی ہے اور اب استنبول کے علاقے شیشلی میں مریض دیکھتا ہوں۔
دانت میں درد ہو، مسوڑھوں سے خون آتا ہو یا صرف معائنہ کروانا ہو، آپ اپنی بات اردو میں بتا سکتے ہیں۔ میں معائنہ اور علاج کے راستے بھی اردو میں سمجھاؤں گا۔
[H2] Is there an Indian-trained dentist in Istanbul?
Yes. I studied dentistry in Bengaluru, India, and did a fellowship in implantology there. I now see patients in Şişli, on the European side of Istanbul.
[H2] Can I have the whole appointment in Hindi or Urdu?
Yes. I can take your history, explain the examination and go through your options in Hindi, Urdu, English or Turkish.
[H2] I am a student or new in Istanbul. What should I bring?
Bring your ID or passport, a list of your medicines and allergies, and any X-rays or dental records you have, even photos on your phone.
[H2] Are you a medical doctor?
No, I am a dentist. I can help with teeth, gums and mouth problems. For anything else, please see a physician.
```

### Hindi and Urdu page, Turkish
```text
[H1] İstanbul'da Hintçe ve Urduca konuşan diş hekimi
Hindistan veya Pakistan'dansanız ve İstanbul'da yaşıyor, okuyor ya da kalıyorsanız, sorununuzu düşündüğünüz dilde anlatabilirsiniz. Hindistan'da eğitim aldım ve Şişli'de hasta görüyorum.
[H2] हिन्दी बोलने वाले डेंटिस्ट, इस्तांबुल
नमस्ते, मैं डॉ. ताहा हूँ। मैंने भारत के बेंगलुरु में डेंटिस्ट्री की पढ़ाई की है और अब इस्तांबुल के शिशली इलाके में मरीज़ देखता हूँ।
दाँत में दर्द हो, मसूड़ों से खून आता हो या बस चेक-अप कराना हो, आप अपनी बात हिन्दी में बता सकते हैं। मैं जाँच और इलाज के विकल्प भी हिन्दी में समझाऊँगा।
[H2] استنبول میں اردو بولنے والے ڈینٹسٹ
السلام علیکم، میں ڈاکٹر طہٰ ہوں۔ میں نے بھارت کے شہر بنگلورو سے ڈینٹسٹری کی تعلیم حاصل کی ہے اور اب استنبول کے علاقے شیشلی میں مریض دیکھتا ہوں۔
دانت میں درد ہو، مسوڑھوں سے خون آتا ہو یا صرف معائنہ کروانا ہو، آپ اپنی بات اردو میں بتا سکتے ہیں۔ میں معائنہ اور علاج کے راستے بھی اردو میں سمجھاؤں گا۔
[H2] İstanbul'da Hindistan'da eğitim almış bir diş hekimi var mı?
Evet. Diş hekimliğini Hindistan'ın Bengaluru şehrinde okudum ve orada implantoloji fellowship programına katıldım. Şimdi İstanbul'un Avrupa yakasında, Şişli'de hasta görüyorum.
[H2] Randevunun tamamı Hintçe veya Urduca olabilir mi?
Evet. Öykünüzü almayı, muayeneyi açıklamayı ve seçenekleri anlatmayı Hintçe, Urduca, İngilizce veya Türkçe yapabilirim.
[H2] Öğrenciyim ya da İstanbul'da yeniyim. Yanımda ne getirmeliyim?
Kimlik veya pasaportunuzu, ilaç ve alerji listenizi ve varsa röntgen ya da diş kayıtlarınızı getirin; telefonunuzdaki fotoğraflar da olur.
[H2] Tıp doktoru musunuz?
Hayır, diş hekimiyim. Diş, diş eti ve ağız sorunlarında yardımcı olabilirim. Diğer konular için lütfen bir tıp doktoruna başvurun.
```

### Thank you, English
```text
[H1] Thank you, your request was sent
We will contact you on the number you gave.
Read the questions patients ask
```

### Thank you, Turkish
```text
[H1] Teşekkürler, talebiniz gönderildi
Verdiğiniz numaradan size ulaşacağız.
Hastaların sorduğu soruları okuyun
```

### Treatments, English
Home uses only the first paragraph of each box.
```text
[H1] General dentistry in Şişli, Istanbul
Every treatment starts with an examination. What suits you depends on what we find, so use this page as a guide, not a diagnosis.
[H3] Check-ups
I check your teeth, gums, bite and any old dental work, and take X-rays only if they are needed. You leave knowing what needs doing now, what can wait, and what is fine as it is.
Come in when you have not seen a dentist for a year or more, or something feels different.
[H3] Cleaning and gum care
Tartar sticks to teeth near the gum line and keeps the gums irritated. Scaling lifts it off, and polishing smooths the surface and removes many tea, coffee and tobacco stains.
Come in when your gums bleed, your breath bothers you, or you can feel rough build-up.
[H3] Fillings
The decayed part is removed and the tooth is rebuilt in a material matched to its colour. Small cavities often do not hurt, so finding them early usually means a smaller filling.
Come in when you see a dark spot, food keeps catching, or sweet things sting.
[H3] Root canal treatment
When decay or a crack reaches the nerve, the inside of the tooth is cleaned, shaped and sealed under local anaesthetic. The tooth then needs a filling or a crown to protect it.
Come in when a tooth throbs, wakes you at night, or aches long after hot or cold.
[H3] Extractions and wisdom teeth
Removing a tooth is a last step, and I will explain the alternatives first. The area is numbed, and you go home with written aftercare. Difficult wisdom teeth may need a referral to an oral surgeon.
Come in when a tooth is badly broken, or the gum behind your last tooth keeps swelling.
[H3] Crowns and bridges
A crown covers and protects a tooth that has lost a lot of its structure. A bridge fills a gap by using the teeth on either side for support.
Come in when a tooth is cracked or heavily filled, or you have a gap you want closed.
[H3] Dental implants
An implant is a small titanium post placed in the jaw bone to hold a new tooth. It is not right for everyone, so we first look at your bone, gums, general health and whether you smoke.
Come in when you have lost a tooth and want to understand all your options.
[H3] Dentures
Partial dentures fill the gaps between your own teeth. Full dentures replace a whole row. Both need a few fitting visits, and small adjustments afterwards are normal.
Come in when chewing has become difficult, or an old denture is loose or sore.
[H3] Orthodontics and braces
Braces use small brackets and a wire to move teeth gradually. Treatment often takes many months, and you wear a retainer afterwards so the teeth do not drift back. Complex bites are referred to a specialist orthodontist.
Come in when teeth are crowded, stick out, have gaps, or do not meet well when you bite.
[H3] Invisalign clear aligners
Invisalign is a brand of clear aligner. A series of trays moves the teeth in small steps. You take them out to eat and brush, but they only work if you wear them for most of the day. Some bites are better treated with braces.
Come in when you want straighter teeth and would rather not have fixed braces.
[H3] Veneers
A veneer is a thin layer, usually porcelain, bonded to the front of a tooth. Some enamel often has to be removed, which cannot be undone, and veneers may need replacing in time. We look at whitening, bonding or straightening first.
Come in when chips, worn edges, shape or deep stains on front teeth bother you.
[H3] Teeth whitening (bleaching)
A peroxide gel lightens the colour of natural teeth. It does not change fillings, crowns or veneers, so we plan for those first. Short-lived sensitivity is common.
Come in when stains stay after a cleaning and the colour bothers you.
```

### Treatments, Turkish
Home uses only the first paragraph of each box.
```text
[H1] Şişli, İstanbul'da genel diş hekimliği
Her tedavi muayeneyle başlar. Size neyin uygun olduğu bulgulara bağlıdır; bu sayfa bir tanı değil, yol göstericidir.
[H3] Muayene
Dişlerinizi, diş etlerinizi, kapanışınızı ve eski tedavilerinizi kontrol ederim; röntgen yalnızca gerekirse çekilir. Neyin şimdi yapılması gerektiğini, neyin bekleyebileceğini ve neyin sorunsuz olduğunu bilerek ayrılırsınız.
Şu durumda gelin: bir yıldır diş hekimine gitmediyseniz ya da bir şeyler farklı geliyorsa.
[H3] Diş taşı temizliği ve diş eti bakımı
Diş taşı, diş eti kenarına yapışır ve diş etini sürekli tahriş eder. Temizlik bu taşları kaldırır; cila yüzeyi pürüzsüzleştirir ve çay, kahve, sigara lekelerinin çoğunu giderir.
Şu durumda gelin: diş etleriniz kanıyorsa, ağız kokusu sizi rahatsız ediyorsa ya da pürüzlü bir birikim hissediyorsanız.
[H3] Dolgu
Çürük kısım temizlenir ve diş, rengine uygun bir malzemeyle yeniden şekillendirilir. Küçük çürükler çoğu zaman ağrımaz; erken fark edilmesi genellikle daha küçük bir dolgu demektir.
Şu durumda gelin: koyu bir nokta görüyorsanız, yemek takılıyorsa ya da tatlı yerken sızlıyorsa.
[H3] Kanal tedavisi
Çürük veya çatlak sinire ulaştığında, dişin içi lokal anestezi altında temizlenir, şekillendirilir ve kapatılır. Ardından dişi korumak için dolgu veya kron gerekir.
Şu durumda gelin: diş zonkluyorsa, gece uyandırıyorsa ya da sıcak-soğuktan sonra uzun süre ağrıyorsa.
[H3] Diş çekimi ve yirmilik dişler
Diş çekimi son adımdır; önce diğer seçenekleri anlatırım. Bölge uyuşturulur ve eve yazılı bakım önerileriyle gidersiniz. Zor yirmilik dişlerde çene cerrahına yönlendirme gerekebilir.
Şu durumda gelin: diş ileri derecede kırıksa ya da en arka dişin çevresi sürekli şişiyorsa.
[H3] Kron ve köprü
Kron, yapısının büyük kısmını kaybetmiş bir dişi kaplar ve korur. Köprü, yandaki dişlerden destek alarak boşluğu kapatır.
Şu durumda gelin: diş çatlaksa, büyük dolguluysa ya da kapatmak istediğiniz bir boşluk varsa.
[H3] Diş implantı
İmplant, yeni dişi taşımak için çene kemiğine yerleştirilen küçük bir titanyum vidadır. Herkese uygun değildir; önce kemik, diş eti, genel sağlık ve sigara kullanımı değerlendirilir.
Şu durumda gelin: bir dişinizi kaybettiyseniz ve tüm seçenekleri öğrenmek istiyorsanız.
[H3] Protez
Bölümlü protezler kendi dişlerinizin arasındaki boşlukları doldurur. Tam protezler bütün bir sıranın yerini alır. Her ikisi de birkaç prova gerektirir; sonrasında küçük düzeltmeler normaldir.
Şu durumda gelin: çiğnemek zorlaştıysa ya da eski proteziniz oynuyor veya vuruyorsa.
[H3] Ortodonti ve diş teli
Diş telleri, küçük braketler ve bir tel yardımıyla dişleri yavaş yavaş hareket ettirir. Tedavi genellikle aylar sürer; dişlerin geri kaymaması için sonrasında pekiştirme apareyi kullanılır. Karmaşık kapanış sorunları ortodonti uzmanına yönlendirilir.
Şu durumda gelin: dişler çapraşık, önde veya aralıklıysa ya da ısırırken iyi kapanmıyorsa.
[H3] Invisalign şeffaf plak
Invisalign bir şeffaf plak markasıdır. Bir dizi plak dişleri küçük adımlarla hareket ettirir. Yemekte ve fırçalarken çıkarılır, ancak günün büyük bölümünde takılmazsa işe yaramaz. Bazı vakalarda tel tedavisi daha uygundur.
Şu durumda gelin: daha düzgün dişler istiyor ama sabit tel tercih etmiyorsanız.
[H3] Lamine (yaprak porselen)
Lamine, dişin ön yüzüne yapıştırılan, genellikle porselen ince bir tabakadır. Çoğu zaman bir miktar mine kaldırılır; bu geri alınamaz ve laminelerin zamanla yenilenmesi gerekebilir. Önce beyazlatma, bonding veya diş düzeltme seçeneklerine bakarız.
Şu durumda gelin: ön dişlerdeki kırık, aşınma, şekil veya derin lekeler sizi rahatsız ediyorsa.
[H3] Diş beyazlatma (bleaching)
Peroksit içeren bir jel doğal dişlerin rengini açar. Dolgu, kron ve laminelerin rengini değiştirmez; bu yüzden önce onları planlarız. Kısa süreli hassasiyet sık görülür.
Şu durumda gelin: temizlikten sonra da lekeler kalıyorsa ve renk sizi rahatsız ediyorsa.
```

### Blog list, en
```text
[H1] Questions patients ask, answered
The short answer first, then the reasons.
My toothache went away on its own. Am I fine? A tooth that suddenly stops hurting is not always good news. Here is why, and what to do.
Does teeth cleaning make your teeth loose? Almost every family has someone who says so. What is really happening after a scaling.
Does a root canal hurt as much as people say? The pain in the stories usually belongs to the infection, not the treatment.
My tooth got knocked out. What do I do right now? The next few minutes matter. Read this before you need it.
I drink five teas a day. What is it doing to my teeth? Chai or çay, the tea itself is not the main problem.
My gums bleed when I brush. Should I stop brushing there? Stopping feels sensible. It usually makes things worse.
Do my wisdom teeth really have to come out? Having them is not a reason to remove them.
Will whitening ruin my teeth? What is normal, what is not, and why charcoal is not a shortcut.
```

### Blog list, tr
```text
[H1] Hastaların sorduğu sorular ve cevapları
Önce kısa cevap, sonra nedenleri.
Diş ağrım kendiliğinden geçti. Sorun bitti mi? Aniden susan bir diş her zaman iyi haber değildir. Nedenini ve ne yapmanız gerektiğini okuyun.
Diş taşı temizliği dişleri sallar mı? Hemen her ailede bunu söyleyen biri vardır. Temizlikten sonra gerçekte ne oluyor?
Kanal tedavisi söylendiği kadar acıtır mı? Anlatılan ağrı çoğu zaman tedaviye değil, enfeksiyona aittir.
Dişim yerinden çıktı. Şu an ne yapmalıyım? Önümüzdeki birkaç dakika önemli. İhtiyacınız olmadan önce okuyun.
Günde beş bardak çay içiyorum. Dişlerime ne oluyor? Çayın kendisi asıl sorun değil.
Fırçalarken diş etim kanıyor. Orayı fırçalamayı bırakmalı mıyım? Bırakmak mantıklı gelir. Genellikle durumu kötüleştirir.
Yirmilik dişlerimi gerçekten çektirmem gerekiyor mu? Var olmaları, çekilmeleri için bir neden değildir.
Diş beyazlatma dişlerime zarar verir mi? Ne normal, ne değil ve kömür neden kestirme yol değil.
```

### WhatsApp greetings
- English: Hello Dr Taha, I would like to ask about an appointment.
- Turkish: Merhaba Dr Taha, randevu hakkında bilgi almak istiyorum.

### Privacy notice, en
```text
## Who is responsible
Dr Taha Sıddıkuı, Istanbul, is the data controller for enquiries sent through this website. Contact: WhatsApp +90 546 908 54 74.
## What is collected
Your name, phone number, preferred language and time, the type of problem you choose, and anything you write in the message. The type of problem is health information, so the form asks for your explicit consent. Please do not send ID numbers, X-rays or detailed medical records through the form.
## Why
Only to answer your enquiry and arrange an appointment. It is not used for advertising.
## Where it goes
The form is handled by Netlify, the company that hosts this website, and is stored on its servers outside Türkiye. If you prefer not to use it, you can ask for an appointment by phone. WhatsApp messages are covered by WhatsApp's own terms. Fonts on this site load from Google, which receives your IP address when they do.
## How long
Only as long as needed to deal with your enquiry. You can ask for it to be deleted at any time.
## Your rights
Under Article 11 of the Turkish Personal Data Protection Law (KVKK, No. 6698) you can ask what is held about you, have it corrected or deleted, withdraw your consent, and object to its use. You can also complain to the Personal Data Protection Authority.
```

### Privacy notice, tr
```text
## Veri sorumlusu
Bu web sitesi üzerinden gönderilen talepler için veri sorumlusu Dr Taha Sıddıkuı, İstanbul'dur. İletişim: WhatsApp +90 546 908 54 74.
## Hangi veriler toplanır
Adınız, telefon numaranız, tercih ettiğiniz dil ve zaman, seçtiğiniz sorun türü ve mesajınıza yazdıklarınız. Sorun türü sağlık verisidir; bu nedenle form açık rızanızı ister. Lütfen formdan kimlik numarası, röntgen veya ayrıntılı sağlık kaydı göndermeyin.
## Amaç
Yalnızca talebinizi yanıtlamak ve randevu ayarlamak. Reklam amacıyla kullanılmaz.
## Veriler nereye gider
Form, bu siteyi barındıran Netlify tarafından işlenir ve Türkiye dışındaki sunucularda saklanır. Kullanmak istemezseniz telefonla randevu isteyebilirsiniz. WhatsApp mesajları WhatsApp'ın kendi koşullarına tabidir. Sitedeki yazı tipleri Google'dan yüklenir ve bu sırada IP adresiniz Google'a iletilir.
## Saklama süresi
Yalnızca talebinizle ilgilenmek için gereken süre boyunca. Dilediğiniz zaman silinmesini isteyebilirsiniz.
## Haklarınız
6698 sayılı KVKK'nın 11. maddesi kapsamında hakkınızda hangi verilerin tutulduğunu öğrenebilir, düzeltilmesini veya silinmesini isteyebilir, rızanızı geri çekebilir ve kullanımına itiraz edebilirsiniz. Kişisel Verileri Koruma Kurumu'na şikâyette de bulunabilirsiniz.
```

### Blog posts
In the text below, `>` is the short answer, `##` a subheading and `-` a list item. All are dated 8 December 2026.

#### My toothache went away on its own. Am I fine?
```text
> Maybe not. If it was a strong, throbbing ache, the nerve may have died, and the infection can still be there.
## Why the pain can stop
The soft centre of a tooth holds its nerve. When decay reaches it, it swells inside a hard shell, and that hurts a lot. If the nerve then dies, the alarm goes quiet. The cause has not gone anywhere.
An abscess can also burst by itself. You may notice a bad taste and then relief. The pressure has gone, but the source of the infection still needs treatment.
## When it may be nothing serious
A quick zing from cold water, or soreness after something hard, can settle. If it comes back, get it looked at.
## What different pains can mean
- A short sting with cold or sweet things often points to a small cavity, a worn area or an exposed root.
- Pain that lingers after something hot or cold has gone suggests the nerve is inflamed.
- Throbbing that keeps you awake, or a tooth that feels taller than the others, can mean infection around the root.
- Pain only when you bite may be a crack, a high filling or an inflamed ligament.
- A dull ache across several upper teeth with a blocked nose can come from the sinuses.
These are clues, not a diagnosis. Two different problems can feel exactly the same, which is why the tooth has to be examined.
## What happens if you leave it
A dead nerve cannot fight bacteria, so infection can settle at the tip of the root. It may stay silent for months or years while it affects the bone around it. Then it flares, often when you are tired, ill or travelling. Treating it early gives more choices. A tooth that needed a filling or a root canal may later be too broken down to save.
## What the dentist will do
I would ask when it started, what set it off and how long it lasted. Then I check the tooth and gum, tap gently, test how it reacts to cold, and take an X-ray if it will help. Depending on what we find, the answer may be a filling, a root canal, an extraction, or nothing except watching it.
## Until you are seen
Keep brushing the area gently and chew on the other side. A pain reliever you normally take safely can help for a short time if you follow the leaflet. Ask a pharmacist or doctor first if you are pregnant, have other conditions or take other medicines. Never put aspirin on the gum, because it burns the tissue. Clove oil can numb the area briefly, but it can also irritate the gum and it treats nothing.
## What to do
- Book a check-up even if it feels fine now.
- Tell the dentist which tooth it was and what set it off.
- Do not take leftover antibiotics. They do not remove the cause inside the tooth.
## Go to emergency care now
If your face, neck or eye area is swelling, or you have trouble breathing, swallowing or opening your mouth, go to an emergency department or call 112.
```

#### Diş ağrım kendiliğinden geçti. Sorun bitti mi?
```text
> Bitmemiş olabilir. Güçlü, zonklayan bir ağrıysa sinir ölmüş olabilir ve enfeksiyon hâlâ orada olabilir.
## Ağrı neden durabilir
Dişin yumuşak merkezinde sinir bulunur. Çürük buraya ulaşınca, sert bir kabuğun içinde şişer ve çok ağrır. Sinir ölürse alarm susar. Ama neden ortadan kalkmamıştır.
Apse kendiliğinden de patlayabilir. Kötü bir tat ve ardından rahatlama hissedebilirsiniz. Basınç azalmıştır, ancak enfeksiyonun kaynağının yine de tedavi edilmesi gerekir.
## Ciddi olmayabileceği durumlar
Soğuk suyla gelen kısa bir sızlama ya da sert bir şey ısırdıktan sonraki hassasiyet geçebilir. Tekrarlarsa kontrol ettirin.
## Farklı ağrılar ne anlama gelebilir
- Soğuk veya tatlıyla gelen kısa sızlama çoğu zaman küçük bir çürüğü, aşınmayı ya da açığa çıkmış kökü düşündürür.
- Sıcak veya soğuk geçtikten sonra da süren ağrı, sinirin iltihaplandığını düşündürür.
- Uyutmayan zonklama ya da dişin diğerlerinden uzun gelmesi, kök çevresinde enfeksiyon anlamına gelebilir.
- Yalnızca ısırınca gelen ağrı çatlak, yüksek kalmış dolgu veya iltihaplı bağ dokusu olabilir.
- Burun tıkanıklığıyla birlikte birkaç üst dişte künt ağrı sinüslerden kaynaklanabilir.
Bunlar ipucudur, tanı değildir. İki farklı sorun tamamen aynı hissedilebilir; bu yüzden dişin muayene edilmesi gerekir.
## Bırakırsanız ne olur
Ölü bir sinir bakterilerle savaşamaz; enfeksiyon kök ucuna yerleşebilir. Çevresindeki kemiği etkilerken aylarca, hatta yıllarca sessiz kalabilir. Sonra çoğu zaman yorgun, hasta ya da yolculuktayken alevlenir. Erken tedavi daha fazla seçenek demektir. Dolgu veya kanal tedavisi yetecek bir diş, sonradan kurtarılamayacak kadar harap olabilir.
## Diş hekimi ne yapar
Ağrının ne zaman başladığını, neyin tetiklediğini ve ne kadar sürdüğünü sorarım. Sonra dişi ve diş etini kontrol eder, hafifçe vurur, soğuğa tepkisine bakar ve yararı olacaksa röntgen çekerim. Bulguya göre çözüm dolgu, kanal tedavisi, çekim ya da yalnızca takip olabilir.
## Randevuya kadar
Bölgeyi nazikçe fırçalamaya devam edin ve diğer tarafla çiğneyin. Normalde güvenle kullandığınız bir ağrı kesici, prospektüse uyarak kısa süre yardımcı olabilir. Hamileyseniz, başka hastalığınız varsa veya başka ilaç kullanıyorsanız önce eczacıya ya da hekime danışın. Diş etine asla aspirin koymayın; dokuyu yakar. Karanfil yağı bölgeyi kısa süre uyuşturabilir, ancak diş etini tahriş edebilir ve hiçbir şeyi tedavi etmez.
## Ne yapmalı
- Şu an iyi hissetseniz bile muayene randevusu alın.
- Hangi diş olduğunu ve ağrıyı neyin başlattığını söyleyin.
- Evde kalan antibiyotikleri kullanmayın. Dişin içindeki nedeni ortadan kaldırmazlar.
## Hemen acile gidin
Yüzünüz, boynunuz veya göz çevreniz şişiyorsa ya da nefes almakta, yutmakta veya ağzınızı açmakta zorlanıyorsanız acil servise gidin veya 112'yi arayın.
```
Sources: [HSE: Dental abscess](https://www.hse.ie/conditions/dental-abscess/); [Patient.info: Dental abscess](https://patient.info/health/dental-abscess)

#### Does teeth cleaning make your teeth loose?
```text
> No. Gum disease is what loosens teeth. Cleaning removes the tartar that was hiding it.
## So why do teeth feel different afterwards?
When tartar builds up for years, it fills the spaces between teeth and can act like cement. Take it away and you feel the real gaps again. If gum disease has already damaged the bone, a tooth can feel a little wobbly once that cement is gone.
After a deep cleaning, slight movement can also happen while the gums heal. It should settle as they tighten again.
## What about sensitivity?
Cold may sting for a few days, because areas that were covered are now open. Tell your dentist if it does not fade.
## What is tartar, exactly?
Plaque is a soft film of bacteria that forms on teeth every day. You can brush it off. If it stays, minerals in saliva harden it into tartar, also called calculus. Once it is hard, no toothbrush, toothpaste or home remedy will safely remove it. It collects most behind the lower front teeth and beside the upper back teeth, close to where saliva enters the mouth.
## What happens during a cleaning
An ultrasonic tip vibrates and breaks the tartar away while water cools it. Hand instruments finish the smaller areas, and then the teeth are polished. You will hear a high sound and feel vibration and water. If your gums are sore, they may bleed a little. Tell me if it is uncomfortable, because we can pause or numb the area.
If there are deep pockets under the gum, a normal cleaning is not enough. You may need a deeper cleaning of the roots, often done in more than one visit with local anaesthetic.
## Does it scratch or thin the enamel?
The instrument is made to remove deposits, not tooth. Used correctly, scaling does not strip away your enamel. Metal tools sold online are a different matter. In untrained hands they can scratch teeth and cut gums, so please do not scale your own teeth.
## Looking after your mouth afterwards
- Brush gently the same evening. Do not skip it because the gums are tender.
- Clean between your teeth daily, as this is where tartar comes back first.
- A toothpaste for sensitive teeth can help with cold for a week or two.
- If you smoke, this is a good moment to ask for help stopping. Smoking makes gum disease worse and harder to treat.
Call your dentist if bleeding is heavy, if swelling appears, or if a tooth still feels loose after the gums have healed.
## What happens if you avoid it
Tartar holds bacteria against the gum. Over time the gum and bone can pull back, and that is how teeth become loose for good.
## How often do you need it?
There is no single number. It depends on your gums, how fast you build tartar, smoking and conditions such as diabetes. Ask for an interval that fits you.
```

#### Diş taşı temizliği dişleri sallar mı?
```text
> Hayır. Dişleri sallayan şey diş eti hastalığıdır. Temizlik, bunu gizleyen diş taşını kaldırır.
## Peki dişler sonrasında neden farklı gelir?
Diş taşı yıllarca biriktiğinde dişlerin arasını doldurur ve çimento gibi davranabilir. Kaldırılınca gerçek boşlukları yeniden hissedersiniz. Diş eti hastalığı kemiğe zaten zarar vermişse, o çimento gidince diş biraz oynuyor gibi gelebilir.
Derin temizlikten sonra diş etleri iyileşirken de hafif hareket olabilir. Diş etleri sıkılaştıkça geçmesi beklenir.
## Ya hassasiyet?
Önceden kapalı olan bölgeler açığa çıktığı için soğuk birkaç gün sızlatabilir. Azalmazsa hekiminize söyleyin.
## Diş taşı tam olarak nedir?
Plak, dişlerde her gün oluşan yumuşak bir bakteri tabakasıdır. Fırçalayarak çıkarabilirsiniz. Kalırsa tükürükteki mineraller onu sertleştirir ve diş taşına dönüştürür. Sertleştikten sonra hiçbir fırça, macun ya da ev yöntemi onu güvenle çıkaramaz. En çok alt ön dişlerin arkasında ve üst arka dişlerin yanında, tükürüğün ağza girdiği yerlere yakın birikir.
## Temizlik sırasında ne olur
Ultrasonik bir uç titreşerek diş taşını kırar, su da soğutur. Küçük bölgeler el aletleriyle tamamlanır, ardından dişler cilalanır. Tiz bir ses duyar, titreşim ve su hissedersiniz. Diş etleriniz hassassa biraz kanayabilir. Rahatsız olursanız söyleyin; ara verebilir veya bölgeyi uyuşturabiliriz.
Diş etinin altında derin cepler varsa normal temizlik yetmez. Çoğu zaman lokal anesteziyle ve birden fazla seansta yapılan daha derin bir kök temizliği gerekebilir.
## Mineyi çizer mi, inceltir mi?
Alet, dişi değil birikintiyi kaldırmak için tasarlanmıştır. Doğru kullanıldığında temizlik minenizi sıyırıp almaz. İnternetten satılan metal aletler ise farklıdır. Eğitimsiz ellerde dişi çizebilir ve diş etini kesebilir; lütfen kendi diş taşınızı temizlemeye çalışmayın.
## Sonrasında ağız bakımı
- Aynı akşam nazikçe fırçalayın. Diş etiniz hassas diye atlamayın.
- Her gün diş aralarını temizleyin; diş taşı önce buralarda geri gelir.
- Hassas dişler için üretilmiş bir macun bir iki hafta soğuk hassasiyetine yardımcı olabilir.
- Sigara içiyorsanız bırakmak için destek istemenin tam zamanı. Sigara diş eti hastalığını kötüleştirir ve tedavisini zorlaştırır.
Kanama fazlaysa, şişlik olursa ya da diş etleri iyileştikten sonra diş hâlâ sallanıyorsa hekiminizi arayın.
## Yaptırmazsanız ne olur
Diş taşı bakterileri diş etine yapışık tutar. Zamanla diş eti ve kemik çekilebilir; dişler asıl böyle kalıcı olarak sallanır.
## Ne sıklıkla gerekir?
Tek bir sayı yok. Diş etlerinize, taşın ne kadar hızlı oluştuğuna, sigaraya ve diyabet gibi durumlara bağlıdır. Size uygun aralığı sorun.
```
Sources: [Cleveland Clinic: Scaling and root planing](https://my.clevelandclinic.org/health/treatments/23983-tooth-scaling-and-root-planing); [ADA MouthHealthy: Scaling and root planing](https://ada.org/sitecore/content/ADA-Organization/ADA/MouthHealthy/home/all-topics-a-z/scaling-and-root-planing)

#### Does a root canal hurt as much as people say?
```text
> For most people, no. The area is numbed, and it usually feels closer to having a filling.
## Where the bad reputation comes from
People arrive after nights of throbbing pain and remember the whole week as "the root canal". In most cases that pain came from the infection inside the tooth. The treatment is there to end it.
## What you will feel
A small pinch from the injection, then pressure and vibration, and a tired jaw from keeping your mouth open. A very inflamed tooth can be harder to numb. If you feel pain, raise your hand and we stop and add more anaesthetic.
## Afterwards
Mild soreness for a few days is normal, especially when biting. Call your dentist if pain gets worse, or if swelling appears.
## Why a tooth needs one
Inside every tooth is a soft core of nerves and blood vessels called the pulp. Deep decay, a crack, a knock or repeated dental work can inflame or infect it. When the damage is past the point of healing, the pulp has to be removed. Antibiotics alone do not fix this, because there is no healthy blood supply inside the tooth to carry them to the infection.
## What happens, step by step
- The tooth is examined and X-rayed, and the area is numbed.
- A thin rubber sheet keeps the tooth dry and stops anything falling into your mouth.
- A small opening is made, and the canals are cleaned and disinfected with fine instruments.
- The canals are filled and sealed.
- The tooth is closed with a filling, and often a crown later.
Front teeth usually have one canal and are quicker. Back teeth can have three, four or more. Some teeth are finished in one visit, while others need two or more, especially if there is infection.
## Why the crown matters
A back tooth that has had a root canal has usually lost a lot of structure and can split when you chew. A crown holds it together. People sometimes stop once the pain has gone and never come back for this part. That is one of the common ways a treated tooth is lost.
## Can it fail?
Yes, sometimes. A canal can be hard to reach, new decay can let bacteria back in, or the root can crack. A tooth that becomes sore again may be treated a second time, may need a small operation at the root tip, or may have to come out. Difficult cases are often best handled by an endodontist, a dentist who specialises in root canals.
## If you are nervous
Say so when you book. It helps to agree on a hand signal, take breaks and know what each step is before it happens. Eat beforehand unless you have been told not to, and bring a list of your medicines.
## Is pulling the tooth easier?
It can sound simpler, but it leaves a gap you may want to fill later. If the tooth can be saved, it is worth hearing both options before you choose.
```

#### Kanal tedavisi söylendiği kadar acıtır mı?
```text
> Çoğu kişi için hayır. Bölge uyuşturulur ve genellikle dolgu yaptırmaya benzer.
## Kötü ünü nereden geliyor
İnsanlar günlerce süren zonklamanın ardından gelir ve bütün haftayı "kanal tedavisi" olarak hatırlar. Çoğu durumda o ağrı dişin içindeki enfeksiyondan kaynaklanır. Tedavi onu bitirmek içindir.
## Ne hissedersiniz
İğnede küçük bir batma, sonra basınç ve titreşim, bir de ağzı açık tutmaktan yorulan bir çene. Çok iltihaplı bir dişi uyuşturmak daha zor olabilir. Ağrı hissederseniz elinizi kaldırın; durur ve anesteziyi artırırız.
## Sonrasında
Özellikle ısırırken birkaç gün hafif hassasiyet normaldir. Ağrı artarsa veya şişlik olursa hekiminizi arayın.
## Bir dişe neden gerekir
Her dişin içinde sinir ve damarlardan oluşan, pulpa denen yumuşak bir çekirdek vardır. Derin çürük, çatlak, darbe veya tekrarlanan işlemler onu iltihaplandırabilir ya da enfekte edebilir. Hasar iyileşme noktasını geçtiğinde pulpanın çıkarılması gerekir. Antibiyotik tek başına çözmez, çünkü dişin içinde ilacı enfeksiyona taşıyacak sağlıklı kan dolaşımı yoktur.
## Adım adım ne olur
- Diş muayene edilir, röntgeni çekilir ve bölge uyuşturulur.
- İnce bir lastik örtü dişi kuru tutar ve ağzınıza bir şey düşmesini önler.
- Küçük bir giriş açılır; kanallar ince aletlerle temizlenip dezenfekte edilir.
- Kanallar doldurulur ve kapatılır.
- Diş dolguyla, çoğu zaman sonrasında kronla kapatılır.
Ön dişlerde genellikle tek kanal vardır ve daha hızlı biter. Arka dişlerde üç, dört veya daha fazla olabilir. Bazı dişler tek seansta biter, bazıları özellikle enfeksiyon varsa iki veya daha fazla seans ister.
## Kron neden önemli
Kanal tedavisi görmüş bir arka diş genellikle yapısının büyük kısmını kaybetmiştir ve çiğnerken ikiye ayrılabilir. Kron onu bir arada tutar. Bazı kişiler ağrı geçince bırakır ve bu aşama için geri gelmez. Tedavi edilmiş dişlerin kaybedilmesinin yaygın nedenlerinden biri budur.
## Başarısız olabilir mi?
Bazen evet. Bir kanala ulaşmak zor olabilir, yeni çürük bakterileri içeri alabilir veya kök çatlayabilir. Yeniden ağrıyan diş ikinci kez tedavi edilebilir, kök ucunda küçük bir operasyon gerektirebilir ya da çekilmesi gerekebilir. Zor vakalar çoğu zaman kanal tedavisi uzmanı olan endodontist tarafından yapılmalıdır.
## Gerginseniz
Randevu alırken söyleyin. Bir el işareti belirlemek, ara vermek ve her adımı önceden bilmek yardımcı olur. Aksi söylenmediyse öncesinde yemek yiyin ve ilaç listenizi getirin.
## Çektirmek daha mı kolay?
Daha basit gelebilir, ama sonradan doldurmak isteyebileceğiniz bir boşluk bırakır. Diş kurtarılabiliyorsa karar vermeden önce iki seçeneği de dinlemeye değer.
```
Sources: [American Association of Endodontists: Myths about root canals](https://www.aae.org/patients/root-canal-treatment/myths-root-canals/); [AAE: Root canal explained](https://www.aae.org/patients/root-canal-treatment/what-is-a-root-canal/root-canal-explained)

#### My tooth got knocked out. What do I do right now?
```text
> If it is an adult tooth, put it back in its socket, or keep it in milk, and get to a dentist immediately.
## Adult tooth: do this
- Pick it up by the white part. Do not touch the root.
- If it is dirty, rinse it for a few seconds in milk or cold water. Do not scrub it.
- Push it gently back into the socket, facing the right way.
- Bite softly on a clean cloth to hold it there.
- Go to a dentist straight away.
## If it will not go back in
Put it in a cup of milk. No milk? Use your own saliva in a clean container. Do not let it dry out, and do not store it in water.
## Baby tooth: do not put it back
It can damage the adult tooth growing underneath. Take your child to a dentist to be checked. If you are not sure which kind it is, put it in milk and bring it.
## Why speed matters so much
The root is covered with living cells that attach the tooth to the bone. Out of the mouth they dry and die quickly, and once they are gone the tooth cannot reattach in the normal way. The best chance is to put the tooth back within minutes. Milk or saliva buys some time, but not much. If it has been longer, still bring the tooth. Do not throw it away because you think it is too late.
## What not to do
- Do not scrub the root or scrape anything off it.
- Do not use soap, alcohol or disinfectant.
- Do not wrap it in dry tissue.
- Do not force it if it will not slide in.
- Do not put a tooth back in someone who is unconscious, very drowsy or might swallow it.
## What the dentist will do
I would clean the area, check the position with an X-ray, and fix the tooth to its neighbours with a thin flexible splint, usually for a couple of weeks. You may be asked about your last tetanus vaccination, especially if the tooth touched soil. Many adult teeth need a root canal soon afterwards, because the nerve has been cut off from its blood supply.
Then come check-ups over the following months and years. A replanted tooth can do well for a long time, but it can also slowly lose its root, so it needs to be watched.
## Looking after it
Eat soft food for a while, brush with a soft brush after meals, keep the area clean and avoid contact sport until you are told it is safe.
## If it is loose, pushed or broken instead
A tooth that has moved but is still in place also needs urgent care. Do not pull it out. If a piece has broken off, keep the piece in milk and bring it, because it can sometimes be bonded back on. If you cannot find a missing tooth or fragment and there is coughing or difficulty breathing, it may have been inhaled, and that is an emergency.
## Preventing the next one
Wear a mouthguard for contact sports, and a seat belt and helmet when you travel. Save a dentist's number before you need it.
## Go to a hospital first
If there was a blow to the head with fainting, vomiting or confusion, or bleeding that will not stop, call 112 or go to an emergency department.
```

#### Dişim yerinden çıktı. Şu an ne yapmalıyım?
```text
> Kalıcı bir dişse yuvasına geri yerleştirin ya da sütün içinde tutun ve hemen bir diş hekimine gidin.
## Kalıcı diş: bunları yapın
- Beyaz kısmından tutun. Köküne dokunmayın.
- Kirliyse birkaç saniye süt veya soğuk suyla durulayın. Ovalamayın.
- Doğru yönde, nazikçe yuvasına itin.
- Yerinde kalması için temiz bir bezi hafifçe ısırın.
- Hemen bir diş hekimine gidin.
## Yerine girmiyorsa
Bir bardak sütün içine koyun. Süt yoksa temiz bir kapta kendi tükürüğünüzü kullanın. Kurumasına izin vermeyin ve suda bekletmeyin.
## Süt dişi: geri yerleştirmeyin
Altta gelişen kalıcı dişe zarar verebilir. Çocuğunuzu kontrol için diş hekimine götürün. Hangisi olduğundan emin değilseniz süte koyup yanınızda getirin.
## Hız neden bu kadar önemli
Kökün üzerinde dişi kemiğe bağlayan canlı hücreler vardır. Ağız dışında hızla kuruyup ölürler; onlar kaybolunca diş normal şekilde yeniden tutunamaz. En iyi şans, dişi dakikalar içinde yerine koymaktır. Süt veya tükürük biraz zaman kazandırır, ama çok değil. Daha uzun süre geçtiyse yine de dişi getirin. Çok geç olduğunu düşünerek atmayın.
## Ne yapmamalı
- Kökü ovalamayın, üzerinden bir şey kazımayın.
- Sabun, alkol veya dezenfektan kullanmayın.
- Kuru peçeteye sarmayın.
- Kolayca girmiyorsa zorlamayın.
- Bilinci kapalı, çok uykulu veya dişi yutabilecek birine dişi yerleştirmeyin.
## Diş hekimi ne yapar
Bölgeyi temizler, röntgenle konumu kontrol eder ve dişi ince, esnek bir telle komşularına, genellikle birkaç hafta boyunca sabitlerim. Özellikle diş toprağa değdiyse son tetanos aşınız sorulabilir. Sinirin kan dolaşımı kesildiği için birçok kalıcı dişte kısa süre sonra kanal tedavisi gerekir.
Ardından aylar ve yıllar içinde kontroller gelir. Yerine konan diş uzun süre iyi gidebilir, ancak kökü yavaş yavaş eriyebilir; bu yüzden takip edilmelidir.
## Bakımı
Bir süre yumuşak gıdalar yiyin, yemeklerden sonra yumuşak fırçayla fırçalayın, bölgeyi temiz tutun ve güvenli olduğu söylenene kadar temaslı sporlardan kaçının.
## Diş sallanıyor, kaymış veya kırılmışsa
Yerinden oynamış ama hâlâ ağızda olan diş de acil bakım ister. Çekip çıkarmayın. Bir parça kırıldıysa parçayı sütte saklayıp getirin; bazen yeniden yapıştırılabilir. Kayıp dişi veya parçayı bulamıyorsanız ve öksürük ya da nefes darlığı varsa soluk borusuna kaçmış olabilir; bu acil bir durumdur.
## Bir dahakini önlemek
Temaslı sporlarda ağız koruyucu, yolculukta emniyet kemeri ve kask kullanın. İhtiyacınız olmadan bir diş hekiminin numarasını kaydedin.
## Önce hastaneye gidin
Başa darbe ile birlikte bayılma, kusma veya bilinç bulanıklığı ya da durmayan kanama varsa 112'yi arayın veya acil servise gidin.
```
Sources: [NHS: Knocked-out tooth](https://www.nhs.uk/conditions/knocked-out-tooth/); [Better Health Channel: Dental injuries](https://www.betterhealth.vic.gov.au/health/conditionsandtreatments/dental-injuries)

#### I drink five teas a day. What is it doing to my teeth?
```text
> The tea stains. The sugar is what can cause decay, especially if you sip it all day.
## The colour
Tea contains tannins, which stick to teeth and leave a yellow or brown film. These are mostly surface stains, and a professional cleaning can lift many of them.
## The sugar
Bacteria in your mouth turn sugar into acid, and the acid attacks the tooth. How often matters a great deal. Five sweet teas spread over a day means five attacks. The same tea with a meal is kinder to your teeth.
## You do not have to give it up
- Cut the sugar down a little each week until you do not miss it.
- Have sweet tea with meals, not between them.
- Finish the glass instead of sipping for an hour.
- Drink some water afterwards.
- Brush twice a day with fluoride toothpaste.
## One surprise
Hot fruit teas can be acidic enough to wear enamel if you drink them often between meals, even without sugar.
## Is milk tea better than black tea?
For colour, a little. Milk can reduce how strongly tea stains. For decay, it depends on what else is in the cup. Masala chai made with several spoons of sugar is still a sugary drink, and so is tea with honey or jaggery. They are sugars too.
Plain tea without sugar is a reasonable drink for your teeth. It contains some fluoride and does not feed the bacteria that cause decay.
## Should I brush straight after tea?
With ordinary tea you do not need to rush. With anything acidic, such as lemon tea, fruit tea, juice or cola, wait a while before brushing, because acid softens the surface for a time. Rinse with water instead. The two brushings that matter most are the one before bed and one other time in the day.
Try not to have sweet tea after your night-time brushing. Saliva drops while you sleep, so sugar left on the teeth does more harm.
## What about biscuits, sugar cubes and sweets?
Holding a sugar cube between your teeth while drinking keeps sugar in one spot for longer. Biscuits turn into a sticky paste in the grooves of back teeth. If you want something with tea, nuts or cheese are kinder choices for most adults.
## How do I get rid of the stains I have?
- Start with a professional cleaning. It often removes more than people expect.
- Whitening toothpaste can help with surface stains, but it will not change the natural colour of the tooth.
- Avoid scrubbing with lemon, baking soda mixes or charcoal. You can wear the surface and make teeth look yellower.
- If the colour still bothers you afterwards, ask about whitening.
## When a stain is not a stain
A brown or black spot in a groove or between teeth may be decay. So may a chalky white patch near the gum. If a mark does not come off, catches food or feels rough, have it checked.
```

#### Günde beş bardak çay içiyorum. Dişlerime ne oluyor?
```text
> Çay leke yapar. Çürüğe yol açabilen ise şekerdir, özellikle gün boyu yudumluyorsanız.
## Renk
Çaydaki tanenler dişe yapışır ve sarı ya da kahverengi bir tabaka bırakır. Bunlar çoğunlukla yüzey lekeleridir ve profesyonel temizlik birçoğunu giderebilir.
## Şeker
Ağzınızdaki bakteriler şekeri aside çevirir, asit de dişe saldırır. Ne sıklıkta içtiğiniz çok önemlidir. Güne yayılmış beş şekerli çay, beş saldırı demektir. Aynı çayı yemekle içmek dişlerinize daha az zarar verir.
## Bırakmak zorunda değilsiniz
- Şekeri her hafta biraz azaltın.
- Şekerli çayı öğün aralarında değil, yemekle için.
- Bir saat yudumlamak yerine bardağı bitirin.
- Ardından biraz su için.
- Günde iki kez florürlü macunla fırçalayın.
## Bir sürpriz
Sıcak meyve çayları, şekersiz bile olsa, öğün aralarında sık içildiğinde mineyi aşındıracak kadar asitli olabilir.
## Sütlü çay siyah çaydan daha mı iyi?
Renk açısından biraz. Süt, çayın leke yapma gücünü azaltabilir. Çürük açısından ise bardakta başka ne olduğuna bağlı. Birkaç kaşık şekerle yapılan masala çayı yine şekerli bir içecektir; bal veya pekmezli çay da öyle. Onlar da şekerdir.
Şekersiz sade çay dişleriniz için makul bir içecektir. Bir miktar florür içerir ve çürüğe neden olan bakterileri beslemez.
## Çaydan hemen sonra fırçalamalı mıyım?
Normal çayda acele etmeye gerek yok. Limonlu çay, meyve çayı, meyve suyu veya kola gibi asitli bir şeyden sonra fırçalamadan önce bir süre bekleyin, çünkü asit yüzeyi geçici olarak yumuşatır. Bunun yerine suyla çalkalayın. En önemli iki fırçalama, yatmadan önceki ve gün içindeki bir diğeridir.
Gece fırçaladıktan sonra şekerli çay içmemeye çalışın. Uykuda tükürük azalır; dişte kalan şeker daha çok zarar verir.
## Ya bisküvi, kesme şeker ve tatlı?
Çay içerken kesme şekeri dişlerin arasında tutmak (kıtlama), şekeri aynı noktada daha uzun süre bırakır. Bisküvi, arka dişlerin oluklarında yapışkan bir macuna dönüşür. Çayın yanında bir şey istiyorsanız çoğu yetişkin için kuruyemiş veya peynir daha iyi seçimdir.
## Var olan lekelerden nasıl kurtulurum?
- Profesyonel temizlikle başlayın. Çoğu zaman beklenenden fazlasını giderir.
- Beyazlatıcı macun yüzey lekelerine yardımcı olabilir, ancak dişin doğal rengini değiştirmez.
- Limon, karbonat karışımı veya kömürle ovmaktan kaçının. Yüzeyi aşındırıp dişleri daha sarı gösterebilirsiniz.
- Renk yine de sizi rahatsız ediyorsa beyazlatmayı sorun.
## Leke her zaman leke değildir
Olukta veya dişlerin arasında kahverengi ya da siyah bir nokta çürük olabilir. Diş etine yakın tebeşirimsi beyaz bir alan da öyle. Çıkmayan, yemek takılan veya pürüzlü gelen bir izi kontrol ettirin.
```
Sources: [Dentistry.co.uk: Sugary tea warning](https://dentistry.co.uk/2007/07/06/sugary-tea-warning/); [King's College London: Hot fruit teas and tooth erosion](https://www.kcl.ac.uk/news/sipping-hot-fruit-teas-can-lead-to-tooth-erosion)

#### My gums bleed when I brush. Should I stop brushing there?
```text
> No. Keep brushing gently. Bleeding usually means that spot needs more cleaning, not less.
## Why gums bleed
Plaque collects along the gum line and irritates it. The gum becomes red and swollen, and bleeds when touched. This early stage is called gingivitis, and good cleaning can usually reverse it.
## What to do at home
- Use a soft brush and small, gentle movements where the tooth meets the gum.
- Clean between your teeth every day with floss or small brushes.
- Use fluoride toothpaste twice a day. Spit, do not rinse.
## When to see a dentist
If bleeding is regular, or has not improved after a week or two of careful cleaning, book a check-up. Come sooner if teeth feel loose, gums are pulling back or there is pus. Gum disease often does not hurt, so do not wait for pain.
## How to tell if it is getting better
With gentle, thorough cleaning, early gum inflammation often starts to calm within one to two weeks. You may see more blood in the first few days if you have just started flossing, and less each day after that. Healthy gums are firm and do not bleed when you clean them. The colour varies from person to person, and darker gums can be perfectly healthy.
## A cleaning routine that works
- Tilt the brush towards the gum line and use small movements. Do not scrub from side to side.
- Spend about two minutes, and give the inside surfaces the same time as the outside.
- Use floss for tight spaces and small interdental brushes for wider ones.
- Change the brush when the bristles splay.
A hard brush or heavy pressure can make the gum pull back. If your bristles flatten within weeks, you are pressing too hard.
## Will mouthwash fix it?
Not by itself. It can freshen your mouth, and some types help for a short period, but it cannot remove the plaque stuck to the tooth. Antiseptic rinses with chlorhexidine can stain teeth if used for long, so use them only for as long as you are advised. Salt water can soothe sore gums, but it does not replace cleaning.
## What if it is already gum disease?
If inflammation goes on for long enough, it can spread to the bone that holds the teeth. This is called periodontitis. Bone that has been lost usually does not grow back by itself, but treatment can often stop or slow the damage. It starts with measuring the gums and a deep cleaning, followed by regular maintenance. Some people also need to see a gum specialist.
Your risk is higher if you smoke, if diabetes is not well controlled, or if gum disease runs in your family. Smoking can also hide the problem, because smokers' gums may bleed less even when they are diseased.
## Other causes
Pregnancy, blood-thinning medicines, diabetes and some other conditions can make gums bleed more. Tell your dentist about them, and never stop a prescribed medicine on your own.
```

#### Fırçalarken diş etim kanıyor. Orayı fırçalamayı bırakmalı mıyım?
```text
> Hayır. Nazikçe fırçalamaya devam edin. Kanama genellikle o bölgenin daha az değil, daha çok temizliğe ihtiyacı olduğunu gösterir.
## Diş eti neden kanar
Plak diş eti kenarında birikir ve onu tahriş eder. Diş eti kızarır, şişer ve dokununca kanar. Bu erken evreye gingivit denir ve iyi temizlikle genellikle geri döner.
## Evde ne yapmalı
- Yumuşak bir fırçayla, dişin diş etiyle birleştiği yerde küçük ve nazik hareketler yapın.
- Her gün diş ipi veya arayüz fırçasıyla dişlerin arasını temizleyin.
- Günde iki kez florürlü macun kullanın. Tükürün, ağzınızı çalkalamayın.
## Ne zaman diş hekimine gitmeli
Kanama düzenliyse ya da bir iki haftalık dikkatli temizliğe rağmen azalmadıysa randevu alın. Dişler sallanıyorsa, diş eti çekiliyorsa veya irin varsa daha erken gelin. Diş eti hastalığı çoğu zaman ağrımaz; ağrıyı beklemeyin.
## İyileştiğini nasıl anlarsınız
Nazik ve özenli temizlikle erken diş eti iltihabı çoğu zaman bir iki hafta içinde yatışmaya başlar. Diş ipine yeni başladıysanız ilk günlerde daha fazla, sonra her gün daha az kan görebilirsiniz. Sağlıklı diş eti sıkıdır ve temizlerken kanamaz. Rengi kişiden kişiye değişir; koyu renkli diş eti tamamen sağlıklı olabilir.
## İşe yarayan bir temizlik düzeni
- Fırçayı diş eti kenarına doğru eğin ve küçük hareketler yapın. Sağa sola sertçe sürtmeyin.
- Yaklaşık iki dakika ayırın; iç yüzeylere de dış yüzeyler kadar zaman verin.
- Dar aralıklarda diş ipi, geniş aralıklarda arayüz fırçası kullanın.
- Kıllar açılınca fırçayı değiştirin.
Sert fırça veya fazla baskı diş etinin çekilmesine yol açabilir. Fırçanızın kılları birkaç haftada yatıyorsa fazla bastırıyorsunuz demektir.
## Gargara çözer mi?
Tek başına hayır. Ağzınızı ferahlatabilir, bazı türleri kısa süre yardımcı olur, ancak dişe yapışmış plağı çıkaramaz. Klorheksidinli antiseptik gargaralar uzun kullanılırsa dişleri boyayabilir; yalnızca önerilen süre kadar kullanın. Tuzlu su hassas diş etini rahatlatabilir, ama temizliğin yerini tutmaz.
## Zaten diş eti hastalığıysa?
İltihap yeterince uzun sürerse dişleri tutan kemiğe yayılabilir. Buna periodontitis denir. Kaybedilen kemik genellikle kendiliğinden geri gelmez, ancak tedavi hasarı çoğu zaman durdurabilir veya yavaşlatabilir. Diş etlerinin ölçülmesi ve derin temizlikle başlar, düzenli bakımla sürer. Bazı kişilerin diş eti uzmanına da görünmesi gerekir.
Sigara içiyorsanız, diyabetiniz iyi kontrol edilmiyorsa veya ailenizde diş eti hastalığı varsa riskiniz daha yüksektir. Sigara sorunu gizleyebilir de; içenlerin diş etleri hasta olsa bile daha az kanayabilir.
## Diğer nedenler
Hamilelik, kan sulandırıcılar, diyabet ve bazı başka durumlar kanamayı artırabilir. Hekiminize bunları söyleyin ve reçeteli bir ilacı asla kendiliğinizden bırakmayın.
```
Sources: [NHS: Gum disease](https://www.nhs.uk/conditions/gum-disease/); [Healthdirect: Gingivitis](https://www.healthdirect.gov.au/conditions/mouth-and-tooth-diseases/gingivitis)

#### Do my wisdom teeth really have to come out?
```text
> Not if they are healthy and causing no trouble. Many can stay and simply be checked.
## When they can stay
If a wisdom tooth has come through, can be cleaned and is not harming anything, leaving it alone is often the right answer. UK guidance advises against removing impacted wisdom teeth that are free of disease.
## When removal makes sense
- The gum around it keeps getting infected.
- It has decay that cannot be sensibly repaired.
- It is damaging the tooth in front.
- There is a cyst or other disease around it.
## Will they push my front teeth crooked?
This is a common worry, but crowding of the front teeth has many causes. Removing wisdom teeth only to prevent crowding is not well supported.
## What does "impacted" mean?
Wisdom teeth are the last to arrive, usually between the late teens and mid-twenties. Sometimes there is not enough room, so the tooth stays under the gum, comes through only partly or leans against the tooth in front. That is an impacted tooth. Impacted describes its position. It does not automatically mean it has to be removed.
Partly erupted teeth cause the most trouble. Food and bacteria slip under the flap of gum and are hard to clean out. The gum then swells and hurts, and opening the mouth can be difficult. This is called pericoronitis.
## What is removal like?
The area is numbed, so you should feel pressure but not sharp pain. A simple tooth can take minutes. A buried one may need a small cut in the gum, some bone removed, or the tooth divided into pieces, and then stitches. Most people go home the same day.
## Recovery
Pain and swelling are normal and usually start to improve after a few days, though it can take up to two weeks to settle fully. For the first day, rest, eat soft food and do not rinse hard, spit forcefully, smoke or use a straw, so that the clot stays in place. After that, keep the area clean as you have been shown.
## The risks you should know
- Dry socket, where the clot is lost and the pain gets worse a few days later.
- Infection or bleeding.
- Numbness or tingling of the lip, chin or tongue. It is usually temporary, but in a small number of people it is permanent. It depends on how close the roots are to the nerve.
- For upper teeth, an opening into the sinus.
This is why removing a healthy tooth "just in case" deserves a real conversation.
## If it hurts now
Clean gently around it, rinse with warm salt water and arrange to be seen. Get emergency help if swelling spreads, you have a fever, you cannot open your mouth properly, or swallowing or breathing is difficult.
## How to decide
An examination, and an X-ray if needed, shows how the tooth sits. Ask two questions: what is this tooth doing wrong now, and what happens if we wait? Guidance differs between countries, so it is fine to ask for a second opinion.
```

#### Yirmilik dişlerimi gerçekten çektirmem gerekiyor mu?
```text
> Sağlıklıysa ve sorun çıkarmıyorsa hayır. Birçoğu yerinde kalabilir ve yalnızca takip edilir.
## Ne zaman kalabilir
Yirmilik diş sürmüşse, temizlenebiliyorsa ve hiçbir şeye zarar vermiyorsa, dokunmamak çoğu zaman doğru karardır. Birleşik Krallık rehberi, hastalık bulunmayan gömülü yirmilik dişlerin çekilmemesini önerir.
## Çekim ne zaman mantıklı
- Çevresindeki diş eti sürekli iltihaplanıyorsa.
- Makul şekilde onarılamayacak bir çürük varsa.
- Önündeki dişe zarar veriyorsa.
- Çevresinde kist veya başka bir hastalık varsa.
## Ön dişlerimi çarpıtır mı?
Yaygın bir endişedir, ancak ön dişlerdeki çapraşıklığın birçok nedeni vardır. Yalnızca çapraşıklığı önlemek için yirmilik diş çekmek yeterince desteklenmemektedir.
## "Gömülü" ne demek?
Yirmilik dişler en son çıkan dişlerdir; genellikle ergenliğin sonu ile yirmili yaşların ortası arasında gelir. Bazen yeterli yer olmaz; diş, diş etinin altında kalır, yarım çıkar veya öndeki dişe yaslanır. Buna gömülü diş denir. Gömülü olmak dişin konumunu anlatır. Mutlaka çekilmesi gerektiği anlamına gelmez.
En çok sorunu yarım çıkmış dişler yaratır. Yemek ve bakteriler diş eti kapağının altına girer ve temizlemesi zordur. Diş eti şişer, ağrır ve ağzı açmak güçleşebilir. Buna perikoronit denir.
## Çekim nasıldır?
Bölge uyuşturulur; basınç hisseder ama keskin ağrı duymazsınız. Basit bir diş dakikalar sürebilir. Gömülü dişte diş etinde küçük bir kesi, biraz kemik alınması veya dişin parçalara ayrılması, ardından dikiş gerekebilir. Çoğu kişi aynı gün evine gider.
## İyileşme
Ağrı ve şişlik normaldir; genellikle birkaç gün sonra azalmaya başlar, tamamen geçmesi iki haftayı bulabilir. İlk gün dinlenin, yumuşak yiyin; pıhtının yerinde kalması için sert çalkalamayın, kuvvetle tükürmeyin, sigara içmeyin ve pipet kullanmayın. Sonrasında bölgeyi gösterildiği gibi temiz tutun.
## Bilmeniz gereken riskler
- Pıhtının kaybolduğu ve birkaç gün sonra ağrının arttığı kuru soket.
- Enfeksiyon veya kanama.
- Dudak, çene ucu veya dilde uyuşma ya da karıncalanma. Genellikle geçicidir, ancak az sayıda kişide kalıcıdır. Köklerin sinire yakınlığına bağlıdır.
- Üst dişlerde sinüse açıklık oluşması.
Sağlıklı bir dişi "ne olur ne olmaz" diye çektirmenin ciddi bir konuşmayı hak etmesinin nedeni budur.
## Şu an ağrıyorsa
Çevresini nazikçe temizleyin, ılık tuzlu suyla çalkalayın ve randevu alın. Şişlik yayılıyorsa, ateşiniz varsa, ağzınızı tam açamıyorsanız ya da yutmak veya nefes almak zorlaşıyorsa acil yardım alın.
## Nasıl karar verilir
Muayene ve gerekirse röntgen, dişin konumunu gösterir. İki soru sorun: Bu diş şu an ne sorun çıkarıyor ve beklersek ne olur? Öneriler ülkeden ülkeye değişir; ikinci bir görüş istemek gayet normaldir.
```
Sources: [NICE: Guidance on the extraction of wisdom teeth](https://www.nice.org.uk/guidance/TA1); [NHS: Wisdom tooth removal](https://www.nhs.uk/tests-and-treatments/wisdom-tooth-removal/)

#### Will whitening ruin my teeth?
```text
> Done properly on healthy teeth, it is generally considered safe. Temporary sensitivity is the most common side effect.
## What it does
Peroxide passes into the tooth and breaks up the coloured compounds there. It does not scrape the tooth.
## What you may notice
Teeth can be sensitive and gums can be sore for a short time. Higher strength and longer use make this more likely. Using it again and again without a break is not a good idea.
## What it will not change
Fillings, crowns and veneers keep their colour. If you have them on front teeth, plan first, or you may end up with two shades.
## Check these first
- Cavities, cracks or gum disease need treatment before whitening.
- A single dark tooth may have a dead nerve and needs an examination.
- If you are pregnant or breastfeeding, it is usually better to wait.
## Why teeth turn yellow in the first place
Some colour sits on the surface, from tea, coffee, tobacco and tartar. Some is inside the tooth. Enamel is partly see-through, and the layer under it, dentine, is naturally yellowish. As enamel thins with age, more of that colour shows. Certain antibiotics in childhood, an old injury or too much fluoride while teeth are forming can also change the colour from within.
This matters because the treatment differs. Surface stains may only need a cleaning. Deep grey or brown marks can be slow to respond to whitening, or may not respond fully.
## Your options
- At the clinic: a stronger gel is applied while your gums are protected. The change is quicker, and some of it fades in the first days as the teeth take up water again.
- At home with trays from a dentist: a milder gel used daily for a couple of weeks or so. It is slower and easier to adjust if teeth become sensitive.
- Shop products: strips can lighten teeth a little. Whitening toothpastes mainly remove surface stains.
Be careful with gels from unknown sellers online. You cannot be sure what strength they are, and badly fitting trays let gel sit on the gums.
## How to keep sensitivity down
Use a toothpaste for sensitive teeth for a couple of weeks before and during treatment. Leave more time between sessions if teeth start to sting, and avoid very cold drinks for a day or two. If pain is strong, stays in one tooth or lasts after you stop, have it checked.
## How long does it last?
It is not permanent. Depending on your habits, the result may hold from several months to a few years. Smoking, tea, coffee and red wine bring colour back sooner. Regular cleaning and an occasional top-up, agreed with your dentist, is safer than constant whitening.
## How white is realistic?
Nobody can promise an exact shade. Yellowish teeth usually respond better than greyish ones. Aim for a colour that suits your face and the rest of your teeth.
## And charcoal?
It works by rubbing the surface, so it cannot lighten the tooth itself. There is not enough evidence that it is safe or that it works.
```

#### Diş beyazlatma dişlerime zarar verir mi?
```text
> Sağlıklı dişlerde doğru yapıldığında genel olarak güvenli kabul edilir. En sık yan etki geçici hassasiyettir.
## Ne yapar
Peroksit dişin içine geçer ve oradaki renkli bileşikleri parçalar. Dişi kazımaz.
## Ne fark edebilirsiniz
Kısa süre dişleriniz hassas, diş etleriniz rahatsız olabilir. Yüksek yoğunluk ve uzun kullanım bunu artırır. Ara vermeden tekrar tekrar kullanmak iyi bir fikir değildir.
## Neyi değiştirmez
Dolgu, kron ve laminelerin rengi aynı kalır. Ön dişlerinizde varsa önce plan yapın; yoksa iki farklı tonla kalabilirsiniz.
## Önce bunları kontrol edin
- Çürük, çatlak veya diş eti hastalığı beyazlatmadan önce tedavi edilmelidir.
- Tek bir koyu dişin siniri ölmüş olabilir; muayene gerekir.
- Hamileyseniz veya emziriyorsanız genellikle beklemek daha iyidir.
## Dişler neden sararır
Rengin bir kısmı yüzeydedir; çay, kahve, tütün ve diş taşından gelir. Bir kısmı ise dişin içindedir. Mine kısmen saydamdır ve altındaki dentin tabakası doğal olarak sarımsıdır. Mine yaşla inceldikçe bu renk daha çok görünür. Çocuklukta kullanılan bazı antibiyotikler, eski bir darbe veya dişler oluşurken fazla florür alınması da rengi içeriden değiştirebilir.
Bu önemlidir, çünkü tedavi değişir. Yüzey lekeleri için yalnızca temizlik yetebilir. Derin gri veya kahverengi lekeler beyazlatmaya yavaş yanıt verebilir ya da tam yanıt vermeyebilir.
## Seçenekleriniz
- Klinikte: diş etleri korunurken daha güçlü bir jel uygulanır. Değişim daha hızlıdır; dişler yeniden su aldıkça ilk günlerde bir kısmı geri döner.
- Diş hekiminden alınan plaklarla evde: daha hafif bir jel yaklaşık birkaç hafta her gün kullanılır. Daha yavaştır, hassasiyet olursa ayarlamak daha kolaydır.
- Market ürünleri: bantlar dişleri biraz açabilir. Beyazlatıcı macunlar çoğunlukla yüzey lekelerini giderir.
İnternetteki bilinmeyen satıcıların jellerine dikkat edin. Yoğunluğundan emin olamazsınız; iyi oturmayan plaklar da jelin diş etinde kalmasına yol açar.
## Hassasiyeti azaltmak için
Tedaviden önceki birkaç hafta ve tedavi boyunca hassas dişler için macun kullanın. Dişler sızlamaya başlarsa seansların arasını açın ve bir iki gün çok soğuk içeceklerden kaçının. Ağrı güçlüyse, tek dişte kalıyorsa veya bıraktıktan sonra da sürüyorsa kontrol ettirin.
## Ne kadar sürer?
Kalıcı değildir. Alışkanlıklarınıza göre sonuç birkaç aydan birkaç yıla kadar sürebilir. Sigara, çay, kahve ve kırmızı şarap rengi daha erken geri getirir. Düzenli temizlik ve hekiminizle kararlaştırılan ara sıra destek uygulaması, sürekli beyazlatmadan daha güvenlidir.
## Ne kadar beyaz gerçekçi?
Kimse kesin bir ton vaat edemez. Sarımsı dişler genellikle grimsi dişlerden daha iyi yanıt verir. Yüzünüze ve diğer dişlerinize uyan bir rengi hedefleyin.
## Ya kömür?
Yüzeyi ovarak çalışır, dolayısıyla dişin kendi rengini açamaz. Güvenli veya etkili olduğuna dair yeterli kanıt yoktur.
```
Sources: [American Dental Association: Whitening](https://www.ada.org/resources/ada-library/oral-health-topics/whitening); [Cleveland Clinic: Is teeth whitening safe?](https://health.clevelandclinic.org/is-teeth-whitening-safe/)

## 8. Stylesheet
```css
/* VOICE calm, professional
   IDEA a clinic banner with one plain message per slide
   PICTURE a tooth ringed by treatments; a cavity growing while you wait
   COLOUR white, light grey, navy; red only for the nerve
   TYPE Playfair Display + Figtree
   LAYOUT centred slide, introduction, icon boxes */
:root{color-scheme:only light;--bg:#fff;--ink:#222f4b;--sub:#55607a;--line:#d8dce4;--link:#1e3163;--soft:#eff1f4;--act:#1e3163;--deep:#1e3163}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Figtree,system-ui,sans-serif;overflow-x:clip}
h1,h2,.brand,.ph,.short,.qs a{font-family:"Playfair Display",Georgia,serif;font-weight:500;line-height:1.14;letter-spacing:-.01em;text-wrap:balance}
h1{font-size:clamp(34px,5.2vw,56px);margin:0}
h2{font-size:clamp(24px,2.8vw,32px);margin:0}
p{margin:0 0 1em}
a{color:var(--link);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--act);outline-offset:3px}
.band{padding:clamp(36px,5vw,72px) max(5vw,18px)}
.in{max-width:1160px;margin:auto}
.lede{font-size:clamp(18px,1.7vw,20px);color:var(--sub);max-width:60ch}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:10px 22px;border:2px solid var(--act);border-radius:6px;background:var(--act);color:#fff;font:600 16px/1.2 Figtree,system-ui,sans-serif;text-decoration:none;cursor:pointer}
.btn:hover{background:#2c4586;border-color:#2c4586}
.btn.line{background:none;color:inherit;border-color:currentColor}
.btn.sm{min-height:44px;padding:8px 16px;font-size:15px}
.acts{display:flex;flex-wrap:wrap;gap:12px;margin:0}
header.site{border-bottom:1px solid var(--line);padding:10px max(5vw,18px)}
header.site .in{display:flex;flex-wrap:wrap;align-items:center;gap:4px 22px}
.brand{font-size:22px;color:var(--ink);text-decoration:none;margin-right:auto}
header nav{display:flex;gap:20px}
header nav a,.sw a{color:var(--ink);text-decoration:none;font-size:16px;line-height:44px;white-space:nowrap}
header nav a:hover,.sw a:hover,header nav a[aria-current]{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
.sw{display:flex;border:1px solid var(--line);border-radius:6px;overflow:hidden}
.sw a{padding:0 12px;font-weight:600;font-size:15px}
.sw a[aria-current]{background:var(--deep);color:#fff}
[lang=hi],[lang=hi] .ph,[lang=hi] h2{font-family:"Tiro Devanagari Hindi","Noto Serif Devanagari",serif;letter-spacing:0;line-height:1.5}
[lang=ur],[lang=ur] .ph,[lang=ur] h2{font-family:"Noto Nastaliq Urdu",serif;letter-spacing:0;line-height:2.3}
.head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:6px 32px;margin-bottom:22px}
.head p{margin:0;color:var(--sub)}
ul.svc,ul.qs{list-style:none;margin:0;padding:0}
.soft{background:var(--soft)}
.soft .lede{color:var(--ink)}
.boxes{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-flow:dense;gap:14px}
.box{background:var(--soft);border:1px solid transparent;border-radius:8px;scroll-margin-top:16px}
.box summary{list-style:none;cursor:pointer;min-height:148px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;border-radius:8px}
.box summary::-webkit-details-marker{display:none}
.box summary{position:relative}
.box summary::after{content:"";position:absolute;right:16px;top:18px;width:16px;height:16px;background:linear-gradient(var(--link),var(--link)) center/16px 2px no-repeat,linear-gradient(var(--link),var(--link)) center/2px 16px no-repeat}
.box h3{margin:0;font:500 20px/1.25 "Playfair Display",Georgia,serif;overflow-wrap:break-word}
.box:hover{border-color:var(--link)}
.box[open]{grid-column:1/-1;background:var(--bg);border-color:var(--link)}
.box[open] summary{min-height:0;flex-direction:row;justify-content:flex-start;gap:14px;align-items:center;padding:20px 52px 12px 22px}
.box[open] summary::after{top:34px;right:22px;background:linear-gradient(var(--link),var(--link)) center/16px 2px no-repeat}
.box[open] h3{font-size:25px}
.box div{padding:0 22px 20px;max-width:75ch}
.box div p:last-child{margin:0}
.box{background:var(--bg)}
.ic{fill:none;stroke:var(--link);stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.ic .w{fill:#fff}.ic .f{fill:#b9c6e0}.ic .a{stroke:#5f7fbf}
svg.ic{width:46px;height:46px;flex:none}
.slider{position:relative;background:#dfe3e9}
.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
.track::-webkit-scrollbar{display:none}
.slide{flex:0 0 100%;scroll-snap-align:start;scroll-snap-stop:always;display:flex;flex-direction:column;align-items:center;text-align:center;padding:clamp(32px,4vw,56px) max(8vw,20px) 76px}
.slide.s2{background:#e9e6e4}
.slide h1,.slide h2{font-size:clamp(34px,5vw,56px);max-width:17em;margin:0}
.slide p{font-size:clamp(17px,1.6vw,20px);max-width:36em;margin:16px 0 22px}
.art{width:100%;max-width:640px;margin:auto 0;padding-top:20px;display:block}
.s2 .art{max-width:760px}
.art .disc{fill:#fff}
.art text{font:600 19px Figtree,system-ui,sans-serif;fill:var(--ink)}
.ctl{position:absolute;bottom:16px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:14px;pointer-events:none}
.ctl button{pointer-events:auto;width:44px;height:44px;border:0;border-radius:50%;background:#fff;cursor:pointer;padding:10px}
.ctl svg{width:24px;height:24px;display:block;fill:none;stroke:var(--link);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.dots{display:flex;gap:9px}
.dots i{width:10px;height:10px;border-radius:50%;background:#fff;border:1.5px solid var(--link)}
.dots .on{background:var(--link)}
.two{display:grid;grid-template-columns:1fr 1.5fr;gap:32px 72px;align-items:start}
.two.rev{grid-template-columns:minmax(0,1.9fr) minmax(0,1fr)}
.qs{display:grid;grid-template-columns:1fr 1fr;column-gap:56px}
.qs li{border-top:1px solid var(--line);padding:20px 0}
.qs a{font-size:clamp(21px,2.2vw,27px);color:var(--ink);text-decoration:none;display:block}
.qs a:hover{color:var(--link);text-decoration:underline;text-decoration-thickness:1px}
.qs p{margin:8px 0 0;color:var(--sub)}
.cta{background:var(--deep);color:#fff}
.cta .btn:first-child{background:#fff;border-color:#fff;color:#1e3163}
.cta .btn:first-child:hover{background:#e3e7ef}
.cta h2{font-size:clamp(28px,3.6vw,42px);margin-bottom:24px}
.top{background:var(--soft)}
.top .in>*{max-width:900px}
.top .lede{color:var(--ink);margin:18px 0 0}
.top p:last-child{margin-bottom:0}
.top time{white-space:nowrap}
header.top h1{margin:6px 0 16px}
.crumb{margin:0}
.list article{display:grid;grid-template-columns:1fr 1.7fr;gap:8px 56px;padding:28px 0;border-top:1px solid var(--line);scroll-margin-top:16px}
.list article:first-child{border:0;padding-top:0}
.list p{max-width:62ch}
.list article p:last-child{margin:0}
.when{color:var(--sub)}
.when b{color:var(--ink);font-weight:600}
.prose{max-width:66ch}
.in.prose{max-width:1160px}.in.prose>*{max-width:66ch}
.prose h2{font-size:24px;margin:1.5em 0 .5em}
.prose li{margin-bottom:.4em}
.short{font-size:clamp(22px,2.4vw,28px);line-height:1.3;margin-bottom:1.1em}
.note{color:var(--sub);border-top:1px solid var(--line);padding-top:16px;margin-top:28px}
aside h2{font-family:inherit;font-size:17px;font-weight:600;letter-spacing:0;margin:0 0 6px}
aside ul{padding:0;margin:0 0 28px;list-style:none}
aside li{margin-bottom:10px;line-height:1.4}
aside p{margin-bottom:24px}
.facts{margin:0;background:var(--soft);border-radius:6px;padding:8px 24px}
.facts div{padding:14px 0}
.facts div+div{border-top:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}
.facts dt{font-size:15px}
.facts dd{margin:0;font-weight:600}
.nat+.nat{border-inline-end:1px solid var(--line)}
.nats{border-bottom:1px solid var(--line);display:grid;grid-template-columns:1fr 1fr}
.nat{padding:clamp(32px,4vw,60px) max(5vw,18px);font-size:19px}
.nat h2{margin-bottom:14px}
form{display:grid;gap:20px;max-width:640px}
form label{display:grid;gap:6px;font-weight:500}
input,select,textarea{font:16px/1.4 Figtree,system-ui,sans-serif;color:var(--ink);background:var(--bg);border:1px solid #7d8a8a;border-radius:6px;padding:12px;width:100%;min-height:48px}
fieldset{border:0;padding:0;margin:0}
legend{padding:0;margin-bottom:10px;font-weight:500}
.picks{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pick,form .ok{display:flex;align-items:center;gap:12px}
.pick{min-height:52px;padding:8px 14px;border:1px solid #7d8a8a;border-radius:6px;cursor:pointer}
.pick:has(:checked){background:var(--soft);border-color:var(--act)}
.pick input,.ok input{width:20px;height:20px;min-height:0;flex:none;margin:0;accent-color:var(--act)}
form .ok{align-items:flex-start;font-weight:400;font-size:15px}
form .btn{justify-self:start}
.hp{position:absolute;left:-9999px}
.sent{background:var(--soft);padding:14px;border-radius:6px;margin:0}
.top .btn{margin:0}
footer.site{background:#17264d;color:#fff;padding:36px max(5vw,18px);font-size:15px}
footer.site .in{display:grid;grid-template-columns:repeat(3,1fr);gap:20px 32px}
footer a{color:#fff}
@media(max-width:860px){
.two,.two.rev{grid-template-columns:minmax(0,1fr)}
header nav{order:9;width:100%;gap:28px}
.boxes{grid-template-columns:repeat(3,minmax(0,1fr))}
header nav a{font-size:15px}
}
@media(max-width:600px){
.boxes{grid-template-columns:1fr 1fr;gap:10px}
.slide{padding-inline:18px}
.art text{font-size:24px}
.two{gap:14px}
.box summary{min-height:124px;padding:14px}
.box h3{font-size:18px}
.qs,.nats,.list article,footer.site .in{grid-template-columns:minmax(0,1fr)}
.brand{font-size:19px}
header.site .in{column-gap:8px}
.sw a{padding:0 9px;font-size:14px}
.btn.sm{padding:8px 10px;font-size:14px}
}
@media(max-width:420px){.picks{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

```

## 9. Drawings
Python functions that return the SVG for the treatment icons and both slides. Use them as they are, or port them.
```python
import math
T = "M20 14c-8 0-10 9-7 17 2 6 3 19 8 19s4-13 11-13 6 13 11 13 6-13 8-19c3-8 1-17-7-17-5 0-7 3-12 3s-7-3-12-3z"
tooth = f'<path d="{T}"/>'
ICON = {
 "check-up": tooth + '<circle class="w" cx="43" cy="41" r="10"/><path d="M50 48l8 8"/>',
 "cleaning": tooth + '<path class="a" d="M50 3v10M45 8h10M58 16v6M55 19h6"/><path class="a" d="M21 24c3 3 7 3 11 0s8-3 11 0"/>',
 "fillings": tooth + '<path class="f" d="M24 15c3 1 5 2 8 2s5-1 8-2c0 8-3 12-8 12s-8-4-8-12z"/>',
 "root-canal": tooth + '<path class="a" d="M26 25c2 3 10 3 12 0M27 27c-3 6-6 10-6 17M37 27c3 6 6 10 6 17"/>',
 "extractions": '<g transform="translate(0 9)">' + tooth + '</g><path class="a" d="M32 17V3M26 9l6-6 6 6"/>',
 "crowns": '<path d="M14 33c2 6 3 17 7 17 5 0 4-13 11-13s6 13 11 13c4 0 5-11 7-17"/><path class="f" d="M20 8c-9 0-11 9-8 18 13 5 27 5 40 0 3-9 1-18-8-18-5 0-7 3-12 3s-7-3-12-3z"/>',
 "implants": '<path d="M22 6c-7 0-9 8-6 17 2 5 30 5 32 0 3-9 1-17-6-17-4 0-6 2-10 2s-6-2-10-2z"/><path class="a" d="M25 32h14l-3 24c-1 4-7 4-8 0zM24 38l16 3M25 45l14 3M26 51l11 2"/>',
 "dentures": '<path class="f" d="M6 18c14-12 38-12 52 0v10c-14-8-38-8-52 0z"/><path d="M9 27v10c0 6 10 6 10 0V24M19 35c0 8 13 8 13 0V22M32 35c0 8 13 8 13 0V24M45 37c0 6 10 6 10 0V27"/>',
 "orthodontics": tooth + '<path class="a" d="M2 28h60"/><rect class="w" x="25" y="21" width="14" height="14" rx="2"/><path class="a" d="M25 28h14"/>',
 "invisalign": '<path d="M8 14c-4 24 8 40 24 40s28-16 24-40c-1-6-11-6-12 0-1 16-5 26-12 26S21 30 20 14c-1-6-11-6-12 0z"/><path class="a" d="M8 24l12-1M11 36l11-5M19 48l7-9M45 48l-7-9M53 36l-11-5M56 24l-12-1"/>',
 "veneers": '<g transform="translate(7 0)">' + tooth + '</g><path class="f" d="M13 12C5 16 4 25 7 33c1 3 2 6 3 8 2-10 1-19 3-29z"/>',
 "whitening": '<g transform="translate(0 7)">' + tooth + '</g><path class="a" d="M32 3v8M14 6l4 7M50 6l-4 7M3 18l6 3M61 18l-6 3"/>',
}
def icon(i): return f'<svg class="ic" viewBox="0 0 64 64" aria-hidden="true">{ICON[i]}</svg>'

def one_stop(L):
    ring = ["check-up", "fillings", "root-canal", "implants", "orthodontics", "whitening", "cleaning", "crowns"]
    g = ""
    for k, i in enumerate(ring):
        a = math.radians(-157.5 + 45 * k); x, y = 310 + 235 * math.cos(a), 170 + 122 * math.sin(a)
        g += f'<g transform="translate({x:.0f} {y:.0f})"><circle class="disc" r="41"/><g class="ic" transform="translate(-24 -24) scale(.75)">{ICON[i]}</g></g>'
    return f'''<svg class="art" viewBox="20 0 580 340" aria-hidden="true"><defs><linearGradient id="enamel-{L}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#d4dbe6"/></linearGradient></defs>
<ellipse cx="310" cy="272" rx="74" ry="9" fill="#1e3163" opacity=".14"/><g transform="translate(182 42) scale(4)"><path d="{T}" fill="url(#enamel-{L})"/><path d="M18 19c-3 2-4 6-3 10" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/></g>{g}</svg>'''

def delay(L):
    lab = {"en": ["Today", "Months later", "Left too long"], "tr": ["Bugün", "Aylar sonra", "Çok beklenirse"]}[L]
    cav = ['<path d="M27 15.8c2 .8 3 1.2 5 1.2s3-.4 5-1.2c0 4-2 6-5 6s-5-2-5-6z"/>',
           '<path d="M24 15c3 1 5 2 8 2s5-1 8-2c1 8-2 12.500-8 12.500S23 23 24 15z"/>',
           '<path d="M22 14.300c4 1.200 6 2.700 10 2.700s6-1.500 10-2.700c1 9-2 18-10 18s-11-9-10-18z"/>']
    g = ""
    for k in range(3):
        hot = "#c8544a" if k == 2 else "#e6a9a2"
        g += f'''<g transform="translate({k*200+12} 34) scale(2.8)"><path d="{T}" fill="#fff" stroke="#1e3163" stroke-width=".9"/><path d="M26 31c0-3 12-3 12 0 1 3 4 8 5 14-4-4-5-10-11-10s-7 6-11 10c1-6 4-11 5-14z" fill="{hot}"/><g fill="#4a3a36">{cav[k]}</g></g><text x="{k*200+102}" y="218" text-anchor="middle">{lab[k]}</text>'''
        if k < 2: g += f'<path d="M{k*200+178} 118h42m-9-8l9 8-9 8" fill="none" stroke="#1e3163" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<svg class="art" viewBox="10 40 585 200" role="img" aria-label="{", ".join(lab)}">{g}</svg>'

```

## 10. When you finish
Check that every internal link works, the Turkish pages match the English ones, nothing overflows at 360 px, the slider and boxes work by touch and keyboard, and the JSON-LD and sitemap are valid. Then show me a local preview and wait for my approval before publishing.