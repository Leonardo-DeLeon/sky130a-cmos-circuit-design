import assert from "node:assert/strict";
import {mkdir, readFile, writeFile} from "node:fs/promises";
import {join} from "node:path";

const [base, output, endpoint = "http://127.0.0.1:9387"] = process.argv.slice(2);
assert(base?.endsWith("/") && output, "Indica URL local terminada en / y carpeta de salida.");
const getJSON = async (path) => JSON.parse(await readFile(new URL(`../datos/${path}`, import.meta.url), "utf8"));
const {activities} = await getJSON("catalogo.json");
const sourceHtml = await readFile(new URL("../index.html", import.meta.url), "utf8");
const entries = [];
for (const {id, file} of activities) {
  const activity = await getJSON(file);
  for (const [variant, {layouts}] of activity.variants.entries()) {
    for (const [index, layout] of (layouts.length ? layouts : [null]).entries()) entries.push({id, variant, index, layout});
  }
}
await mkdir(output, {recursive: true});
const version = await (await fetch(`${endpoint}/json/version`)).json();
const pages = await (await fetch(`${endpoint}/json/list`)).json();
const page = pages.find(({type, url}) => type === "page" && (url === "about:blank" || url.startsWith(base)));
assert(page, "Abre una pestaña en blanco en el perfil local de prueba.");
const socket = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  socket.addEventListener("open", resolve, {once: true});
  socket.addEventListener("error", reject, {once: true});
});
const pending = new Map();
const exceptions = [], http = [], remote = new Set(), injected = new Set();
let sequence = 0;

function call(method, params = {}) {
  const id = ++sequence;
  return new Promise((resolve, reject) => {
    pending.set(id, {resolve, reject});
    socket.send(JSON.stringify({id, method, params}));
  });
}
socket.addEventListener("message", ({data}) => {
  const message = JSON.parse(data);
  const {method, params} = message;
  if (message.id) {
    const resolver = pending.get(message.id);
    pending.delete(message.id);
    if (message.error) resolver.reject(new Error(message.error.message));
    else resolver.resolve(message.result);
  } else if (method === "Runtime.exceptionThrown") {
    exceptions.push(params.exceptionDetails.exception?.description ?? params.exceptionDetails.text);
  } else if (method === "Network.responseReceived" && params.response.status >= 400) {
    http.push(`${params.response.status} ${params.response.url}`);
  } else if (method === "Network.requestWillBeSent" && !params.request.url.startsWith(base)) {
    const {hostname} = new URL(params.request.url);
    // La protección del equipo puede insertar un script en respuestas HTTP locales.
    if (params.type === "Script" && params.initiator.type === "parser" &&
        hostname.endsWith(".kaspersky-labs.com") && !sourceHtml.includes(hostname)) injected.add(hostname);
  } else if (method === "Fetch.requestPaused") {
    if (params.request.url.startsWith(base)) call("Fetch.continueRequest", {requestId: params.requestId});
    else {
      remote.add(new URL(params.request.url).hostname);
      call("Fetch.failRequest", {requestId: params.requestId, errorReason: "BlockedByClient"});
    }
  }
});

async function value(expression) {
  const {result, exceptionDetails} = await call("Runtime.evaluate", {expression, awaitPromise: true, returnByValue: true});
  if (exceptionDetails) throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
  return result.value;
}
const tick = () => value("new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(() => resolve(true))))");
const click = (id) => value(`document.getElementById(${JSON.stringify(id)}).click()`);
const read = (id) => value(`document.getElementById(${JSON.stringify(id)}).textContent`);
function change(id, valueToSet, event = "change") {
  return value(`(() => {
    const control = document.getElementById(${JSON.stringify(id)});
    control.value = ${JSON.stringify(String(valueToSet))};
    control.dispatchEvent(new Event(${JSON.stringify(event)}, {bubbles:true}));
  })()`);
}
async function wait(expression) {
  for (let i = 0; i < 100; i++) {
    if (await value(expression)) return;
    await new Promise((resolve) => setTimeout(resolve, 38));
  }
  throw new Error(`Tiempo agotado. ${expression}\n${await read("status3d")}\n${exceptions.join("\n")}`);
}
const link = ({id, variant, index}) => `#${String(id).padStart(2, "0")}/${variant}/${index}/layout3d`;

async function screenshot(name) {
  await value("window.scrollTo(0,0)");
  await tick();
  const {data} = await call("Page.captureScreenshot", {format: "png", captureBeyondViewport: false});
  const buffer = Buffer.from(data, "base64");
  await writeFile(join(output, `${name}.png`), buffer);
  return buffer;
}

