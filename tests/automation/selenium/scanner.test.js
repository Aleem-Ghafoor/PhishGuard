const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { By, until } = require('selenium-webdriver');
const { createBrowser } = require('./helpers/browser');

const BASE_URL = (process.env.BASE_URL || 'http://127.0.0.1:8000').replace(/\/$/, '');
const LOGIN_URL = `${BASE_URL}/accounts/login/`;
const REGISTER_URL = `${BASE_URL}/accounts/register/`;
const SCANNER_URL = `${BASE_URL}/scanner/scan/`;

const SCREENSHOT_DIR = path.join(__dirname, 'screenshots');
const LOG_DIR = path.join(__dirname, 'logs');

let driver;
let testEmail;
const testPassword = process.env.TEST_PASSWORD;

function ensureEvidenceFolders() {
  fs.mkdirSync(SCREENSHOT_DIR, { recursive: true });
  fs.mkdirSync(LOG_DIR, { recursive: true });
}

function log(message) {
  const line = `[${new Date().toISOString()}] ${message}\n`;
  fs.appendFileSync(path.join(LOG_DIR, 'selenium.log'), line);
  process.stdout.write(line);
}

async function saveScreenshot(name) {
  const image = await driver.takeScreenshot();
  fs.writeFileSync(path.join(SCREENSHOT_DIR, `${name}.png`), image, 'base64');
}

async function waitForPage() {
  await driver.wait(until.elementLocated(By.css('body')), 10000);
}

async function registerOrUseExistingAccount() {
  if (!testPassword) {
    throw new Error('Set TEST_PASSWORD before running Selenium tests.');
  }

  // Supply TEST_EMAIL to reuse an account. Otherwise create a unique test account.
  testEmail = process.env.TEST_EMAIL ||
    `selenium-${Date.now()}@example.com`;

  await driver.get(REGISTER_URL);
  await waitForPage();

  const registrationFields = [
    ['#id_first_name', process.env.TEST_FIRST_NAME || 'Selenium'],
    ['#id_last_name', process.env.TEST_LAST_NAME || 'Tester'],
    ['#id_email', testEmail],
    ['#id_password1', testPassword],
    ['#id_password2', testPassword]
  ];

  for (const [selector, value] of registrationFields) {
    const field = await driver.wait(until.elementLocated(By.css(selector)), 10000);
    await field.clear();
    await field.sendKeys(value);
  }

  await driver.findElement(By.css('#registerForm button[type="submit"]')).click();

  // A successful registration redirects to the login page.
  // If the email already exists, continue by attempting login with supplied credentials.
  try {
    await driver.wait(async () => {
      const currentUrl = await driver.getCurrentUrl();
      return currentUrl.includes('/accounts/login/');
    }, 7000);
    log(`Registration completed for ${testEmail}`);
  } catch {
    log('Registration did not redirect to login; trying the supplied account credentials.');
  }

  await driver.get(LOGIN_URL);
  await waitForPage();

  const username = await driver.wait(until.elementLocated(By.id('id_username')), 10000);
  const password = await driver.findElement(By.id('id_password'));

  await username.clear();
  await username.sendKeys(testEmail);
  await password.clear();
  await password.sendKeys(testPassword);
  await driver.findElement(By.css('#loginForm button[type="submit"]')).click();

  await driver.wait(async () => {
    const currentUrl = await driver.getCurrentUrl();
    return !currentUrl.includes('/accounts/login/');
  }, 10000);

  log(`Login successful for ${testEmail}`);
}

async function openScanner() {
  await driver.get(SCANNER_URL);
  await waitForPage();
  await driver.wait(until.elementLocated(By.id('scanForm')), 10000);
  await driver.wait(until.elementLocated(By.id('urlInput')), 10000);
}

async function submitUrl(url) {
  const input = await driver.findElement(By.id('urlInput'));
  await input.clear();
  await input.sendKeys(url);
  await driver.findElement(By.id('scanBtn')).click();
}

async function readResult() {
  const card = await driver.findElement(By.id('resultCard'));
  await driver.wait(async () => {
    return await card.getCssValue('display') !== 'none';
  }, 20000);

  return {
    title: (await driver.findElement(By.id('resultTitle')).getText()).trim(),
    message: (await driver.findElement(By.id('resultMessage')).getText()).trim(),
    score: (await driver.findElement(By.id('resultScore')).getText()).trim()
  };
}

before(async () => {
  ensureEvidenceFolders();
  driver = await createBrowser();
  await registerOrUseExistingAccount();
  await openScanner();
});

after(async () => {
  if (driver) {
    await driver.quit();
  }
});

test('TC-06: authenticated user scans a valid HTTPS URL', async () => {
  try {
    await openScanner();
    await submitUrl('https://example.com');
    const result = await readResult();

    assert.match(result.title, /^Scan result: (Legitimate|Phishing)$/);
    assert.match(result.score, /^\d+(\.\d+)?$/);

    log(`TC-06 PASS - ${result.title}; probability=${result.score}`);
    await saveScreenshot('TC-06-valid-https');
  } catch (error) {
    log(`TC-06 FAIL - ${error.message}`);
    await saveScreenshot('TC-06-valid-https-failure');
    throw error;
  }
});

test('TC-08: scanner rejects an unsupported FTP scheme', async () => {
  try {
    await openScanner();
    await submitUrl('ftp://example.com');
    const result = await readResult();

    assert.equal(result.title, 'Scan Error');
    assert.match(result.message, /URL must start with http:\/\/ or https:\/\//);

    log(`TC-08 PASS - ${result.message}`);
    await saveScreenshot('TC-08-unsupported-ftp');
  } catch (error) {
    log(`TC-08 FAIL - ${error.message}`);
    await saveScreenshot('TC-08-unsupported-ftp-failure');
    throw error;
  }
});

test('TC-09: scanner rejects a URL containing internal whitespace', async () => {
  try {
    await openScanner();
    const input = await driver.findElement(By.id('urlInput'));
    await input.clear();
    await input.sendKeys('https://example.com/my page');

    const scanButton = await driver.findElement(By.id('scanBtn'));
    await scanButton.click();

    // Depending on browser validation, the request may be blocked before the
    // Django validation message is rendered. Both outcomes reject the input.
    const browserRejected = !(await input.getAttribute('validity'));
    const validityState = await driver.executeScript(
      'return arguments[0].validity.valid;',
      input
    );

    if (!validityState) {
      assert.equal(validityState, false);
      log('TC-09 PASS - browser native URL validation blocked the malformed input.');
    } else {
      const result = await readResult();
      assert.equal(result.title, 'Scan Error');
      assert.equal(result.message, 'URL must not contain spaces.');
      log(`TC-09 PASS - ${result.message}`);
    }

    await saveScreenshot('TC-09-whitespace-url');
  } catch (error) {
    log(`TC-09 FAIL - ${error.message}`);
    await saveScreenshot('TC-09-whitespace-url-failure');
    throw error;
  }
});
