const { Builder } = require('selenium-webdriver');
const chrome = require('selenium-webdriver/chrome');

async function createBrowser() {
  const options = new chrome.Options();

  if (process.env.HEADLESS !== 'false') {
    options.addArguments('--headless=new');
  }

  options.addArguments(
    '--window-size=1440,1000',
    '--no-sandbox',
    '--disable-dev-shm-usage'
  );

  return new Builder()
    .forBrowser('chrome')
    .setChromeOptions(options)
    .build();
}

module.exports = { createBrowser };
