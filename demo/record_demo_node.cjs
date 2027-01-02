// Offline fallback for recording the live R-11 demo when Python Playwright is unavailable.
// Requires Node Playwright, Chrome, ffmpeg and ffprobe. See demo/README.md.
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '..');
const out = path.join(root, 'demo-out');
const raw = path.join(out, 'raw-node');
const url = process.env.DEMO_URL || 'http://127.0.0.1:8765/';
const chrome = process.env.CHROME_PATH || 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const ffmpeg = process.env.FFMPEG || 'ffmpeg';
const ffprobe = process.env.FFPROBE || 'ffprobe';
const titleCard = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>BLACK BOX Lab — Demo</title><style>
:root{font:16px/1.5 system-ui,sans-serif;background:#08151c;color:#e7f4f4;color-scheme:dark}*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center}.card{width:min(1440px,88vw);padding:56px 64px;border:1px solid #36626b;border-radius:28px;background:#102630}.eyebrow{color:#8bceca;font-size:22px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin:0}h1{font-size:64px;margin:10px 0 8px;line-height:1.1}p.sub{font-size:26px;color:#b2c9ca;margin:0 0 34px}h2{font-size:34px;color:#d5f174;margin:0 0 8px}.meta{font-size:25px;color:#e7f4f4;margin:0 0 26px}table{width:100%;border-collapse:collapse;font-size:30px}td{padding:10px 0;border-bottom:1px solid #36626b}td:last-child{text-align:right;font-weight:700;color:#d5f174;font-variant-numeric:tabular-nums}.note{font-size:22px;color:#b2c9ca;margin:26px 0 0}.note strong{color:#e7f4f4}</style></head><body><main class="card"><p class="eyebrow">BLACK BOX Lab · live prototype</p><h1>Choose the next experiment</h1><p class="sub">Adaptive investigation coach · bounded synthetic lesson · recorded at seed 0</p><h2>Synthetic selector stress check</h2><p class="meta">Fixed seed 2027 · 150 synthetic cases · 4, 8 or 16 candidate worlds</p><table><tbody><tr><td>Agent chosen probe</td><td>2.504 realized bits</td></tr><tr><td>Fixed-first probe</td><td>1.801 realized bits</td></tr><tr><td>Seeded random probe</td><td>1.521 realized bits</td></tr></tbody></table><p class="note"><strong>Limits:</strong> internal engine comparison after one noisy reading; the live lesson has up to four candidates and human learning is not measured. The added ambiguity angle is a suggested extension outside the current 27 legal launches.</p></main></body></html>`;

function stamp(s) {
  const m = /^(\d+):(\d+):(\d+),(\d+)$/.exec(s.trim());
  if (!m) throw new Error(`Bad SRT timestamp: ${s}`);
  return Number(m[1])*3600 + Number(m[2])*60 + Number(m[3]) + Number(m[4])/1000;
}
function captions() {
  return fs.readFileSync(path.join(__dirname, 'captions.srt'), 'utf8').trim().split(/\r?\n\s*\r?\n/).map(block => {
    const lines = block.split(/\r?\n/);
    const [start, end] = lines[1].split(' --> ').map(stamp);
    return {start, end, text: lines.slice(2).join(' ')};
  });
}
async function overlay(page, entries, startMs) {
  await page.evaluate(({entries, startMs}) => {
    const style = document.createElement('style');
    style.textContent = '#demo-caption{position:fixed;bottom:0;left:0;width:100%;height:100px;background:#08151c;color:#e7f4f4;z-index:999999;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px 55px;font:30px/1.25 "Segoe UI",sans-serif;pointer-events:none}';
    document.head.appendChild(style);
    const strip = document.createElement('div');
    strip.id = 'demo-caption';
    document.body.appendChild(strip);
    const update = () => {
      const t = (Date.now()-startMs)/1000;
      const entry = entries.find(e => t >= e.start && t < e.end);
      strip.textContent = entry ? entry.text : '';
    };
    update(); setInterval(update, 100);
  }, {entries, startMs});
}
function run(program, args) {
  const result = spawnSync(program, args, {cwd:root, stdio:'inherit'});
  if (result.status !== 0) throw new Error(`${program} failed: ${result.status}`);
}
async function main() {
  fs.mkdirSync(out, {recursive:true});
  fs.rmSync(raw, {recursive:true, force:true});
  fs.mkdirSync(raw, {recursive:true});
  const entries = captions();
  const browser = await chromium.launch({executablePath:chrome, headless:true});
  const context = await browser.newContext({viewport:{width:1920,height:1080}});
  const page = await context.newPage();
  const startMs = Date.now();
  const until = async t => { const ms = t*1000-(Date.now()-startMs); if (ms>0) await page.waitForTimeout(ms); };
  let capture;
  let completed = false;
  try {
    await page.goto(url, {waitUntil:'load'});
    await overlay(page, entries, startMs);
    capture = (async () => {
      for (let i=0; i<560; i++) {
        const ms = startMs + i*250 - Date.now();
        if (ms>0) await new Promise(resolve => setTimeout(resolve, ms));
        await page.screenshot({path:path.join(raw,`frame-${String(i).padStart(5,'0')}.png`)});
      }
    })();
    await until(5); await page.click('#start');
    await page.waitForSelector('#candidates .bar');
    if (!(await page.locator('#uncertainty').innerText()).includes('1.00 bits')) throw new Error('Start assertion failed');
    await until(15); await page.click('#ask'); await page.waitForSelector('#advice:not([hidden])');
    await until(35); await page.click('#predict'); await page.waitForSelector('#forecast:not([hidden])');
    await until(45); await page.click('#run'); await page.waitForSelector('#outcome:not([hidden])');
    await until(55); await page.click('#reveal'); await page.waitForSelector('#feedback:not([hidden])');
    await until(58); await page.evaluate(() => window.scrollTo({top:document.documentElement.scrollHeight,behavior:'smooth'}));
    await until(70); await page.evaluate(() => window.scrollTo(0,0)); await page.selectOption('#scenario','ambiguity');
    await until(72); await page.click('#start');
    await page.waitForFunction(() => document.querySelector('#limit')?.textContent.includes('same noiseless result'));
    await until(78); await page.click('#ask'); await page.waitForSelector('#advice:not([hidden])');
    await until(95); await page.click('#predict'); await page.waitForSelector('#forecast:not([hidden])');
    await until(100); await page.click('#run'); await page.waitForSelector('#outcome:not([hidden])');
    await until(106); await page.click('#reveal'); await page.waitForSelector('#feedback:not([hidden])');
    await until(109); await page.evaluate(() => window.scrollTo({top:document.documentElement.scrollHeight,behavior:'smooth'}));
    await until(115); await page.setContent(titleCard,{waitUntil:'load'}); await overlay(page,entries,startMs);
    await until(140);
    await capture;
    completed = true;
  } finally {
    await context.close();
    await browser.close();
    if (completed) {
      const target = path.join(out,'blackbox-lab-demo.mp4');
      run(ffmpeg,['-y','-hide_banner','-loglevel','warning','-framerate','4','-i',path.join(raw,'frame-%05d.png'),'-c:v','libopenh264','-b:v','5M','-pix_fmt','yuv420p','-r','30','-movflags','+faststart','-an',target]);
      run(ffprobe,['-v','error','-show_entries','format=duration,size:stream=codec_name,pix_fmt,width,height,r_frame_rate','-of','default=noprint_wrappers=1',target]);
      console.log(`Encoded video: ${target}`);
    }
  }
}
main().catch(error => {console.error(error);process.exitCode=1});
