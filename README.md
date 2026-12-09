# Stravelle Astro recreation

This project uses the archived Stravelle homepage DOM and its embedded original CSS as the source of truth.

## Run locally
- Node.js 22.23.4 or newer
- `npm install`
- `npm run dev`

## Build
- `npm run build`

The original page markup is stored in `src/content/original-homepage.html`.
The original embedded styles are stored in `public/styles/original-homepage.css`.
Archived image/font/runtime assets are copied to `public/assets/`.

Framer scripts were removed from the page fragment so the page renders as static Astro output.
Interactive elements that depended on Framer runtime may need a native Astro implementation.
