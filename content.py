# All words on the site live here. t(en, tr) pairs are dicts.
NAME = "Dr Taha Sıddıkuı"
PHONE_SHOW = "+90 546 908 54 74"
PHONE = "905469085474"
SITE = "https://drtahasiddikui.com"
SAME_AS = ["https://www.instagram.com/drtahasiddikui/", "https://www.linkedin.com/in/drtahasiddikui/"]   # public profiles
GROUP = "https://chat.whatsapp.com/KpJVQaRMQepDSCza9AFBxH"   # Daat ki Baat WhatsApp group
DATE = "2026-12-08"

def t(en, tr): return {"en": en, "tr": tr}

GREET = [  # language, label, phrase, code, dir, call to action, WhatsApp text
 ("English", "Where does it hurt?", "en", "ltr", "Message in English", "Hello Dr Taha, I would like to ask about an appointment."),
 ("हिन्दी", "दर्द कहाँ है?", "hi", "ltr", "हिन्दी में लिखें", "नमस्ते डॉ. ताहा, मुझे अपॉइंटमेंट के बारे में जानकारी चाहिए।"),
 ("اردو", "درد کہاں ہے؟", "ur", "rtl", "اردو میں لکھیں", "السلام علیکم ڈاکٹر طہٰ، مجھے اپائنٹمنٹ کے بارے میں معلومات چاہیے۔"),
 ("Türkçe", "Neresi ağrıyor?", "tr", "ltr", "Türkçe yazın", "Merhaba Dr Taha, randevu hakkında bilgi almak istiyorum."),
]

