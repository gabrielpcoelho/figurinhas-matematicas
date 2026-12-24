// uso: node render.mjs quadros.json  -> PNG 1024x1024 com fundo transparente. A variável CHROME aponta para outro Chrome, se quiser.
import fs from 'fs'; import pp from 'puppeteer';
const {fonte, quadros} = JSON.parse(fs.readFileSync(process.argv[2]));
const b = await pp.launch({executablePath: process.env.CHROME || undefined, args: ['--no-sandbox'], headless: true});
const pg = await b.newPage(); await pg.setViewport({width: 512, height: 512, deviceScaleFactor: 2});
await pg.setContent(`<style>@font-face{font-family:M;src:url(data:font/woff2;base64,${fonte});font-weight:100 900}body{margin:0;background:transparent}svg{display:block}text{font-family:M;font-weight:900}</style><div id=a></div><text style="font-family:M">.</text>`);
await pg.evaluate(() => document.fonts.load('900 40px M'));
for (const [saida, svg] of quadros) {
  await pg.evaluate(s => {
    document.getElementById('a').innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512">${s}</svg>`;
    for (const t of document.querySelectorAll('[data-w]')) { const w = t.getComputedTextLength(), m = +t.dataset.w; if (w > m) t.setAttribute('font-size', t.getAttribute('font-size') * m / w); }
  }, svg);
  await pg.screenshot({path: saida, omitBackground: true, clip: {x: 0, y: 0, width: 512, height: 512}});
}
await b.close();
