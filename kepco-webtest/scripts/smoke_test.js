// dist/index.html のスモークテスト。使い方: node scripts/smoke_test.js （事前に python3 scripts/build.py）
const { chromium } = require('playwright');
const path = require('path'), os = require('os'), fs = require('fs');
const URL = 'file://' + path.resolve(__dirname, '../dist/index.html');
const SHOTS = fs.mkdtempSync(path.join(os.tmpdir(), 'kepco-shots-'));
let fails = 0;
const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };

async function newPage(browser, vp, pre) {
  const ctx = await browser.newContext({ viewport: vp, acceptDownloads: true });
  const page = await ctx.newPage(), errs = [];
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  page.on('pageerror', e => errs.push(String(e)));
  page.on('dialog', d => { errs.push('native dialog ' + d.type()); d.dismiss(); });
  page.on('request', r => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:')) errs.push('external request ' + r.url()); });
  if (pre) await pre(page);
  await page.goto(URL);
  return { ctx, page, errs };
}
const shot = (page, name) => page.screenshot({ path: path.join(SHOTS, name + '.png'), fullPage: false });
const click = (page, sel) => page.locator(sel).first().click();

async function answer(page, n) {
  for (let i = 0; i < n; i++) { await page.locator('.choice').nth(i % 3).click(); await click(page, '#btn-next'); }
}

async function run(browser, vp, tag) {
  const { ctx, page, errs } = await newPage(browser, vp);
  const noOverflow = async name => ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), `${tag} 横スクロールなし(${name})`);
  ok(/関西電力/.test(await page.locator('h1').first().innerText()), `${tag} ホーム表示`);
  ok(/仮定/.test(await page.locator('body').innerText()), `${tag} 仮定の注記`);
  await noOverflow('home'); await shot(page, tag + '-1home');

  // 模擬試験（短縮版）
  await click(page, '[data-act=examSetup][data-id=main]'); await click(page, '[data-act=examHalf]');
  ok(await page.inputValue('#n_verbal') === '10', `${tag} 短縮版で問数が半分`);
  await shot(page, tag + '-2setup');
  await click(page, '[data-act=examStart]');
  ok(await page.locator('.choice').count() === 5, `${tag} 試験開始・5択表示`);
  await noOverflow('quiz'); await shot(page, tag + '-3quiz');
  await answer(page, 3);
  await click(page, '#btn-end'); await click(page, '#modal-ok');
  ok(await page.locator('#btn-nextsec').count() === 1, `${tag} 科目切替画面`);
  await click(page, '#btn-nextsec');
  await answer(page, 3);
  await shot(page, tag + '-4quiz-nv');
  await click(page, '#btn-end'); await click(page, '#modal-ok');
  ok(/\d+ \/ \d+/.test(await page.locator('#score').innerText()), `${tag} 採点結果表示: ` + await page.locator('#score').innerText());
  await noOverflow('result'); await shot(page, tag + '-5result');
  const wrongBefore = await page.evaluate(() => Object.keys(JSON.parse(localStorage.getItem('kepco_webtest_v1')).wrong).length);
  ok(wrongBefore > 0, `${tag} 誤答が記録された(${wrongBefore})`);

  // 分野別練習（生成・即時解説）
  await click(page, '[data-act=home]'); await click(page, '[data-act=practiceSetup]');
  await page.selectOption('#pcat', 'probability'); await page.fill('#pn', '3');
  await click(page, '[data-act=practiceStart]');
  await page.locator('.choice').first().click();
  ok(await page.locator('#expl').count() === 1, `${tag} 即時解説表示`);
  await shot(page, tag + '-6practice');
  for (let i = 0; i < 3; i++) { await click(page, '#btn-next'); if (i < 2) await page.locator('.choice').first().click(); }
  ok(await page.locator('#score').count() === 1, `${tag} 練習の結果表示`);
  // 表問題（静的DB）
  await click(page, '[data-act=home]'); await click(page, '[data-act=practiceSetup]');
  await page.selectOption('#pcat', 'table_graph'); await page.fill('#pn', '2'); await page.check('input[name=src][value=db]');
  await click(page, '[data-act=practiceStart]');
  ok(await page.locator('table').count() === 1, `${tag} 表問題の描画`);
  await noOverflow('table'); await shot(page, tag + '-7table');

  // 再読み込み後も履歴が残る
  await page.reload();
  await click(page, '[data-act=stats]');
  const st = await page.locator('#stat-table').innerText();
  ok(/確率/.test(st) && !(await page.locator('.warn').count()), `${tag} 再読み込み後も履歴が残る`);
  await noOverflow('stats'); await shot(page, tag + '-8stats');
  // 復習
  await click(page, '[data-act=home]'); await click(page, '[data-act=reviewSetup]');
  const wn = +(await page.locator('#wn').innerText());
  ok(wn > 0, `${tag} 復習リストに誤答が入る(${wn})`);
  await click(page, '[data-act=reviewStart]');
  ok(await page.locator('.choice').count() >= 4, `${tag} 復習出題`);
  await click(page, '[data-act=quit]'); ok(await page.locator('#modal').count() === 1, `${tag} 中止はページ内モーダルで確認`); await click(page, '#modal-ok');
  await click(page, '[data-act=dataPage]');
  const [dl] = await Promise.all([page.waitForEvent('download'), click(page, '[data-act=export]')]);
  ok(/history\.json$/.test(dl.suggestedFilename()), `${tag} エクスポート`);
  await ctx.grantPermissions(['clipboard-read', 'clipboard-write']).catch(() => {});
  await click(page, '[data-act=copy]'); await page.waitForTimeout(200);
  const clip = await page.evaluate(() => navigator.clipboard.readText()).catch(() => null);
  ok(clip !== null && JSON.parse(clip).answers.length > 0, `${tag} JSONをコピー（クリップボードに履歴JSON）`);
  await page.fill('#imptxt', '{"v":1,"sessions":[],"answers":[],"wrong":{}}'); await click(page, '[data-act=import]');
  ok(/取り込みました/.test(await page.locator('#msg').innerText()), `${tag} インポート`);
  await click(page, '[data-act=reset]');
  ok(await page.locator('#modal').count() === 1, `${tag} リセットはページ内モーダルで確認`);
  await click(page, '#modal-no');
  ok(await page.evaluate(() => JSON.parse(localStorage.getItem('kepco_webtest_v1')).answers.length > 0), `${tag} キャンセルで履歴保持`);
  await click(page, '[data-act=reset]'); await click(page, '#modal-ok');
  ok(await page.evaluate(() => JSON.parse(localStorage.getItem('kepco_webtest_v1')).answers.length === 0), `${tag} リセット`);
  ok(errs.length === 0, `${tag} コンソールエラーなし ${errs.join(' | ')}`);
  await ctx.close();
}

