# Respawn Lounge — Website

Static site for a gaming lounge/café: PC/console/VR stations, pricing, party rooms, menu, and a booking form.

## Run locally

No build step. Either:

- Open `index.html` directly in a browser, or
- Serve it: `python3 -m http.server 8000` from this folder, then visit `http://localhost:8000`

## Structure

- `index.html` — all page content/sections
- `css/style.css` — theme, layout, responsive rules
- `js/script.js` — mobile nav toggle + demo booking form handler

## Notes / next steps

- The booking form is front-end only (no backend). Wire `js/script.js` to an email service, form endpoint, or booking API to make it functional.
- Gallery tiles are gradient placeholders — swap in real photos of the space.
- Name, copy, prices, and hours are placeholders — update to match the actual business.
