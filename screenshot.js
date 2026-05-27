const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file:///home/user/Website-corner/preview.html#page-services', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));
  const grid = await page.$('.svc-overview');
  await grid.screenshot({ path: '/tmp/svc-grid.png' });
  const d1 = await page.$('.svc-detail');
  await d1.screenshot({ path: '/tmp/svc-detail1.png' });
  await browser.close();
  console.log('done');
})();
