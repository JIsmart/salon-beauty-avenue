"""Rebuild the Services section of index.html from the data below.

Run:  python tools/build_services.py
Edits the block between <!-- SERVICES:START --> and <!-- SERVICES:END --> in index.html.

Each service has a list of photos. A photo is (image path, source):
  - source "ig:<post id>"  = her own Instagram post (no label, links to the post)
  - source "px:<photo id>" = free Pexels stock photo (labeled "Example photo", links to Pexels)
Her own photos go first. Swap in new ones by editing the lists and re-running.
"""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOK = "https://book.squareup.com/appointments/bw7u2a21fih5d3/location/LQDZ6F1DPQ48B/services"

def ig(img, post): return (img, "ig:" + post)
def px(name, pid): return (f"images/cards/{name}.jpg", f"px:{pid}")

CATS = [
    ("cut", "Cut &amp; Style", [
        ("Women's Cut", "$50+", "30 min+",
         "A haircut and style. Tell her how you like to wear your hair and she shapes the cut to suit your face.",
         '<ul class="opts"><li>Women\'s Cut <b>$60</b> &middot; 1 hr</li><li>Thick hair <b>$75</b> &middot; 1 hr 15 min</li><li>Kids\' Cut <b>$50</b> &middot; 30 min</li></ul>',
         [ig("images/card-butterfly-cut.jpg", "DQxw37iDOrv"), ig("images/cards/cut-layered-bob.jpg", "CctaxEZJXUy"),
          ig("images/cards/cut-long-layers.jpg", "DNQfkH0OqqT"), ig("images/cards/cut-cascade.jpg", "DB__QWnSPSa"),
          ig("images/cards/cut-pixie.jpg", "DC9ZkLxRIK1"), ig("images/cards/cut-layers.jpg", "DC9mmj9RpwG")]),
        ("Wash &amp; Style", "$50", "1 hr",
         "Hair washed, conditioned and blow-dried smooth or styled. No cut. Nice before an event, or just to treat yourself.", "",
         [ig("images/card-blowout.jpg", "DEKkicaRUEp"), px("px-blowout-1", 17164030),
          px("px-blowout-2", 13714794), px("px-blowout-3", 7273415)]),
        ("Updos", "Price varies", "1 hr 30 min",
         "Hair put up and pinned into a formal style for a wedding, prom or party. Bring a photo of a look you like.", "",
         [ig("images/card-updo-wedding.jpg", "CZnLbxApdVA"), ig("images/bridal-braid.jpg", "Cc_egPgJwez")]),
        ("Deep Mask", "$40", "1 hr",
         "A rich conditioning treatment left on the hair to repair dryness and damage. Hair feels softer and looks shinier.", "",
         [px("px-mask-1", 23349900), px("px-mask-2", 7755473), px("px-mask-3", 5468645)]),
    ]),
    ("color", "Color", [
        ("Virgin Color", "$135", "2 hr 30 min",
         "Coloring hair that has never been dyed before, all over, from roots to ends.", "",
         [ig("images/cards/color-warm-brown.jpg", "DCkZuvhSZ1H"), ig("images/cards/color-refresh.jpg", "DAg3LqnSxmy"),
          px("px-color-1", 8468125)]),
        ("Root Touch-Up", "$90", "1 hr 30 min",
         "When your roots have grown out in a different color, this colors only the new growth so it matches the rest of your hair again.", "",
         [ig("images/card-root-touch-up.jpg", "C7hKPijxnCc"), px("px-color-2", 2799605)]),
        ("Toner Only", "$75", "1 hr",
         'A gloss over hair that is already blonde or lightened. Takes away yellow or orange ("brassy") tones and adds shine. No lightening.', "",
         [ig("images/icy-blonde.jpg", "DXy8ahPMb95"), ig("images/cards/toner-vanilla.jpg", "C4qB4fmL0ck"),
          px("px-toner-1", 11690875), px("px-toner-2", 7440057)]),
        ("Toner with Highlights", "$35", "30 min",
         "The same gloss, added on to a highlights appointment to fine-tune the final shade. Book it together with highlights.", "",
         [ig("images/cards/tonerhl-baby.jpg", "DAEifNFy2Cn"), ig("images/cards/tonerhl-shine.jpg", "DAB_xEyS9Ag"),
          px("px-foils-1", 8468038)]),
        ("Partial Highlights", "$120", "2 hr",
         "Lighter strands added only on top and around the face, where they show most. Less time and cost than a full head.", "",
         [ig("images/card-partial-highlights.jpg", "C69_zMqN9og"), px("px-foils-2", 8468126)]),
        ("Highlights", "$175", "2 hr",
         "Lighter strands woven in all over the head with foils, for an overall brighter look.", "",
         [ig("images/card-full-highlights.jpg", "DPm3N7SDPS0"), ig("images/cards/hl-cool-blond.jpg", "DDOC9RqRSKf"),
          ig("images/cards/hl-dimensions.jpg", "DCYCi7-x0we"), ig("images/cards/hl-fresh-cut.jpg", "DC34-b6Rjay")]),
        ("Balayage", "$175", "3 hr",
         "Lightening painted on by hand: darker near the roots, brighter toward the ends. Grows out softly with no hard line, so you can go longer between visits.", "",
         [ig("images/card-brunette-balayage.jpg", "DTxdlqxDL3z"), ig("images/cards/bal-sunkissed.jpg", "DOcNqmRDP30"),
          ig("images/cards/bal-golden.jpg", "DNS6jArRmuI"), ig("images/cards/bal-chocolate.jpg", "DMeEgFhSK8z"),
          ig("images/cards/bal-lived-in.jpg", "DYTBPWVsEik")]),
        ("Air Touch Highlights", "$175", "3 hr",
         "A balayage-style method that uses a blow dryer to pick out only the finest strands, for a very soft, seamless blend.", "",
         [ig("images/card-air-touch.jpg", "C_vX2O3xHEZ")]),
        ("Money Piece", "$60", "30 min",
         "Two bright strands at the front that frame your face. A small change that brightens your whole look.", "",
         [px("px-money-1", 13565226), px("px-money-2", 11250173), px("px-money-3", 9331278)]),
        ("Lowlights", "Price varies", "1 hr 50 min",
         "Darker strands woven in to add depth, often when hair has become too light or looks flat.", "",
         [ig("images/card-dimensional-highlights.jpg", "DXx98b_Mftx"), ig("images/cards/low-high-n-low.jpg", "DE3jDxux3Pg")]),
    ]),
    ("brows", "Brows &amp; Wax", [
        ("Eyebrow Lamination", "$80", "1 hr",
         "A treatment that sets your brow hairs brushed upward, so brows look fuller and neater for several weeks.", "",
         [px("px-lamination-1", 5177990), px("px-lamination-2", 8558247), px("px-lamination-3", 8129902)]),
        ("Eyebrow Tint", "$20", "30 min",
         "Dyes your brow hairs a little darker so they look defined without makeup.", "",
         [px("px-tint-1", 5178001), px("px-tint-2", 5177993), px("px-tint-3", 5177991)]),
        ("Eyebrow Wax", "$35", "30 min",
         "Unwanted hair around the brows removed with warm wax, then shaped.", "",
         [px("px-browwax-3", 5178009), px("px-browwax-2", 6135628)]),
        ("Chin Wax", "$35", "30 min",
         "Chin hair removed with warm wax. Quick and gentle.", "",
         [px("px-chinwax-1", 33607399), px("px-chinwax-2", 14095411), px("px-chinwax-3", 14256891)]),
    ]),
    ("perm", "Perm", [
        ("Perm", "$200", "2 hr 30 min",
         "A treatment that gives straight hair lasting curls or waves.", "",
         [ig("images/card-perm-before-after.jpg", "Cwqsq80pNWt"), ig("images/perm-curls.jpg", "CvqZG_KpHof"),
          ig("images/cards/perm-curls-2.jpg", "Csmvi0zpXTH")]),
        ("Partial Perm", "$125", "1 hr",
         "A perm on just one area, such as the top for lift or the ends for bounce.", "",
         [px("px-pperm-1", 8467981), px("px-pperm-2", 5240296)]),
    ]),
]