async function frameAfter(action) {
  await action();
  // Volver a pedir un cuadro antes de leer el framebuffer que WebGL presenta y recicla.
  return value(`new Promise(resolve => {
    const canvas = document.getElementById('canvas3d');
    canvas.dispatchEvent(new WheelEvent('wheel', {deltaY:0}));
    requestAnimationFrame(() => {
      const gl = window.gl3dStats.gl, data = new Uint8Array(gl.drawingBufferWidth * gl.drawingBufferHeight * 4);
      gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,data);
      let hash=0, painted=0;
      for (let i=0;i<data.length;i+=16) {
        if (data[i] > 55 || data[i+1] > 63 || data[i+2] > 82) painted++;
        hash = Math.imul(hash ^ data[i], 16777619) ^ data[i+1] ^ (data[i+2] << 8);
      }
      resolve({hash, painted, error:gl.getError()});
    });
  })`);
}

async function open(entry) {
  await value(`(() => { window.started3d = performance.now(); location.hash = ${JSON.stringify(link(entry))}; })()`);
  if (!entry.layout) {
    await wait(`document.querySelector('#status3d').textContent.includes('GDSII acreditado')`);
    assert(await value("document.querySelector('#content3d').hidden"));
    return;
  }
  await wait(`!document.querySelector('#content3d').hidden &&
    document.querySelector('#top3d').textContent === ${JSON.stringify(entry.layout.top)}`);
  await tick();
  assert.equal(await read("pin-count3d"), String(entry.layout.terminals));
  assert((await read("hierarchy3d")).startsWith(`${entry.layout.cells} · `));
  assert.equal(await value("window.gl3dStats.gl.getError()"), 0);
  return value(`{
    const s = window.gl3dStats;
    ({resourceMs: s.firstDraw - window.started3d, bufferBytes: [...s.buffers.values()].reduce((a,b)=>a+b,0),
      buffers: s.buffers.size, vertexArrays: s.vaos.size, shapeInstances: s.instancesAtUpload})
  }`);
}

const instrument = `
(() => {
  if (location.search.includes('sinwebgl')) {
    const context = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function(type, ...options) {
      return type === 'webgl2' ? null : context.call(this,type,...options);
    };
    return;
  }
  const proto = WebGL2RenderingContext.prototype;
  const s = window.gl3dStats = {buffers:new Map(), vaos:new Set(), active:null, instancesAtUpload:0};
  function wrap(name, hook) {
    const original = proto[name];
    proto[name] = function (...args) {
      const result = original.apply(this, args);
      hook(this, args, result);
      return result;
    };
  }
  wrap('createBuffer', (gl, a, buffer) => { s.gl = gl; s.buffers.set(buffer, 0); });
  wrap('bindBuffer', (gl, [target, buffer]) => { if (target === gl.ARRAY_BUFFER) s.active = buffer; });
  wrap('bufferData', (gl, [target, data]) => {
    if (target === gl.ARRAY_BUFFER && s.active) s.buffers.set(s.active, data.byteLength ?? data);
    if (s.buffers.size === 2) s.firstDraw = undefined;
  });
  wrap('deleteBuffer', (gl, [buffer]) => s.buffers.delete(buffer));
  wrap('createVertexArray', (gl, a, vao) => s.vaos.add(vao));
  wrap('deleteVertexArray', (gl, [vao]) => s.vaos.delete(vao));
  wrap('drawArraysInstanced', (gl, a) => {
    if (s.firstDraw === undefined) {
      s.firstDraw = performance.now();
      s.instancesAtUpload = 0;
      s.firstFrameClosed = false;
      queueMicrotask(() => { s.firstFrameClosed = true; });
    }
    if (!s.firstFrameClosed) s.instancesAtUpload += a[3];
  });
})();`;

