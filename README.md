# SATH Tours website (HTML + CSS + JS + Bootstrap 5)

Open `index.html` in a browser. No server or internet needed for the layout, fonts, Bootstrap or icons.

## 1. Load the stock photos (one-time step)
Photos are Unsplash images (free licence). They are NOT inside this zip because the build environment had no
access to Unsplash. On your computer, with internet:

    python3 tools/download_images.py

This saves them to `assets/img/<name>.jpg`. Until then the site tries to load each photo online from Unsplash
and otherwise shows a navy/gold placeholder. Photo choices were picked from search titles and not visually
checked, so skim each page. To swap a photo, change its Unsplash ID in `tools/data_images.py`, delete the old
jpg and run the downloader again.

## 2. Quote forms
`assets/js/config.js`: enquiries open the visitor's email app addressed to `quoteEmail`
(kirubagaransadhurshan@gmail.com). Paste a Formspree/FormSubmit URL into `formEndpoint` to send directly instead.
The Contact page also has a "Send via WhatsApp" button.

## 3. Editing content
Pages are generated from `tools/data_content.py` (destinations, tours, FAQ, blog) and `tools/build.py`.
After editing run `python3 tools/build.py` (Python 3, standard library only).
Styles: `assets/css/style.css` (colour tokens at the top). Behaviour: `assets/js/main.js`.

## Design assets
- `assets/svg/liyawel*-*.svg`: your two liyawel tiles, recoloured navy/gold (dark + light), repeated horizontally.
- `assets/svg/mandala*-gold.svg`: two of your mandala vectors, tinted gold, used as soft decoration.
- Typeface: Tinos (a Times New Roman-compatible font), bundled in `assets/fonts`.
