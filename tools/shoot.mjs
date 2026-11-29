#!/usr/bin/env node
/* Minimal CDP screenshot helper: node tools/shoot.mjs <url> <out.png> [selector|y] [w] [h] */
import { writeFileSync } from 'node:fs';

const [url, out, target, wArg, hArg] = process.argv.slice(2);
const width = parseInt(wArg || '1440', 10), height = parseInt(hArg || '1000', 10);

const created = await fetch('http://127.0.0.1:9222/json/new?' + encodeURIComponent(url), { method: 'PUT' }).then(r => r.json());
const ws = new WebSocket(created.webSocketDebuggerUrl);
let id = 0;
const pending = new Map();
const events = [];

function send(method, params = {}) {
  return new Promise((resolve, reject) => {
    const mid = ++id;
    pending.set(mid, { resolve, reject });
    ws.send(JSON.stringify({ id: mid, method, params }));
  });
}

await new Promise((resolve, reject) => {
  ws.onopen = resolve;
  ws.onerror = reject;
});
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    if (msg.error) reject(new Error(JSON.stringify(msg.error))); else resolve(msg.result);
  } else if (msg.method) events.push(msg);
};

await send('Page.enable');
await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url });

const deadline = Date.now() + 12000;
while (!events.some(e => e.method === 'Page.loadEventFired') && Date.now() < deadline) {
  await new Promise(r => setTimeout(r, 50));
}
await new Promise(r => setTimeout(r, 350));

if (target) {
  await send('Runtime.evaluate', { expression: "document.documentElement.style.scrollBehavior='auto'" });
  const expr = /^\d+$/.test(target)
    ? `window.scrollTo(0, ${target})`
    : `(function(){var e=document.querySelector(${JSON.stringify(target)}); if(e) e.scrollIntoView({block:'start'});})()`;
  await send('Runtime.evaluate', { expression: expr, awaitPromise: true });
  await new Promise(r => setTimeout(r, 1100));
  if (!/^\d+$/.test(target)) {
    const info = await send('Runtime.evaluate', { expression: `JSON.stringify({y:scrollY, top:document.querySelector(${JSON.stringify(target)}).getBoundingClientRect().top, h:document.querySelector(${JSON.stringify(target)}).getBoundingClientRect().height, tag:document.querySelector(${JSON.stringify(target)}).tagName, id:document.querySelector(${JSON.stringify(target)}).id})`, returnByValue: true });
    console.log('target:', info.result.value);
  }
}

const shot = await send('Page.captureScreenshot', { format: 'png', fromSurface: true, captureBeyondViewport: false });
writeFileSync(out, Buffer.from(shot.data, 'base64'));
console.log('wrote', out);
await send('Page.close').catch(() => {});
ws.close();