# id, name, one line, description, come in when
SERVICES = [
 ("check-up", t("Check-ups", "Muayene"),
  t("A full look at your teeth and gums, and a clear plan.", "Dişlerinizin ve diş etlerinizin kontrolü ve net bir plan."),
  t("I check your teeth, gums, bite and any old dental work, and take X-rays only if they are needed. You leave knowing what needs doing now, what can wait, and what is fine as it is.",
    "Dişlerinizi, diş etlerinizi, kapanışınızı ve eski tedavilerinizi kontrol ederim; röntgen yalnızca gerekirse çekilir. Neyin şimdi yapılması gerektiğini, neyin bekleyebileceğini ve neyin sorunsuz olduğunu bilerek ayrılırsınız."),
  t("you have not seen a dentist for a year or more, or something feels different.", "bir yıldır diş hekimine gitmediyseniz ya da bir şeyler farklı geliyorsa.")),
 ("cleaning", t("Cleaning and gum care", "Diş taşı temizliği ve diş eti bakımı"),
  t("Removes the hard tartar that brushing cannot.", "Fırçalamanın çıkaramadığı sert diş taşlarını temizler."),
  t("Tartar sticks to teeth near the gum line and keeps the gums irritated. Scaling lifts it off, and polishing smooths the surface and removes many tea, coffee and tobacco stains.",
    "Diş taşı, diş eti kenarına yapışır ve diş etini sürekli tahriş eder. Temizlik bu taşları kaldırır; cila yüzeyi pürüzsüzleştirir ve çay, kahve, sigara lekelerinin çoğunu giderir."),
  t("your gums bleed, your breath bothers you, or you can feel rough build-up.", "diş etleriniz kanıyorsa, ağız kokusu sizi rahatsız ediyorsa ya da pürüzlü bir birikim hissediyorsanız.")),
 ("fillings", t("Fillings", "Dolgu"),
  t("Repairs a cavity or a chip in a tooth-coloured material.", "Çürüğü veya kırığı diş renginde malzemeyle onarır."),
  t("The decayed part is removed and the tooth is rebuilt in a material matched to its colour. Small cavities often do not hurt, so finding them early usually means a smaller filling.",
    "Çürük kısım temizlenir ve diş, rengine uygun bir malzemeyle yeniden şekillendirilir. Küçük çürükler çoğu zaman ağrımaz; erken fark edilmesi genellikle daha küçük bir dolgu demektir."),
  t("you see a dark spot, food keeps catching, or sweet things sting.", "koyu bir nokta görüyorsanız, yemek takılıyorsa ya da tatlı yerken sızlıyorsa.")),
 ("root-canal", t("Root canal treatment", "Kanal tedavisi"),
  t("Treats infection inside the tooth so you can keep it.", "Dişin içindeki enfeksiyonu tedavi ederek dişi korumayı amaçlar."),
  t("When decay or a crack reaches the nerve, the inside of the tooth is cleaned, shaped and sealed under local anaesthetic. The tooth then needs a filling or a crown to protect it.",
    "Çürük veya çatlak sinire ulaştığında, dişin içi lokal anestezi altında temizlenir, şekillendirilir ve kapatılır. Ardından dişi korumak için dolgu veya kron gerekir."),
  t("a tooth throbs, wakes you at night, or aches long after hot or cold.", "diş zonkluyorsa, gece uyandırıyorsa ya da sıcak-soğuktan sonra uzun süre ağrıyorsa.")),
 ("extractions", t("Extractions and wisdom teeth", "Diş çekimi ve yirmilik dişler"),
  t("For teeth that cannot be saved or keep causing trouble.", "Kurtarılamayan veya sürekli sorun çıkaran dişler için."),
  t("Removing a tooth is a last step, and I will explain the alternatives first. The area is numbed, and you go home with written aftercare. Difficult wisdom teeth may need a referral to an oral surgeon.",
    "Diş çekimi son adımdır; önce diğer seçenekleri anlatırım. Bölge uyuşturulur ve eve yazılı bakım önerileriyle gidersiniz. Zor yirmilik dişlerde çene cerrahına yönlendirme gerekebilir."),
  t("a tooth is badly broken, or the gum behind your last tooth keeps swelling.", "diş ileri derecede kırıksa ya da en arka dişin çevresi sürekli şişiyorsa.")),
 ("crowns", t("Crowns and bridges", "Kron ve köprü"),
  t("Covers a weak tooth or fills a gap.", "Zayıf bir dişi kaplar veya boşluğu kapatır."),
  t("A crown covers and protects a tooth that has lost a lot of its structure. A bridge fills a gap by using the teeth on either side for support.",
    "Kron, yapısının büyük kısmını kaybetmiş bir dişi kaplar ve korur. Köprü, yandaki dişlerden destek alarak boşluğu kapatır."),
  t("a tooth is cracked or heavily filled, or you have a gap you want closed.", "diş çatlaksa, büyük dolguluysa ya da kapatmak istediğiniz bir boşluk varsa.")),
 ("implants", t("Dental implants", "Diş implantı"),
  t("Replaces a missing tooth without using its neighbours.", "Komşu dişlere dokunmadan eksik dişin yerini alır."),
  t("An implant is a small titanium post placed in the jaw bone to hold a new tooth. It is not right for everyone, so we first look at your bone, gums, general health and whether you smoke.",
    "İmplant, yeni dişi taşımak için çene kemiğine yerleştirilen küçük bir titanyum vidadır. Herkese uygun değildir; önce kemik, diş eti, genel sağlık ve sigara kullanımı değerlendirilir."),
  t("you have lost a tooth and want to understand all your options.", "bir dişinizi kaybettiyseniz ve tüm seçenekleri öğrenmek istiyorsanız.")),
 ("dentures", t("Dentures", "Protez"),
  t("Removable teeth when several are missing.", "Birden fazla diş eksikse takıp çıkarılan dişler."),
  t("Partial dentures fill the gaps between your own teeth. Full dentures replace a whole row. Both need a few fitting visits, and small adjustments afterwards are normal.",
    "Bölümlü protezler kendi dişlerinizin arasındaki boşlukları doldurur. Tam protezler bütün bir sıranın yerini alır. Her ikisi de birkaç prova gerektirir; sonrasında küçük düzeltmeler normaldir."),
  t("chewing has become difficult, or an old denture is loose or sore.", "çiğnemek zorlaştıysa ya da eski proteziniz oynuyor veya vuruyorsa.")),
 ("orthodontics", t("Orthodontics and braces", "Ortodonti ve diş teli"),
  t("Straightens teeth and improves how they meet.", "Dişleri düzeltir ve kapanışı iyileştirir."),
  t("Braces use small brackets and a wire to move teeth gradually. Treatment often takes many months, and you wear a retainer afterwards so the teeth do not drift back. Complex bites are referred to a specialist orthodontist.",
    "Diş telleri, küçük braketler ve bir tel yardımıyla dişleri yavaş yavaş hareket ettirir. Tedavi genellikle aylar sürer; dişlerin geri kaymaması için sonrasında pekiştirme apareyi kullanılır. Karmaşık kapanış sorunları ortodonti uzmanına yönlendirilir."),
  t("teeth are crowded, stick out, have gaps, or do not meet well when you bite.", "dişler çapraşık, önde veya aralıklıysa ya da ısırırken iyi kapanmıyorsa.")),
 ("invisalign", t("Invisalign clear aligners", "Invisalign şeffaf plak"),
  t("Straightens teeth with removable clear trays.", "Dişleri takıp çıkarılan şeffaf plaklarla düzeltir."),
  t("Invisalign is a brand of clear aligner. A series of trays moves the teeth in small steps. You take them out to eat and brush, but they only work if you wear them for most of the day. Some bites are better treated with braces.",
    "Invisalign bir şeffaf plak markasıdır. Bir dizi plak dişleri küçük adımlarla hareket ettirir. Yemekte ve fırçalarken çıkarılır, ancak günün büyük bölümünde takılmazsa işe yaramaz. Bazı vakalarda tel tedavisi daha uygundur."),
  t("you want straighter teeth and would rather not have fixed braces.", "daha düzgün dişler istiyor ama sabit tel tercih etmiyorsanız.")),
 ("veneers", t("Veneers", "Lamine (yaprak porselen)"),
  t("Thin covers that change the shape or colour of front teeth.", "Ön dişlerin şeklini veya rengini değiştiren ince kaplamalar."),
  t("A veneer is a thin layer, usually porcelain, bonded to the front of a tooth. Some enamel often has to be removed, which cannot be undone, and veneers may need replacing in time. We look at whitening, bonding or straightening first.",
    "Lamine, dişin ön yüzüne yapıştırılan, genellikle porselen ince bir tabakadır. Çoğu zaman bir miktar mine kaldırılır; bu geri alınamaz ve laminelerin zamanla yenilenmesi gerekebilir. Önce beyazlatma, bonding veya diş düzeltme seçeneklerine bakarız."),
  t("chips, worn edges, shape or deep stains on front teeth bother you.", "ön dişlerdeki kırık, aşınma, şekil veya derin lekeler sizi rahatsız ediyorsa.")),
 ("whitening", t("Teeth whitening (bleaching)", "Diş beyazlatma (bleaching)"),
  t("Lightens natural teeth after a check that they are healthy.", "Sağlıklı olduğu kontrol edildikten sonra doğal dişlerin rengini açar."),
  t("A peroxide gel lightens the colour of natural teeth. It does not change fillings, crowns or veneers, so we plan for those first. Short-lived sensitivity is common.",
    "Peroksit içeren bir jel doğal dişlerin rengini açar. Dolgu, kron ve laminelerin rengini değiştirmez; bu yüzden önce onları planlarız. Kısa süreli hassasiyet sık görülür."),
  t("stains stay after a cleaning and the colour bothers you.", "temizlikten sonra da lekeler kalıyorsa ve renk sizi rahatsız ediyorsa.")),
]

