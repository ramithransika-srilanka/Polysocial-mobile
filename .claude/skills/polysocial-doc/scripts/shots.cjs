// Screenshot pages of an A4 document HTML file (each <section class="page">).
// Usage: NODE_PATH=$(npm root -g) node shots.cjs <doc.html> <out-dir> [page numbers...]
// With no page numbers, every page is captured. Files: <out-dir>/page-<n>.png
const path = require('path');
const {chromium} = require('playwright');
(async () => {
  const [src, out, ...pages] = process.argv.slice(2);
  if (!src || !out) { console.error('usage: shots.cjs <doc.html> <out-dir> [pages...]'); process.exit(1); }
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 794, height: 1123}, deviceScaleFactor: 2});
  await p.goto('file://' + path.resolve(src), {waitUntil: 'networkidle'});
  const els = await p.$$('section.page');
  const list = pages.length ? pages.map(Number) : els.map((_, i) => i + 1);
  for (const n of list) await els[n - 1].screenshot({path: path.join(path.resolve(out), `page-${n}.png`)});
  await b.close();
})();
