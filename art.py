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
