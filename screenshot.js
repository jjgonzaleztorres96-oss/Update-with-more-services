const puppeteer = require('puppeteer');
(async () => {
  const browser = await puppeteer.launch({ args: ['--no-sandbox', '--disable-setuid-sandbox'] });
  const page = await browser.newPage();
  await page.setViewport({ width: 1400, height: 900 });
  await page.goto('file:///home/user/Website-corner/preview.html', { waitUntil: 'networkidle0' });
  await new Promise(r => setTimeout(r, 1500));
  const how = await page.$('.how-section');
  await how.screenshot({ path: '/tmp/how-section.png' });
  const faq = await page.$('.faq-section');
  await faq.screenshot({ path: '/tmp/faq-section.png' });
  await browser.close();
  console.log('done');
})();