try {
  await call("Page.enable");
  await call("Runtime.enable");
  await call("Network.enable");
  await call("Network.setCacheDisabled", {cacheDisabled: true});
  await call("Fetch.enable", {patterns: [{urlPattern: "http*"}]});
  await call("Page.addScriptToEvaluateOnNewDocument", {source: instrument});
  await call("Emulation.setDeviceMetricsOverride", {width: 1440, height: 1060, mobile: false, deviceScaleFactor: 1});
  await call("Page.navigate", {url: base});
  await wait("document.querySelector('#navigation')?.querySelectorAll('button').length === 27");
  assert.equal(await value("performance.getEntriesByType('resource').some(r => r.name.includes('3d.js'))"), false);
  const order = ["INV", "NAND2", "FULL_ADDER", "CONTADOR4", "espejo_corriente", "OPAMP_2STAGE", "RING5"];
  const priority = order.map((top) => entries.find((entry) => entry.layout?.top === top));
  const browserAudit = [];
  const benchmark = [];
  let backend;
  for (const entry of [...priority, ...entries.filter((item) => !priority.includes(item))]) {
    const stats = await open(entry);
    if (!entry.layout) {
      browserAudit.push({...entry, sinGds: true});
      continue;
    }
    assert(stats.resourceMs >= 0, entry.layout.top);
    browserAudit.push({id: entry.id, variant: entry.variant, index: entry.index,
      top: entry.layout.top, sha: entry.layout.binary.sha256, ...stats});
    if (entry.layout.top === "INV" && entry.id === 1) {
      backend = await value(`(() => { const gl = gl3dStats.gl, ext = gl.getExtension('WEBGL_debug_renderer_info'); return {
        version: gl.getParameter(gl.VERSION), renderer: gl.getParameter(ext?.UNMASKED_RENDERER_WEBGL ?? gl.RENDERER),
        vendor: gl.getParameter(ext?.UNMASKED_VENDOR_WEBGL ?? gl.VENDOR)
      }; })()`);
      const nominal = await frameAfter(() => click("reset3d"));
      assert(nominal.painted > 250 && nominal.error === 0);
      await screenshot("01_INV_isometrica");
      const exploded = await frameAfter(() => change("explode3d", 85, "input"));
      assert(exploded.painted > 250 && exploded.hash !== nominal.hash);
      await change("factor3d", 1.5);
      await tick();
      assert.match(await read("mode3d"), /×1.5 · Vista explosionada/);
      await screenshot("02_INV_explosionada");
      await click("zero3d");
      assert.equal(await value("Number(document.querySelector('#explode3d').value)"), 0);
      assert.equal(await value("Number(document.querySelector('#factor3d').value)"), 1);
      await click("reset3d");
      for (const name of ["top", "front", "side", "iso"]) {
        const orientation = await frameAfter(() => change("view3d", name));
        assert(orientation.painted > 100 && orientation.error === 0, name);
      }
      const perspective = await frameAfter(() => change("projection3d", "perspective"));
      assert(perspective.hash !== nominal.hash && perspective.painted > 250);
      const larger = await frameAfter(() => click("zoom3d-in"));
      assert(larger.hash !== perspective.hash);
      await frameAfter(() => click("zoom3d-out"));
      await frameAfter(() => click("fit3d"));
      const pan = await frameAfter(() => value(`document.querySelector('#canvas3d').dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowLeft',shiftKey:true,cancelable:true}))`));
      assert(pan.hash !== perspective.hash);
      await click("reset3d");
      const sliced = await frameAfter(() => change("clip3d", 1));
      assert(sliced.hash !== nominal.hash);
      await change("cut3d", 58, "input");
      const reversed = await frameAfter(() => click("flip3d"));
      assert(reversed.hash !== sliced.hash);
      await screenshot("03_INV_corte");
      await click("reset3d");
      await value("document.querySelector('.layer-row3d[data-layer=licon] button').click()");
      assert.equal(await value("document.querySelectorAll('.layer-row3d input:checked').length"), 1);
      await change("view3d", "top");
      const single = await frameAfter(() => click("fit3d"));
      const transparent = await frameAfter(() => value(`(() => { const slider = document.querySelector('.layer-row3d[data-layer=licon] input[type=range]'); slider.value=30; slider.dispatchEvent(new Event('input')); })()`));
      assert(single.hash !== transparent.hash);
      await click("reset3d");
      await tick();
      await value("document.querySelector('#pins3d button:not([hidden])').click()");
      assert.match(await read("inspection3d"), /Terminal verificado/);
      // Selección por coordenadas reales proyectadas mediante el lienzo, sin simular la lógica de selección.
      await click("terminals3d");
      await change("view3d", "top");
      const rect = await value(`(() => { const r=document.querySelector('#canvas3d').getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; })()`);
      let inspected = false;
      for (const [dx, dy] of [[.5,.5],[.48,.55],[.47,.45],[.45,.55],[.55,.55],[.51,.42]]) {
        const x = rect.x + dx * rect.w, y = rect.y + dy * rect.h;
        await call("Input.dispatchMouseEvent", {type:"mousePressed", x, y, button:"left", clickCount:1});
        await call("Input.dispatchMouseEvent", {type:"mouseReleased", x, y, button:"left", clickCount:1});
        inspected = (await read("details3d")).includes("Límites XY");
        if (inspected) break;
      }
      assert(inspected, "Selección de una región del GDSII con puntero.");
      assert.match(await read("selected3d"), /Ver detalle/);
      await click("tab-layout");
      await wait("document.querySelector('#top-name').textContent === 'INV'");
      assert.deepEqual(await value("[gl3dStats.buffers.size, gl3dStats.vaos.size]"), [0,0]);
      for (const tab of ["esquema", "resultados"]) {
        await click(`tab-${tab}`);
        await wait(`document.querySelector('#panel-${tab} img')?.naturalWidth > 0`);
      }
      await click("tab-procedencia");
      await wait("document.querySelector('#panel-procedencia .download')?.href.includes('assets/')");
      await open(entry);
    }

    if (order.includes(entry.layout.top) && priority.includes(entry)) {
      const samples = await value(`new Promise(resolve => {
        const c = document.querySelector('#canvas3d'), times=[];
        const test = (t) => {
          times.push(t);
          if (times.length > 32) resolve(times.slice(1).map((n,i) => n-times[i]));
          else { c.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowRight',cancelable:true})); requestAnimationFrame(test); }
        };
        requestAnimationFrame(test);
      })`);
      if (samples.length) benchmark.push({top: entry.layout.top, frameMs: samples});
      if (entry.layout.top === "CONTADOR4") {
        await click("reset3d");
        await screenshot("04_CONTADOR4_isometrica");
      }
      if (entry.layout.top === "OPAMP_2STAGE") {
        await value("document.querySelector('.layer-row3d[data-layer=mim3] button').click()");
        await screenshot("05_OPAMP_placa_MIM");
      }
    }
  }

  const repeated = await open(priority[0]);
  const initial = browserAudit[0];
  assert.deepEqual([repeated.bufferBytes, repeated.buffers, repeated.vertexArrays],
    [initial.bufferBytes, initial.buffers, initial.vertexArrays]);
  await call("Emulation.setDeviceMetricsOverride", {width: 390, height: 980, mobile: true, deviceScaleFactor: 1});
  await call("Emulation.setTouchEmulationEnabled", {enabled: true, maxTouchPoints: 2});
  await tick();
  const phone = await value(`(() => {
    const r = document.querySelector('#canvas3d').getBoundingClientRect();
    return {width:innerWidth,scroll:document.documentElement.scrollWidth,x:r.left+r.width/2,y:r.top+r.height/2};
  })()`);
  assert.equal(phone.width, 390);
  assert.equal(phone.scroll, 390);
  const p = {x: phone.x, y: phone.y, id: 0};
  await call("Input.dispatchTouchEvent", {type:"touchStart", touchPoints:[p]});
  await call("Input.dispatchTouchEvent", {type:"touchMove", touchPoints:[{...p,x:p.x+48,y:p.y+26}]});
  await call("Input.dispatchTouchEvent", {type:"touchEnd", touchPoints:[]});
  assert.equal(await value("document.querySelector('#view3d').value"), "custom");
  const pinchBefore = await frameAfter(() => tick());
  const points = [{...p,x:p.x-23},{...p,x:p.x+23,id:1}];
  await call("Input.dispatchTouchEvent", {type:"touchStart", touchPoints:points});
  await call("Input.dispatchTouchEvent", {type:"touchMove", touchPoints:[{...p,x:p.x-43},{...p,x:p.x+43,id:1}]});
  await call("Input.dispatchTouchEvent", {type:"touchEnd", touchPoints:[]});
  assert.notEqual((await frameAfter(() => tick())).hash, pinchBefore.hash);
  await click("reset3d");
  await screenshot("06_INV_movil");
  await call("Page.navigate", {url: `${base}?sinwebgl=1${link(priority[0])}`});
  await wait("document.querySelector('#status3d')?.textContent.includes('WebGL 2 disponible')");
  await click("back2d");
  await wait("document.querySelector('#top-name')?.textContent === 'INV'");
  assert.equal(exceptions.length, 0, exceptions.join("\n"));
  assert.equal(http.length, 0, http.join("\n"));
  const foreign = [...remote].filter((host) => !injected.has(host));
  assert.equal(foreign.length, 0, foreign.join("\n"));
  const result = {browser: version.Browser, backend, desktop: [1440,1060], mobile: [390,980],
    activities: activities.length, variants: new Set(entries.map(({id, variant}) => `${id}/${variant}`)).size,
    gds: new Set(browserAudit.map(({sha}) => sha).filter(Boolean)).size,
    browserAudit, benchmark, exceptions, http, remote: foreign, blockedHostInjection: [...injected]};
  await writeFile(join(output, "NAVEGADOR_3D.json"), JSON.stringify(result, null, 2)+"\n");
  console.log(`${result.activities} actividades, ${result.variants} variantes, ${result.gds} GDSII únicos. Sin errores HTTP, JavaScript ni peticiones externas del visor.`);
} finally {
  socket.close();
}
