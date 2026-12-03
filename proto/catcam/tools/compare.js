// 화질 비교용: 같은 시점에서 조건별 스크린샷(390×844, 2배)을 찍는다. CPU·회선 제한 없음.
// 사용: node tools/compare.js  →  results/q_*.png
const { chromium } = require('playwright');
const OUT = __dirname + '/../results';
const SHOTS = [['A', 'q=A'], ['B', 'q=B'], ['C', 'q=C'], ['D', 'q=D'], ['D_s50', 'q=D&scale=0.5'], ['D_s25', 'q=D&scale=0.25']];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  for (const [name, qs] of SHOTS) {
    const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
    await p.goto('http://localhost:8765/?' + qs, { waitUntil: 'load', timeout: 300000 });
    await p.waitForFunction(() => window.__stats && window.__stats.firstFrameMs, null, { timeout: 600000, polling: 500 });
    await p.waitForTimeout(1500);
    await p.screenshot({ path: `${OUT}/q_${name}.png` });
    console.log(name);
    await p.close();
  }
  await b.close();
})();
