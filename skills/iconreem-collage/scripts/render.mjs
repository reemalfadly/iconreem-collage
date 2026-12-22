// يصوّر صفحة كانفس إطار إطار بمتصفح الجهاز ويجمعها بـffmpeg
//   node render.mjs piece.html out.mp4        |   node render.mjs piece.html --stills 0.5 3 7
// الصفحة تعرّف: FPS و NF و render(f) و window.READY
import puppeteer from 'puppeteer-core';
import { existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [page, target, ...times] = process.argv.slice(2);
if (!page || !target) throw new Error('usage: node render.mjs piece.html out.mp4 | --stills t...');
const browsers = [
  process.env.CHROME_PATH,
  `${process.env.LOCALAPPDATA}/Google/Chrome/Application/chrome.exe`,
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
];
const executablePath = browsers.find(p => p && existsSync(p));
if (!executablePath) throw new Error('ما لقيت كروم ولا إيدج: حط مساره في CHROME_PATH');

const browser = await puppeteer.launch({ executablePath, args: ['--allow-file-access-from-files'] });
try {
  const tab = await browser.newPage();
  const errors = [];
  tab.on('pageerror', e => errors.push(e.message));
  await tab.goto(`${pathToFileURL(resolve(page))}?render=1`);
  await tab.waitForFunction('window.READY === true', { timeout: 60000 }).catch(e => { throw new Error(errors[0] ?? e.message); });
  const { fps, total } = await tab.evaluate(() => ({ fps: FPS, total: NF }));
  const frame = async f => {
    const url = await tab.evaluate(n => { render(n); return document.querySelector('canvas').toDataURL('image/png'); }, f);
    return Buffer.from(url.slice(url.indexOf(',') + 1), 'base64');
  };
  if (target === '--stills') {
    mkdirSync('stills', { recursive: true });
    for (const t of times) writeFileSync(`stills/s_${t}.png`, await frame(Math.round(Number(t) * fps)));
  } else {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', target], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = once(ff, 'close');
    for (let f = 0; f < total; f++) {
      if (!ff.stdin.write(await frame(f))) await once(ff.stdin, 'drain');
    }
    ff.stdin.end();
    const [code] = await done;
    if (code !== 0) throw new Error(`ffmpeg exit ${code}`);
  }
} finally {
  await browser.close();
}
