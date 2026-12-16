# Salon Beauty Avenue: website mockup

A one-page site for Salon Beauty Avenue (Loveland, OH), built to replace the look of the
current Square page. **Booking stays on Square.** Every Book button opens the salon's existing
Square booking page:

https://book.squareup.com/appointments/bw7u2a21fih5d3/location/LQDZ6F1DPQ48B/services

(Found Dec 16, 2026 by clicking "Book now" on https://salon-beauty-avenue-inc.square.site/.)

Plain HTML, CSS and a little JavaScript. No framework and no build step.

```
index.html      the page
css/style.css   styles (plum, rose and gold)
js/main.js      open/closed status, today's hours, category chips, photo carousels
tools/build_services.py   generates the 20 service cards
images/         her Instagram photos; images/cards/px-* are labeled Pexels examples
```

Full write-up of the work: [WORK_SUMMARY.md](WORK_SUMMARY.md).

To preview it, double-click `index.html`.

---

## Owner checklist (before launch)

**Confirm these facts:**

- [ ] **Address.** The mockup uses the Square address, *878 Augusta Blvd, Loveland, OH 45140*.
      Another listing shows *10794 Montgomery Rd, Cincinnati, OH*, and **her Instagram bio
      (Dec 16, 2026) says "Salon Bastille, Montgomery"**, so she may have moved. Which one is correct?
- [ ] **Hours.** The site now shows Mon to Fri 9 AM to 3 PM, Sat 9 AM to 5 PM, Sun closed.
      Wednesday was "closed" in the first listing, but Square showed "Open until 3:00 pm" on
      Wednesday Dec 16, 2026, so it was changed. Square also has a hidden hours block that says
      Mon to Sat 9 AM to 5 PM. Confirm the real hours with her. If they change, update both the
      table in `index.html` and `HOURS` in `js/main.js`.
- [ ] **Instagram.** The Square page links to `instagram.com/salon_beauty_avenue_`. The brief
      also lists `instagram.com/farangisis`. The mockup uses the Square one. Which should it be?
- [ ] **Email.** The site shows `ismatifarangis@gmail.com`, a personal Gmail address. A
      business address such as hello@salonbeautyavenue.com is worth considering, but it has
      not been changed.

**Send these:**

- [x] Gallery: 6 photos taken from her own Instagram (@salon_beauty_avenue_) reel covers,
      cropped to 4:5. Each one links to its post. Check that she's happy with the picks and crops,
      and that the clients in them are OK with appearing on the website. To swap a photo, replace
      the file in `images/` and keep the same name.
- [ ] **About photo:** the site uses her Instagram post of herself outside Paul Mitchell The School,
      Cincinnati, holding certificates (post CRG2QsHHhNK). Confirm she likes it, or send a salon portrait.
- [ ] **Perm and Updos photos were picked by looking at the images**, because the captions don't say
      what they show. Perm = a before/after of straight hair turned curly (post Cwqsq80pNWt); Updos = a
      pinned wedding updo (CZnLbxApdVA). Confirm these really are a perm and an updo.
- [ ] **Service cards are swipeable photo sets.** Her own Instagram photos come first (no label, link
      to her post). Services with few or none of her photos also show free **Pexels** stock photos
      (Pexels License: free for commercial use, no attribution needed), each labeled "Example photo" and
      linked to its Pexels page, so stock is never presented as her work. To change photos, edit the
      lists in `tools/build_services.py` and run `python tools/build_services.py`.
      Services still without any of her own photos: Eyebrow Lamination, Eyebrow Tint, waxing,
      Money Piece, Deep Mask, Virgin Color, Toner, Partial Perm.
- [ ] About text: name, years of experience, specialties, languages.
- [ ] Your cancellation policy: hours of notice and any fee.
- [ ] Parking and entrance directions.
- [x] Link-preview photo `images/og-image.jpg` (crop of the brunette balayage post). Replace it if she prefers another photo.

**Fix in Square (the owner has to do these in the Square dashboard):**

- [ ] **Delete "Haircut (Example Service)".** It is live and clients can book it right now.
- [ ] **Fix the booking page colors.** On the first booking screen, the service text is white
      on white and almost unreadable. Change the theme colors in Square Online.
- [ ] **Fill in the cancellation policy.** Checkout currently shows a blank cancellation window.
- [ ] Fix the service names: "Woman Cut" → Women's Cut, "Wash&Style" → Wash & Style,
      "Eyebrows Lamination" → Eyebrow Lamination, "Up-Do's" → Updos, "Root Touch" → Root
      Touch-Up, "Partial HL" / "Air Touch HL" → Partial Highlights / Air Touch Highlights.
      The new site already uses the corrected names.
- [ ] Optional: the "Let's go" button on the Square page does nothing, and the cart and search
      icons suggest a shop that does not exist. Hide them once the new site is the main link.

**Women's Cut options in Square:** booking currently offers Woman Cut Thick ($75, 1 hr 15 min),
Kids Cut ($50, 30 min) and Woman Cut ($60, 1 hr). The site lists all three on the Women's Cut card.

---

## Put it live on GitHub Pages (free)

Done Dec 16, 2026: live at https://jismart.github.io/salon-beauty-avenue/. Steps kept for reference.

1. On GitHub, create a **public** repo named `salon-beauty-avenue`.
2. Push these files to the `main` branch, with `index.html` at the repo root.
3. In the repo, open **Settings → Pages → Build and deployment**, choose
   **Deploy from a branch**, select `main` and `/ (root)`, then click Save.
4. After about a minute the site is live at
   `https://jismart.github.io/salon-beauty-avenue/`.
5. (Done) Canonical URL in `index.html` set to the GitHub Pages address.

6. Change the salon's Instagram bio link to the new URL. Most clients arrive from Instagram.

**Leave the Square site as it is.** Don't cancel or change it, because the Book buttons depend on it.

## Custom domain (later, with owner approval)

- `salonbeautyavenue.com` appeared available on Dec 16, 2026, at roughly $10 to $20 a year.
  Check at the registrar before buying. `beautyavenuesalon.com` is taken. Backups:
  `salonbeautyavenueohio.com`, `beautyavenueohio.com`.
- **The owner buys it, in her own name and account.**
- After purchase:
  1. Add a file named `CNAME` at the repo root containing only `salonbeautyavenue.com`.
  2. At the registrar, add DNS records:
     - `A` records for `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
     - `CNAME` record for `www` → `<github-username>.github.io`
  3. In **Settings → Pages**, enter the domain, wait for the DNS check, and tick **Enforce HTTPS**.
  4. Update `REPLACE-USERNAME` URLs in `index.html` to `https://salonbeautyavenue.com/`.

(The IP addresses are GitHub's published Pages addresses. Check
https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site before setup.)

---

## What the page looks like

**Mobile (most visitors):** a dark plum header with the "BA" mark and a gold Book button. The
hero shows the salon name in a large serif font, "Loveland, Ohio", a one-line promise, a live
"Open now until 3:00 PM" or "Closed now · opens tomorrow at 9:00 AM" line, and two large buttons:
gold **Book appointment** and outlined **Call**, over one of her photos. All 20 services follow,
grouped under four jump chips (Cut & Style, Color, Brows & Wax, Perm). Each service is a
swipeable photo card with its name, a one-line description, price, time and a gold Book button
over a dark fade. Below that: the About section with her photo, a 2-column gallery of her
Instagram work, the address with Directions and Call buttons, the hours table with today
highlighted, FAQ accordions, and a footer. A Call / Book bar stays fixed at the bottom of the screen.

**Desktop:** the same sections, with nav links in the header, two photo cards in the hero, service
cards 3 per row with arrow buttons, the About photo beside the text, a 4-column gallery, address
and hours side by side, and no bottom bar.

**Contrast:** every text and button pair meets WCAG AA. Button text is dark plum on gold
or white on plum, never light on light, which was the Square page's main failure.
