// Render an A4 document HTML file to PDF with the pre-installed Chromium.
// Usage: NODE_PATH=$(npm root -g) node render.cjs <doc.html> <out.pdf>
const path = require('path');
const {chromium} = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  if (!src || !out) { console.error('usage: render.cjs <doc.html> <out.pdf>'); process.exit(1); }
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(src), {waitUntil: 'networkidle'});
  await p.pdf({path: path.resolve(out), format: 'A4', printBackground: true, preferCSSPageSize: true});
  await b.close();
})();
