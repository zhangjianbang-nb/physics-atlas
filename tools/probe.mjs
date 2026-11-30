#!/usr/bin/env node
/* CDP probe: node tools/probe.mjs <url> <expression> [w] [h] [mobile] */
const [url, expression, wArg, hArg, mArg] = process.argv.slice(2);
const width = parseInt(wArg || '390', 10), height = parseInt(hArg || '844', 10);
const mobile = mArg === '1';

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
await new Promise((resolve, reject) => { ws.onopen = resolve; ws.onerror = reject; });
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
await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 2, mobile });
if (mobile) await send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 5 });
await send('Page.navigate', { url });
const deadline = Date.now() + 12000;
while (!events.some(e => e.method === 'Page.loadEventFired') && Date.now() < deadline) {
  await new Promise(r => setTimeout(r, 50));
}
await new Promise(r => setTimeout(r, 500));
const res = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
console.log(typeof res.result.value === 'string' ? res.result.value : JSON.stringify(res.result.value, null, 2));
await send('Page.close').catch(() => {});
ws.close();
