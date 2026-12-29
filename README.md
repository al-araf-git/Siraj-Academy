# Siraj Academy

One-page website. HTML, Tailwind CSS and a little plain JavaScript. No database.

- `build-page.py`: all text, the open batches (`BATCHES`) and the selected candidates (`SELECTED`, newest first)
- `src/site.css`: colours, type and animations (Tailwind)
- `assets/js/main.js`: the PPDT timer, day clock, flipbook and timetable. The WhatsApp number is at the top.

Run `npm install` once. After an edit run `npm run build`, which rewrites `index.html` and `assets/css/site.css`.

To add a selected candidate, save a 900 x 1019 photo as `assets/img/sel-NAME.webp` and add a line to `SELECTED`.

Hosted on Vercel, which serves the built files as they are. Run `npm run build` and commit the result before you push.