ABOUT = t("""I'm a dentist in Istanbul, currently practising in Şişli. I see patients from all over the world, and many of them are from India, Pakistan and the wider South Asian community.
## Where I trained
I studied dentistry at M. S. Ramaiah University of Applied Sciences in Bengaluru, India, where I earned my Bachelor of Dental Surgery. Training in a busy teaching hospital meant seeing a bit of everything, from fillings and root canals to gum treatment, minor surgery and children's dentistry. I then completed an Advanced Implantology Fellowship, which taught me to look at the whole mouth, and the whole person, before deciding what to do with one tooth.
## Research
Research has been a big part of my training. In oral surgery, I studied cleft palate and voice modulation in children: how a child's speech develops after cleft repair. In oral pathology, I worked on the development of nanotechnology for the diagnosis of oral cancer, where earlier detection can make an enormous difference. I presented this work at national and international conferences, where it was awarded for academic excellence. It taught me to ask what the evidence really says, and to be honest with patients when the answer isn't clear.
## Why language matters
Moving to Istanbul showed me how hard it is to explain a problem in a language you're still learning. Describing pain is difficult enough in your own language. So whether Hindi, Urdu, English or Turkish is easiest for you, use it. I'll explain what I see, what your options are, including leaving things alone, and give you time to decide.
## Outside the clinic
When I'm not at work, you'll probably find me training: boxing, Muay Thai, Brazilian Jiu-Jitsu and wrestling. It keeps me disciplined, patient and calm under pressure, which turns out to be useful in dentistry too.""",
"""İstanbul'da diş hekimiyim ve şu anda Şişli'de çalışıyorum. Dünyanın dört bir yanından hasta görüyorum; bunların birçoğu Hindistan, Pakistan ve daha geniş Güney Asya topluluğundan geliyor.
## Eğitimim
Diş hekimliğini Hindistan'ın Bengaluru şehrindeki M. S. Ramaiah Uygulamalı Bilimler Üniversitesi'nde okudum ve diş hekimliği lisans (BDS) derecemi orada aldım. Yoğun bir eğitim hastanesinde yetişmek, dolgu ve kanal tedavisinden diş eti tedavisine, küçük cerrahi işlemlerden çocuk diş hekimliğine kadar her şeyden biraz görmek demekti. Ardından İleri İmplantoloji Fellowship programını tamamladım; bu program bana tek bir diş için karar vermeden önce ağzın tamamına ve kişinin bütününe bakmayı öğretti.
## Araştırma
Araştırma, eğitimimin önemli bir parçası oldu. Ağız cerrahisi alanında yarık damak ve çocuklarda ses modülasyonunu, yani yarık onarımından sonra çocuğun konuşmasının nasıl geliştiğini inceledim. Oral patoloji alanında ise ağız kanserinin tanısı için nanoteknoloji geliştirilmesi üzerine çalıştım; bu hastalıkta erken teşhis çok büyük fark yaratabilir. Bu çalışmaları ulusal ve uluslararası kongrelerde sundum ve akademik başarı ödülüne layık görüldüler. Bu süreç bana kanıtların gerçekte ne söylediğini sormayı ve cevap net olmadığında hastalarıma bunu dürüstçe söylemeyi öğretti.
## Dil neden önemli
İstanbul'a taşınmak, hâlâ öğrenmekte olduğunuz bir dilde derdinizi anlatmanın ne kadar zor olduğunu gösterdi. Ağrıyı anlatmak kendi dilinizde bile yeterince zor. Bu yüzden Hintçe, Urduca, İngilizce veya Türkçe, hangisi kolayınıza geliyorsa onu konuşun. Ne gördüğümü ve hiçbir şey yapmamak da dahil seçeneklerinizi anlatır, karar vermeniz için size zaman tanırım.
## Klinik dışında
İşte olmadığım zamanlarda büyük ihtimalle antrenmandayım: boks, Muay Thai, Brazilian Jiu-Jitsu ve güreş. Bu sporlar beni disiplinli, sabırlı ve baskı altında sakin tutuyor; bunun diş hekimliğinde de işe yaradığı ortaya çıktı.""")

