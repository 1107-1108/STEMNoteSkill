const path = require('path');
const puppeteer = require(path.join(__dirname, '..', 'node_modules', 'puppeteer-core'));

const BUILD_URL = process.env.BUILD_URL;
const PDF_OUT = process.env.PDF_OUT;
const CHROME_PATH = process.env.CHROME_PATH ||
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

if (!BUILD_URL || !PDF_OUT) {
  console.error('BUILD_URL and PDF_OUT must be set');
  process.exit(1);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME_PATH,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu']
  });
  const page = await browser.newPage();
  await page.goto(BUILD_URL, { waitUntil: 'networkidle0' });
  await page.waitForFunction(() => {
    const hasError = document.querySelector('.katex-error') !== null;
    const hasMath = document.querySelector('.math') !== null;
    const hasRendered = document.querySelector('.katex') !== null;
    return !hasError && (!hasMath || hasRendered);
  }, { timeout: 30000 });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMediaType('print');
  await page.pdf({
    path: PDF_OUT,
    format: 'Letter',
    printBackground: true,
    margin: { top: '0.5in', right: '0.89in', bottom: '0.75in', left: '0.5in' },
    displayHeaderFooter: false
  });
  await browser.close();
  console.log('PDF RENDERED', PDF_OUT);
})().catch(async (err) => {
  console.error(err);
  process.exit(1);
});
