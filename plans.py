"""Treatment plans shown on the home page and the plans page. Edit names, items and percentages here."""
def t(en, tr): return {"en": en, "tr": tr}

SHOW_SAVINGS = True   # False hides every saving and "% off" line on the site

_SCALE = t("2 × scaling and polish", "2 × diş taşı temizliği")
_WHITE = t("In-office whitening", "Klinikte beyazlatma")
_DESENS = t("Desensitising treatment", "Hassasiyet tedavisi")
_CHECK = t("Unlimited consultations and check-ups", "Sınırsız muayene")
_OPG = t("1 panoramic X-ray (OPG)", "1 panoramik röntgen")
_XRAY = t("X-rays when needed", "Gerektiğinde röntgen")
_SAME = t("Same-day emergency visit", "Aynı gün acil randevu")
_FILL2 = t("2 fillings or 1 root canal", "2 dolgu veya 1 kanal tedavisi")

# saves: percentage saved against normal prices for 1, 2, 3, 4 and 5 people. No prices are kept here or shown on the site.
PLANS = [
 dict(id="regular", name=t("Regular", "Regular"), off=7, tag=None,
      items=[_SCALE, _FILL2, _CHECK, _OPG, _XRAY],
      saves=[37, 46, 49, 50, 51]),
 dict(id="gold", name=t("Gold", "Gold"), off=10, tag=None,
      items=[_SCALE, _FILL2, _WHITE, _DESENS, _CHECK, _OPG, _XRAY, _SAME],
      saves=[44, 51, 54, 55, 56]),
 dict(id="premium", name=t("Premium", "Premium"), off=15, tag=t("Most complete", "En kapsamlı"),
      items=[_SCALE, t("4 fillings or 2 root canals", "4 dolgu veya 2 kanal tedavisi"), _WHITE, _DESENS, _CHECK, _OPG, _XRAY, _SAME, t("Fluoride for children", "Çocuklara florür")],
      saves=[47, 50, 53, 54, 55]),
]