ABOUT_FACTS = [
 (t("Work", "Çalışma alanı"), t("General dentistry", "Genel diş hekimliği")),
 (t("Where", "Yer"), t("Şişli, Istanbul", "Şişli, İstanbul")),
 (t("Languages", "Diller"), t("English, Hindi, Urdu, Turkish", "İngilizce, Hintçe, Urduca, Türkçe")),
 (t("Degree", "Eğitim"), t("Bachelor of Dental Surgery (BDS), Bengaluru, India", "Diş hekimliği lisansı (BDS), Bengaluru, Hindistan")),
 (t("Further training", "Ek eğitim"), t("Advanced Implantology Fellowship", "İleri İmplantoloji Fellowship programı")),
]

# ---- BLOG: slug pair, question, teaser, body (mini markup), sources ----
POSTS = [
 dict(id="toothache-stopped", slug=t("toothache-went-away", "dis-agrisi-kendiliginden-gecti"),
  q=t("My toothache went away on its own. Am I fine?", "Diş ağrım kendiliğinden geçti. Sorun bitti mi?"),
  d=t("A tooth that suddenly stops hurting is not always good news. Here is why, and what to do.", "Aniden susan bir diş her zaman iyi haber değildir. Nedenini ve ne yapmanız gerektiğini okuyun."),
  b=t("""> Maybe not. If it was a strong, throbbing ache, the nerve may have died, and the infection can still be there.
## Why the pain can stop
The soft centre of a tooth holds its nerve. When decay reaches it, it swells inside a hard shell, and that hurts a lot. If the nerve then dies, the alarm goes quiet. The cause has not gone anywhere.
An abscess can also burst by itself. You may notice a bad taste and then relief. The pressure has gone, but the source of the infection still needs treatment.
## When it may be nothing serious
A quick zing from cold water, or soreness after something hard, can settle. If it comes back, get it looked at.
## What to do
- Book a check-up even if it feels fine now.
- Tell the dentist which tooth it was and what set it off.
- Do not take leftover antibiotics. They do not remove the cause inside the tooth.
## Go to emergency care now
If your face, neck or eye area is swelling, or you have trouble breathing, swallowing or opening your mouth, go to an emergency department or call 112.""",
"""> Bitmemiş olabilir. Güçlü, zonklayan bir ağrıysa sinir ölmüş olabilir ve enfeksiyon hâlâ orada olabilir.
## Ağrı neden durabilir
Dişin yumuşak merkezinde sinir bulunur. Çürük buraya ulaşınca, sert bir kabuğun içinde şişer ve çok ağrır. Sinir ölürse alarm susar. Ama neden ortadan kalkmamıştır.
Apse kendiliğinden de patlayabilir. Kötü bir tat ve ardından rahatlama hissedebilirsiniz. Basınç azalmıştır, ancak enfeksiyonun kaynağının yine de tedavi edilmesi gerekir.
## Ciddi olmayabileceği durumlar
Soğuk suyla gelen kısa bir sızlama ya da sert bir şey ısırdıktan sonraki hassasiyet geçebilir. Tekrarlarsa kontrol ettirin.
## Ne yapmalı
- Şu an iyi hissetseniz bile muayene randevusu alın.
- Hangi diş olduğunu ve ağrıyı neyin başlattığını söyleyin.
- Evde kalan antibiyotikleri kullanmayın. Dişin içindeki nedeni ortadan kaldırmazlar.
## Hemen acile gidin
Yüzünüz, boynunuz veya göz çevreniz şişiyorsa ya da nefes almakta, yutmakta veya ağzınızı açmakta zorlanıyorsanız acil servise gidin veya 112'yi arayın."""),
  s=[("HSE: Dental abscess", "https://www.hse.ie/conditions/dental-abscess/"), ("Patient.info: Dental abscess", "https://patient.info/health/dental-abscess")]),
 dict(id="scaling-loose", slug=t("does-teeth-cleaning-loosen-teeth", "dis-tasi-temizligi-disleri-sallar-mi"),
  q=t("Does teeth cleaning make your teeth loose?", "Diş taşı temizliği dişleri sallar mı?"),
  d=t("Almost every family has someone who says so. What is really happening after a scaling.", "Hemen her ailede bunu söyleyen biri vardır. Temizlikten sonra gerçekte ne oluyor?"),
  b=t("""> No. Gum disease is what loosens teeth. Cleaning removes the tartar that was hiding it.
## So why do teeth feel different afterwards?
When tartar builds up for years, it fills the spaces between teeth and can act like cement. Take it away and you feel the real gaps again. If gum disease has already damaged the bone, a tooth can feel a little wobbly once that cement is gone.
After a deep cleaning, slight movement can also happen while the gums heal. It should settle as they tighten again.
## What about sensitivity?
Cold may sting for a few days, because areas that were covered are now open. Tell your dentist if it does not fade.
## What happens if you avoid it
Tartar holds bacteria against the gum. Over time the gum and bone can pull back, and that is how teeth become loose for good.
## How often do you need it?
There is no single number. It depends on your gums, how fast you build tartar, smoking and conditions such as diabetes. Ask for an interval that fits you.""",
"""> Hayır. Dişleri sallayan şey diş eti hastalığıdır. Temizlik, bunu gizleyen diş taşını kaldırır.
## Peki dişler sonrasında neden farklı gelir?
Diş taşı yıllarca biriktiğinde dişlerin arasını doldurur ve çimento gibi davranabilir. Kaldırılınca gerçek boşlukları yeniden hissedersiniz. Diş eti hastalığı kemiğe zaten zarar vermişse, o çimento gidince diş biraz oynuyor gibi gelebilir.
Derin temizlikten sonra diş etleri iyileşirken de hafif hareket olabilir. Diş etleri sıkılaştıkça geçmesi beklenir.
## Ya hassasiyet?
Önceden kapalı olan bölgeler açığa çıktığı için soğuk birkaç gün sızlatabilir. Azalmazsa hekiminize söyleyin.
## Yaptırmazsanız ne olur
Diş taşı bakterileri diş etine yapışık tutar. Zamanla diş eti ve kemik çekilebilir; dişler asıl böyle kalıcı olarak sallanır.
## Ne sıklıkla gerekir?
Tek bir sayı yok. Diş etlerinize, taşın ne kadar hızlı oluştuğuna, sigaraya ve diyabet gibi durumlara bağlıdır. Size uygun aralığı sorun."""),
  s=[("Cleveland Clinic: Scaling and root planing", "https://my.clevelandclinic.org/health/treatments/23983-tooth-scaling-and-root-planing"), ("ADA MouthHealthy: Scaling and root planing", "https://ada.org/sitecore/content/ADA-Organization/ADA/MouthHealthy/home/all-topics-a-z/scaling-and-root-planing")]),
 dict(id="root-canal-pain", slug=t("does-a-root-canal-hurt", "kanal-tedavisi-acitir-mi"),
  q=t("Does a root canal hurt as much as people say?", "Kanal tedavisi söylendiği kadar acıtır mı?"),
  d=t("The pain in the stories usually belongs to the infection, not the treatment.", "Anlatılan ağrı çoğu zaman tedaviye değil, enfeksiyona aittir."),
  b=t("""> For most people, no. The area is numbed, and it usually feels closer to having a filling.
## Where the bad reputation comes from
People arrive after nights of throbbing pain and remember the whole week as "the root canal". In most cases that pain came from the infection inside the tooth. The treatment is there to end it.
## What you will feel
A small pinch from the injection, then pressure and vibration, and a tired jaw from keeping your mouth open. A very inflamed tooth can be harder to numb. If you feel pain, raise your hand and we stop and add more anaesthetic.
## Afterwards
Mild soreness for a few days is normal, especially when biting. Call your dentist if pain gets worse, or if swelling appears.
## Is pulling the tooth easier?
It can sound simpler, but it leaves a gap you may want to fill later. If the tooth can be saved, it is worth hearing both options before you choose.""",
"""> Çoğu kişi için hayır. Bölge uyuşturulur ve genellikle dolgu yaptırmaya benzer.
## Kötü ünü nereden geliyor
İnsanlar günlerce süren zonklamanın ardından gelir ve bütün haftayı "kanal tedavisi" olarak hatırlar. Çoğu durumda o ağrı dişin içindeki enfeksiyondan kaynaklanır. Tedavi onu bitirmek içindir.
## Ne hissedersiniz
İğnede küçük bir batma, sonra basınç ve titreşim, bir de ağzı açık tutmaktan yorulan bir çene. Çok iltihaplı bir dişi uyuşturmak daha zor olabilir. Ağrı hissederseniz elinizi kaldırın; durur ve anesteziyi artırırız.
## Sonrasında
Özellikle ısırırken birkaç gün hafif hassasiyet normaldir. Ağrı artarsa veya şişlik olursa hekiminizi arayın.
## Çektirmek daha mı kolay?
Daha basit gelebilir, ama sonradan doldurmak isteyebileceğiniz bir boşluk bırakır. Diş kurtarılabiliyorsa karar vermeden önce iki seçeneği de dinlemeye değer."""),
  s=[("American Association of Endodontists: Myths about root canals", "https://www.aae.org/patients/root-canal-treatment/myths-root-canals/"), ("AAE: Root canal explained", "https://www.aae.org/patients/root-canal-treatment/what-is-a-root-canal/root-canal-explained")]),
 dict(id="knocked-out", slug=t("knocked-out-tooth-what-to-do", "yerinden-cikan-dis-ne-yapmali"),
  q=t("My tooth got knocked out. What do I do right now?", "Dişim yerinden çıktı. Şu an ne yapmalıyım?"),
  d=t("The next few minutes matter. Read this before you need it.", "Önümüzdeki birkaç dakika önemli. İhtiyacınız olmadan önce okuyun."),
  b=t("""> If it is an adult tooth, put it back in its socket, or keep it in milk, and get to a dentist immediately.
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
## Go to a hospital first
If there was a blow to the head with fainting, vomiting or confusion, or bleeding that will not stop, call 112 or go to an emergency department.""",
"""> Kalıcı bir dişse yuvasına geri yerleştirin ya da sütün içinde tutun ve hemen bir diş hekimine gidin.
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
## Önce hastaneye gidin
Başa darbe ile birlikte bayılma, kusma veya bilinç bulanıklığı ya da durmayan kanama varsa 112'yi arayın veya acil servise gidin."""),
  s=[("NHS: Knocked-out tooth", "https://www.nhs.uk/conditions/knocked-out-tooth/"), ("Better Health Channel: Dental injuries", "https://www.betterhealth.vic.gov.au/health/conditionsandtreatments/dental-injuries")]),
 dict(id="chai-teeth", slug=t("what-tea-does-to-your-teeth", "cay-dislere-ne-yapar"),
  q=t("I drink five teas a day. What is it doing to my teeth?", "Günde beş bardak çay içiyorum. Dişlerime ne oluyor?"),
  d=t("Chai or çay, the tea itself is not the main problem.", "Çayın kendisi asıl sorun değil."),
  b=t("""> The tea stains. The sugar is what can cause decay, especially if you sip it all day.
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
Hot fruit teas can be acidic enough to wear enamel if you drink them often between meals, even without sugar.""",
"""> Çay leke yapar. Çürüğe yol açabilen ise şekerdir, özellikle gün boyu yudumluyorsanız.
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
Sıcak meyve çayları, şekersiz bile olsa, öğün aralarında sık içildiğinde mineyi aşındıracak kadar asitli olabilir."""),
  s=[("Dentistry.co.uk: Sugary tea warning", "https://dentistry.co.uk/2007/07/06/sugary-tea-warning/"), ("King's College London: Hot fruit teas and tooth erosion", "https://www.kcl.ac.uk/news/sipping-hot-fruit-teas-can-lead-to-tooth-erosion")]),
 dict(id="bleeding-gums", slug=t("gums-bleed-when-brushing", "fircalarken-dis-eti-kanamasi"),
  q=t("My gums bleed when I brush. Should I stop brushing there?", "Fırçalarken diş etim kanıyor. Orayı fırçalamayı bırakmalı mıyım?"),
  d=t("Stopping feels sensible. It usually makes things worse.", "Bırakmak mantıklı gelir. Genellikle durumu kötüleştirir."),
  b=t("""> No. Keep brushing gently. Bleeding usually means that spot needs more cleaning, not less.
## Why gums bleed
Plaque collects along the gum line and irritates it. The gum becomes red and swollen, and bleeds when touched. This early stage is called gingivitis, and good cleaning can usually reverse it.
## What to do at home
- Use a soft brush and small, gentle movements where the tooth meets the gum.
- Clean between your teeth every day with floss or small brushes.
- Use fluoride toothpaste twice a day. Spit, do not rinse.
## When to see a dentist
If bleeding is regular, or has not improved after a week or two of careful cleaning, book a check-up. Come sooner if teeth feel loose, gums are pulling back or there is pus. Gum disease often does not hurt, so do not wait for pain.
## Other causes
Pregnancy, blood-thinning medicines, diabetes and some other conditions can make gums bleed more. Tell your dentist about them, and never stop a prescribed medicine on your own.""",
"""> Hayır. Nazikçe fırçalamaya devam edin. Kanama genellikle o bölgenin daha az değil, daha çok temizliğe ihtiyacı olduğunu gösterir.
## Diş eti neden kanar
Plak diş eti kenarında birikir ve onu tahriş eder. Diş eti kızarır, şişer ve dokununca kanar. Bu erken evreye gingivit denir ve iyi temizlikle genellikle geri döner.
## Evde ne yapmalı
- Yumuşak bir fırçayla, dişin diş etiyle birleştiği yerde küçük ve nazik hareketler yapın.
- Her gün diş ipi veya arayüz fırçasıyla dişlerin arasını temizleyin.
- Günde iki kez florürlü macun kullanın. Tükürün, ağzınızı çalkalamayın.
## Ne zaman diş hekimine gitmeli
Kanama düzenliyse ya da bir iki haftalık dikkatli temizliğe rağmen azalmadıysa randevu alın. Dişler sallanıyorsa, diş eti çekiliyorsa veya irin varsa daha erken gelin. Diş eti hastalığı çoğu zaman ağrımaz; ağrıyı beklemeyin.
## Diğer nedenler
Hamilelik, kan sulandırıcılar, diyabet ve bazı başka durumlar kanamayı artırabilir. Hekiminize bunları söyleyin ve reçeteli bir ilacı asla kendiliğinizden bırakmayın."""),
  s=[("NHS: Gum disease", "https://www.nhs.uk/conditions/gum-disease/"), ("Healthdirect: Gingivitis", "https://www.healthdirect.gov.au/conditions/mouth-and-tooth-diseases/gingivitis")]),
 dict(id="wisdom-teeth", slug=t("do-wisdom-teeth-need-to-come-out", "yirmilik-dis-cekilmeli-mi"),
  q=t("Do my wisdom teeth really have to come out?", "Yirmilik dişlerimi gerçekten çektirmem gerekiyor mu?"),
  d=t("Having them is not a reason to remove them.", "Var olmaları, çekilmeleri için bir neden değildir."),
  b=t("""> Not if they are healthy and causing no trouble. Many can stay and simply be checked.
## When they can stay
If a wisdom tooth has come through, can be cleaned and is not harming anything, leaving it alone is often the right answer. UK guidance advises against removing impacted wisdom teeth that are free of disease.
## When removal makes sense
- The gum around it keeps getting infected.
- It has decay that cannot be sensibly repaired.
- It is damaging the tooth in front.
- There is a cyst or other disease around it.
## Will they push my front teeth crooked?
This is a common worry, but crowding of the front teeth has many causes. Removing wisdom teeth only to prevent crowding is not well supported.
## How to decide
An examination, and an X-ray if needed, shows how the tooth sits. Ask two questions: what is this tooth doing wrong now, and what happens if we wait? Guidance differs between countries, so it is fine to ask for a second opinion.""",
"""> Sağlıklıysa ve sorun çıkarmıyorsa hayır. Birçoğu yerinde kalabilir ve yalnızca takip edilir.
## Ne zaman kalabilir
Yirmilik diş sürmüşse, temizlenebiliyorsa ve hiçbir şeye zarar vermiyorsa, dokunmamak çoğu zaman doğru karardır. Birleşik Krallık rehberi, hastalık bulunmayan gömülü yirmilik dişlerin çekilmemesini önerir.
## Çekim ne zaman mantıklı
- Çevresindeki diş eti sürekli iltihaplanıyorsa.
- Makul şekilde onarılamayacak bir çürük varsa.
- Önündeki dişe zarar veriyorsa.
- Çevresinde kist veya başka bir hastalık varsa.
## Ön dişlerimi çarpıtır mı?
Yaygın bir endişedir, ancak ön dişlerdeki çapraşıklığın birçok nedeni vardır. Yalnızca çapraşıklığı önlemek için yirmilik diş çekmek yeterince desteklenmemektedir.
## Nasıl karar verilir
Muayene ve gerekirse röntgen, dişin konumunu gösterir. İki soru sorun: Bu diş şu an ne sorun çıkarıyor ve beklersek ne olur? Öneriler ülkeden ülkeye değişir; ikinci bir görüş istemek gayet normaldir."""),
  s=[("NICE: Guidance on the extraction of wisdom teeth", "https://www.nice.org.uk/guidance/TA1"), ("NHS: Wisdom tooth removal", "https://www.nhs.uk/tests-and-treatments/wisdom-tooth-removal/")]),
 dict(id="whitening-enamel", slug=t("does-whitening-ruin-teeth", "dis-beyazlatma-zararli-mi"),
  q=t("Will whitening ruin my teeth?", "Diş beyazlatma dişlerime zarar verir mi?"),
  d=t("What is normal, what is not, and why charcoal is not a shortcut.", "Ne normal, ne değil ve kömür neden kestirme yol değil."),
  b=t("""> Done properly on healthy teeth, it is generally considered safe. Temporary sensitivity is the most common side effect.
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
## And charcoal?
It works by rubbing the surface, so it cannot lighten the tooth itself. There is not enough evidence that it is safe or that it works.""",
"""> Sağlıklı dişlerde doğru yapıldığında genel olarak güvenli kabul edilir. En sık yan etki geçici hassasiyettir.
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
## Ya kömür?
Yüzeyi ovarak çalışır, dolayısıyla dişin kendi rengini açamaz. Güvenli veya etkili olduğuna dair yeterli kanıt yoktur."""),
  s=[("American Dental Association: Whitening", "https://www.ada.org/resources/ada-library/oral-health-topics/whitening"), ("Cleveland Clinic: Is teeth whitening safe?", "https://health.clevelandclinic.org/is-teeth-whitening-safe/")]),
]

