const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file:///home/user/Website-corner/preview.html#page-services', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));
  const el = await page.$('.svc-overview');
  await el.screenshot({ path: '/tmp/svc-overview-current.png' });
  await browser.close();
  console.log('done');
})();
