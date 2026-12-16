# Salon Beauty Avenue website: work summary

**Live site:** https://jismart.github.io/salon-beauty-avenue/
**Repo:** https://github.com/JIsmart/salon-beauty-avenue (public, GitHub Pages from `main` / root)
**Built:** December 16, 2026
**Owner:** Farangis Ismati, Salon Beauty Avenue, INC
**Status:** Mockup is live. It is waiting for the owner to confirm the facts listed under "Open questions" below.

---

## What it is

A free one-page website for the salon, built to replace the look of her Square page.
**Booking stays on Square.** Every Book button opens her existing Square booking page:

https://book.squareup.com/appointments/bw7u2a21fih5d3/location/LQDZ6F1DPQ48B/services

Her Square site was not changed or cancelled. The Book buttons depend on it.

## What was wrong with the Square page

Found on Dec 16, 2026 by going through the Square page and its booking flow in Chrome:

- The booking screen shows the service text white on white, so it is almost unreadable.
- A test service, "Haircut (Example Service)", is live and clients can book it.
- At checkout the cancellation policy is blank.
- Service names have typos: "Woman Cut", "Wash&Style", "Up-Do's", "Root Touch", "Partial HL".
- The "Let's go" button does nothing, and the cart and search icons suggest a shop that does not exist.
- The page has no photos of her work and no plain explanation of the services.

Only the owner can fix these, in her Square dashboard. They are listed in [README.md](README.md).

## What the new site has

| Section | What's in it |
|---|---|
| Header | "BA" mark, nav links, gold Book button |
| Hero | Salon name, Loveland OH, live "Open now / Closed now" line, Book and Call buttons, two of her best photos |
| Services | All **20 services** with real prices and times from Square, corrected names, and a plain-English line for each. Category chips (Cut & Style, Color, Brows & Wax, Perm) jump to each group. |
| About | Her photo outside Paul Mitchell The School, Cincinnati, and a short bio (still has placeholders) |
| Gallery | 8 of her own Instagram photos, each linking to its post |
| Visit | Address, Directions and Call buttons, hours table with today highlighted |
| FAQ | Booking, cancellation, parking (two answers are placeholders) |
| Footer | Phone, email, Instagram |
| Phones | A Call / Book bar fixed at the bottom of the screen |

**Look:** plum, rose and gold, serif headings, designed for phones first. Every text and button
color pair passes WCAG AA contrast (the lowest is 6.5:1). Readable text was the Square page's main failure.

**SEO:** title "Salon Beauty Avenue | Hair Salon in Loveland, OH", meta description, link-preview
image, and schema.org `HairSalon` data with address, phone and hours.

## Service cards

- Each card is a full photo with the name, description, price, time and a gold Book button laid over
  a dark fade at the bottom, so there is no empty white space.
- Cards are **swipeable photo sets**: swipe on a phone, or use the arrows on a computer. Dots show
  how many photos there are. 3 cards per row on desktop, 2 on tablets, 1 on phones.
- **60 photos in total.** Her own Instagram photos always come first, have no label, and link to her post.
- Services with few or none of her own photos also show free **Pexels** stock photos. Each one is
  marked **"Example photo"** and links to its Pexels page, so stock is never presented as her work.
  (Pexels License: free for commercial use, no credit required.)
- Stock photos replaced after review: a wax pot on the Chin Wax card, and wash-basin shots on
  Wash & Style, which now shows blowout photos.
- Services that still have **no** photo of her own work: Deep Mask, Money Piece, Eyebrow Lamination,
  Eyebrow Tint, Eyebrow Wax, Chin Wax. Toner, Virgin Color and Partial Perm mix her photos with stock.

## How to change things

| To change | Do this |
|---|---|
| Services, prices, descriptions, photos | Edit the lists in `tools/build_services.py`, then run `python tools/build_services.py`. It rewrites the services block in `index.html` and reports missing image files. |
| Hours | Update the hours table in `index.html` **and** `HOURS` in `js/main.js` (the open/closed line uses it) |
| A gallery or hero photo | Replace the file in `images/` and keep the same name |
| After any CSS or JS change | Raise the `?v=12` number on the CSS and JS links in `index.html` so browsers stop showing the old cached version |
| Publish | Commit and push to `main`. GitHub Pages updates in about a minute. |

Files:

```
index.html                 the page
css/style.css              styles
js/main.js                 open/closed status, today's hours, category chips, photo carousels
tools/build_services.py    generates the 20 service cards
images/                    hero, gallery, about and link-preview photos
images/cards/              service card photos (600x800); px-* files are Pexels stock
README.md                  owner checklist, Square fixes, custom domain steps
```

## Open questions for the owner

1. **Hours.** The site shows Mon to Fri 9 AM to 3 PM, Sat 9 AM to 5 PM, Sun closed. Wednesday was
   first listed as closed. It was changed because Square showed "Open until 3:00 pm" on Wednesday,
   Dec 16. A hidden block on her Square site says Mon to Sat 9 to 5. Which hours are right?
2. **Address.** Square says 878 Augusta Blvd, Loveland. Another listing says 10794 Montgomery Rd,
   Cincinnati, and her Instagram bio says "Salon Bastille, Montgomery". Has she moved?
3. **Instagram handle.** The site uses `salon_beauty_avenue_`. The brief also mentions `farangisis`.
4. **About text.** Years of experience, specialties, languages.
5. **Cancellation policy and parking** for the FAQ.
6. **Photos.** Is she happy with the picks, and are the clients in them OK with appearing on the
   site? Are the Perm and Updo photos really a perm and an updo? They were picked by eye, because the
   captions don't say.
7. **Her own photos** for brows, waxing, mask and money piece, to replace the stock examples.
8. **Email.** The site shows her personal Gmail. A business address is worth considering later.

## Next steps (only with her OK)

- Put the new site link in her Instagram bio, since most clients arrive from Instagram.
- Custom domain: `salonbeautyavenue.com` looked available on Dec 16, 2026. **She buys it, in her own
  name and account.** The setup steps are in [README.md](README.md).
- Make the Square fixes listed in [README.md](README.md).