LANG_FAQ = [
 (t("Is there an Indian-trained dentist in Istanbul?", "İstanbul'da Hindistan'da eğitim almış bir diş hekimi var mı?"),
  t("Yes. I studied dentistry in Bengaluru, India, and did a fellowship in implantology there. I now see patients in Şişli, on the European side of Istanbul.", "Evet. Diş hekimliğini Hindistan'ın Bengaluru şehrinde okudum ve orada implantoloji fellowship programına katıldım. Şimdi İstanbul'un Avrupa yakasında, Şişli'de hasta görüyorum.")),
 (t("Which languages do you speak?", "Hangi dilleri konuşuyorsunuz?"),
  t("English, Hindi, Urdu and Turkish. Use whichever is easiest for you to describe what is wrong.", "İngilizce, Hintçe, Urduca ve Türkçe. Sorununuzu hangisiyle daha kolay anlatıyorsanız onu kullanın.")),
 (t("Can I have the whole appointment in Hindi or Urdu?", "Randevunun tamamı Hintçe veya Urduca olabilir mi?"),
  t("Yes. I can take your history, explain the examination and go through your options in Hindi, Urdu, English or Turkish.", "Evet. Öykünüzü almayı, muayeneyi açıklamayı ve seçenekleri anlatmayı Hintçe, Urduca, İngilizce veya Türkçe yapabilirim.")),
 (t("I am a student or new in Istanbul. What should I bring?", "Öğrenciyim ya da İstanbul'da yeniyim. Yanımda ne getirmeliyim?"),
  t("Bring your ID or passport, a list of your medicines and allergies, and any X-rays or dental records you have, even photos on your phone.", "Kimlik veya pasaportunuzu, ilaç ve alerji listenizi ve varsa röntgen ya da diş kayıtlarınızı getirin; telefonunuzdaki fotoğraflar da olur.")),
 (t("Are you a medical doctor?", "Tıp doktoru musunuz?"),
  t("No, I am a dentist. I can help with teeth, gums and mouth problems. For anything else, please see a physician.", "Hayır, diş hekimiyim. Diş, diş eti ve ağız sorunlarında yardımcı olabilirim. Diğer konular için lütfen bir tıp doktoruna başvurun.")),
]
HI = ("हिन्दी बोलने वाले डेंटिस्ट, इस्तांबुल", ["नमस्ते, मैं डॉ. ताहा हूँ। मैंने भारत के बेंगलुरु में डेंटिस्ट्री की पढ़ाई की है और अब इस्तांबुल के शिशली इलाके में मरीज़ देखता हूँ।", "दाँत में दर्द हो, मसूड़ों से खून आता हो या बस चेक-अप कराना हो, आप अपनी बात हिन्दी में बता सकते हैं। मैं जाँच और इलाज के विकल्प भी हिन्दी में समझाऊँगा।"])
UR = ("استنبول میں اردو بولنے والے ڈینٹسٹ", ["السلام علیکم، میں ڈاکٹر طہٰ ہوں۔ میں نے بھارت کے شہر بنگلورو سے ڈینٹسٹری کی تعلیم حاصل کی ہے اور اب استنبول کے علاقے شیشلی میں مریض دیکھتا ہوں۔", "دانت میں درد ہو، مسوڑھوں سے خون آتا ہو یا صرف معائنہ کروانا ہو، آپ اپنی بات اردو میں بتا سکتے ہیں۔ میں معائنہ اور علاج کے راستے بھی اردو میں سمجھاؤں گا۔"])

