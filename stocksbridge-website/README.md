# Stocksbridge Community Leisure Centre: website concept

- `dist/` is the finished site. Upload it to any web host.
- `preview/stocksbridge-preview.html` is the whole site in one file, for showing offline.
- `src/content.mjs` holds every word, price and time. Edit it, then run `npm install` once and `npm run build`.
- `src/models.js` and `src/scene.js` are the 3D. After changing a model, `node src/render.mjs` redraws the still images (needs Playwright).

## Before it goes live
1. Ask the centre to check every price and time. Content came from public search results, not their own files.
2. In `src/build.mjs`, remove the `noindex` tag and the "Design concept" footer line.
3. Ask for their logo and photos, and permission to use them.