def slide(name, img, src):
    kind, ref = src.split(":", 1)
    if kind == "ig":
        href = f"https://www.instagram.com/p/{ref}/"
        alt = f"{name} by Farangis"
        tag = ""
    else:
        href = f"https://www.pexels.com/photo/{ref}/"
        alt = f"Example photo (Pexels) for {name}"
        tag = '<span class="tag">Example photo</span>'
    return (f'<a class="slide" href="{href}" target="_blank" rel="noopener">'
            f'<img src="{img}" alt="{html.escape(alt)}" width="600" height="800" loading="lazy">{tag}</a>')


def card(name, price, time, desc, extra, photos):
    plain = html.unescape(name)
    slides = "".join(slide(plain, img, src) for img, src in photos)
    nav = ""
    if len(photos) > 1:
        dots = "".join("<i></i>" for _ in photos)
        nav = (f'<button class="nav prev" type="button" aria-label="Previous {html.escape(plain)} photo">&#8249;</button>'
               f'<button class="nav next" type="button" aria-label="Next {html.escape(plain)} photo">&#8250;</button>'
               f'<span class="dots" aria-hidden="true">{dots}</span>')
    return (f'            <li class="svc"><div class="svc-media"><div class="slides" tabindex="0" '
            f'aria-label="{html.escape(plain)}: {len(photos)} photo{"s" if len(photos) > 1 else ""}">{slides}</div>{nav}</div>'
            f'<div class="svc-body"><div class="svc-main"><h4>{name}</h4><p>{html.escape(desc, quote=False)}</p>{extra}</div>'
            f'<div class="svc-meta"><span class="price">{price}</span><span class="time">{time}</span>'
            f'<a class="btn btn-gold btn-sm" href="{BOOK}" target="_blank" rel="noopener">Book<span class="sr"> {html.escape(plain)}</span></a>'
            f'</div></div></li>')


def build():
    out = []
    for cid, title, items in CATS:
        out.append(f'        <div class="cat" id="cat-{cid}">\n          <h3 class="cat-title">{title}</h3>\n          <ul class="svc-list">')
        out += [card(*it) for it in items]
        out.append('          </ul>\n        </div>')
    return "\n".join(out)


def main():
    p = ROOT / "index.html"
    s = p.read_text(encoding="utf-8")
    a = s.index("<!-- SERVICES:START -->") + len("<!-- SERVICES:START -->")
    b = s.index("        <!-- SERVICES:END -->")
    s = s[:a] + "\n" + build() + "\n" + s[b:]
    p.write_text(s, encoding="utf-8")
    missing = [img for _, _, items in CATS for it in items for img, _ in it[5] if not (ROOT / img).exists()]
    n = sum(len(it[5]) for _, _, items in CATS for it in items)
    print(f"services: {sum(len(i) for _, _, i in CATS)}, photos: {n}, missing files: {missing}")


if __name__ == "__main__":
    main()