async function timers(browser) {
  const { ctx, page, errs } = await newPage(browser, { width: 375, height: 812 }, p => p.clock.install());
  await click(page, '[data-act=examSetup][data-id=alt_spi_webtesting]'); await click(page, '[data-act=examStart]');
  ok(await page.locator('#btn-prev').count() === 0, 'SPI型：前の問題に戻れない');
  const t0 = await page.locator('.bar .badge').nth(1).innerText();
  let t1 = t0;
  for (let i = 0; i < 16 && t1.startsWith('1 /'); i++) { await page.clock.fastForward(5000); t1 = await page.locator('.bar .badge').nth(1).innerText(); }
  ok(t0.startsWith('1 /') && t1.startsWith('2 /'), `SPI型：1問ごとの時間切れで次へ(${t0}→${t1})`);
  await shot(page, 'spi-quiz');
  await page.clock.fastForward(14 * 60 * 1000);
  ok(await page.locator('#btn-nextsec').count() === 1, '科目の時間切れで自動終了');
  await page.clock.fastForward(30 * 60 * 1000 > 0 ? 100 : 0);
  await click(page, '#btn-nextsec'); await page.clock.fastForward(23 * 60 * 1000);
  ok(await page.locator('#score').count() === 1, '全体時間切れで結果へ');
  await shot(page, 'spi-result');
  ok(errs.length === 0, 'timers コンソールエラーなし ' + errs.join('|'));
  await ctx.close();
}

async function memory(browser) {
  const { ctx, page, errs } = await newPage(browser, { width: 375, height: 812 }, p => p.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new Error('denied'); } }); }));
  ok(await page.locator('#memwarn').count() === 1, 'localStorage不可時にメモリ保存の注意を表示');
  await click(page, '[data-act=practiceSetup]'); await page.selectOption('#pcat', 'sets'); await page.fill('#pn', '1'); await click(page, '[data-act=practiceStart]');
  await page.locator('.choice').first().click(); await click(page, '#btn-next');
  ok(await page.locator('#score').count() === 1, 'メモリフォールバックでも動作');
  ok(errs.length === 0, 'memory コンソールエラーなし ' + errs.join('|'));
  await click(page, '[data-act=home]'); await click(page, '[data-act=dataPage]');
  await click(page, '[data-act=copy]'); await page.waitForTimeout(300);
  ok(await page.locator('#exp').isVisible() || /コピー/.test(await page.locator('#msg2').innerText()), 'クリップボード不可でもコピー操作が完結（textarea表示 or 成功）');
  await shot(page, 'mem-result'); await ctx.close();
}

(async () => {
  const browser = await chromium.launch();
  await run(browser, { width: 375, height: 812 }, 'M375');
  await run(browser, { width: 1280, height: 800 }, 'PC1280');
  await timers(browser); await memory(browser);
  await browser.close();
  console.log('screenshots:', SHOTS);
  console.log(fails ? `FAILED ${fails}` : 'ALL PASSED');
  process.exit(fails ? 1 : 0);
})();