PRIVACY = t("""## Who is responsible
Dr Taha Sıddıkuı, Istanbul, is the data controller for appointment messages sent from this website. Contact: WhatsApp +90 546 908 54 74.
## What is collected
This website has no forms and does not collect your details itself. When you tap "Book an appointment", WhatsApp opens with a short greeting, and you decide what to send. That is usually your name, your phone number and what is bothering you. What is bothering you is health information, so please send only what is needed to arrange a visit, and no ID numbers, X-rays or detailed medical records.
## Why
Only to answer your message and arrange an appointment. It is not used for advertising.
## Where it goes
Messages are sent and kept through WhatsApp, which is covered by WhatsApp's own terms and may store data outside Türkiye. If you join the Daat ki Baat WhatsApp group, other members can see your phone number and anything you post there. This website is hosted by Hostinger. Fonts on this site load from Google, which receives your IP address when they do.
## How long
Only as long as needed to deal with your message. You can ask for it to be deleted at any time.
## Your rights
Under Article 11 of the Turkish Personal Data Protection Law (KVKK, No. 6698) you can ask what is held about you, have it corrected or deleted, withdraw your consent, and object to its use. You can also complain to the Personal Data Protection Authority.""",
"""## Veri sorumlusu
Bu web sitesinden gönderilen randevu mesajları için veri sorumlusu Dr Taha Sıddıkuı, İstanbul'dur. İletişim: WhatsApp +90 546 908 54 74.
## Hangi veriler toplanır
Bu sitede form yoktur ve site bilgilerinizi kendisi toplamaz. "Randevu alın" düğmesine dokunduğunuzda WhatsApp kısa bir selamlama mesajıyla açılır; ne göndereceğinize siz karar verirsiniz. Bu genellikle adınız, telefon numaranız ve sizi rahatsız eden sorundur. Sorununuz sağlık verisidir; lütfen yalnızca randevu ayarlamak için gerekeni gönderin, kimlik numarası, röntgen veya ayrıntılı sağlık kaydı göndermeyin.
## Amaç
Yalnızca mesajınızı yanıtlamak ve randevu ayarlamak. Reklam amacıyla kullanılmaz.
## Veriler nereye gider
Mesajlar WhatsApp üzerinden gönderilir ve saklanır; WhatsApp'ın kendi koşullarına tabidir ve veriler Türkiye dışında saklanabilir. Daat ki Baat WhatsApp grubuna katılırsanız, diğer üyeler telefon numaranızı ve orada paylaştıklarınızı görebilir. Bu site Hostinger tarafından barındırılır. Sitedeki yazı tipleri Google'dan yüklenir ve bu sırada IP adresiniz Google'a iletilir.
## Saklama süresi
Yalnızca mesajınızla ilgilenmek için gereken süre boyunca. Dilediğiniz zaman silinmesini isteyebilirsiniz.
## Haklarınız
6698 sayılı KVKK'nın 11. maddesi kapsamında hakkınızda hangi verilerin tutulduğunu öğrenebilir, düzeltilmesini veya silinmesini isteyebilir, rızanızı geri çekebilir ve kullanımına itiraz edebilirsiniz. Kişisel Verileri Koruma Kurumu'na şikâyette de bulunabilirsiniz.""")
