import assert from "node:assert/strict";
import {mkdir, readFile, writeFile} from "node:fs/promises";
import {join} from "node:path";

const base = process.argv[2] ?? "http://127.0.0.1:8000/";
const output = process.argv[3] ?? new URL("../validacion/", import.meta.url);
const cdp = process.argv[4] ?? "http://127.0.0.1:9380";
const inside = (address) => address.startsWith(base);
const from = (file) => typeof output === "string" ? join(output, file) : new URL(file, output);
const {activities} = JSON.parse(await readFile(new URL("../datos/catalogo.json", import.meta.url), "utf8"));
const pages = await (await fetch(`${cdp}/json/list`)).json();
const page = pages.find(({type, url}) => type === "page" && (url === "about:blank" || url.startsWith(base)));
assert(page, "Abre una pestaña en blanco en el perfil local de prueba");
const socket = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  socket.addEventListener("open", resolve, {once: true});
  socket.addEventListener("error", reject, {once: true});
});
const pending = new Map();
const errors = [];
const foreign = new Set();
const interceptions = new Set();
const sourceHtml = await readFile(new URL("../index.html", import.meta.url), "utf8");
const log = [];
let messageId = 0;
socket.addEventListener("message", ({data}) => {
  const item = JSON.parse(data);
  if (item.id) {
    const waiting = pending.get(item.id);
    if (!waiting) return;
    pending.delete(item.id);
    if (item.error) waiting.reject(new Error(item.error.message));
    else waiting.resolve(item.result);
  } else if (item.method === "Runtime.exceptionThrown") {
    errors.push(item.params.exceptionDetails.exception?.description ?? item.params.exceptionDetails.text);
  } else if (item.method === "Fetch.requestPaused") {
    const {requestId, request} = item.params;
    if (inside(request.url)) {
      call("Fetch.continueRequest", {requestId}).catch((error) => errors.push(error.message));
    } else {
      const host = new URL(request.url).hostname;
      interceptions.add(host);
      call("Fetch.failRequest", {requestId, errorReason: "BlockedByClient"})
        .catch((error) => errors.push(error.message));
    }
  } else if (item.method === "Network.requestWillBeSent") {
    const {request, initiator, type} = item.params;
    if (!inside(request.url) && !request.url.startsWith("data:")) {
      const host = new URL(request.url).hostname;
      // Endpoint protection on the test host can inject a script into the local HTTP response.
      const injected = type === "Script" && initiator.type === "parser"
        && host.endsWith(".kaspersky-labs.com") && !sourceHtml.includes(host);
      if (!injected) foreign.add(host);
    }
  } else if (item.method === "Network.responseReceived" && item.params.response.status >= 400) {
    errors.push(`${item.params.response.status} ${item.params.response.url}`);
  }
});

function call(method, params = {}) {
  const id = ++messageId;
  socket.send(JSON.stringify({id, method, params}));
  return new Promise((resolve, reject) => pending.set(id, {resolve, reject}));
}

async function evaluate(expression) {
  const {result, exceptionDetails} = await call("Runtime.evaluate",
    {expression, returnByValue: true, awaitPromise: true});
  if (exceptionDetails) throw new Error(exceptionDetails.exception?.description ?? exceptionDetails.text);
  return result.value;
}

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function until(condition, description) {
  for (let i = 0; i < 100; i += 1) {
    if (await evaluate(condition)) return;
    await delay(70);
  }
  const state = await evaluate(`({url: location.href, title: document.title,
    alert: document.querySelector('#activity-error')?.textContent,
    top: document.querySelector('#top-name')?.textContent})`);
  throw new Error(`Tiempo agotado: ${description}. ${JSON.stringify(state)} ${errors.join(' · ')}`);
}

const ready = () => until(
  `document.querySelector("#panels")?.getAttribute("aria-busy") === "false" &&
   document.querySelector("#navigation")?.querySelectorAll("button").length === 27`,
  "catálogo");
const imageLoaded = (section) => until(
  `(() => { const img = document.querySelector("#panel-${section} img"); return img?.complete && img.naturalWidth > 0; })()`,
  `imagen en ${section}`);
const click = (selector) => evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
const key = (name, selector = "body") => evaluate(`document.querySelector(${JSON.stringify(selector)})
  .dispatchEvent(new KeyboardEvent("keydown", {key:${JSON.stringify(name)}, bubbles:true, cancelable:true}))`);
const change = (selector, value) => evaluate(`(() => {
  const select = document.querySelector(${JSON.stringify(selector)});
  select.value = ${JSON.stringify(value)};
  select.dispatchEvent(new Event("change", {bubbles: true}));
})()`);
const layoutLoaded = (top) => until(`document.querySelector("#top-name")?.textContent === ${JSON.stringify(top)} &&
  document.querySelector("#zoom-level")?.textContent === "100 %" &&
  document.querySelector("#dimensions")?.textContent.includes("µm")`, `layout ${top}`);

async function shot(filename) {
  await evaluate("window.scrollTo(0, 0)");
  await delay(120);
  const {data} = await call("Page.captureScreenshot", {format: "png", captureBeyondViewport: false});
  await writeFile(from(filename), Buffer.from(data, "base64"));
}

function canvasDifference(store = false) {
  return evaluate(`(() => {
    const canvas = document.querySelector("#layout-canvas");
    const pixels = canvas.getContext("2d").getImageData(0, 0, canvas.width, canvas.height).data;
    if (${store}) { window.__layoutSample = pixels; return 0; }
    const sample = window.__layoutSample;
    if (pixels.length !== sample.length) throw new Error("El canvas cambió de tamaño");
    let changed = 0;
    for (let i = 0; i < sample.length; i += 4) {
      if (Math.max(Math.abs(pixels[i] - sample[i]), Math.abs(pixels[i + 1] - sample[i + 1]),
        Math.abs(pixels[i + 2] - sample[i + 2])) > 12) changed += 1;
    }
    return changed;
  })()`);
}
const mouse = (type, x, y, extra = {}) => call("Input.dispatchMouseEvent", {type, x, y, ...extra});

async function exerciseTools() {
  await layoutLoaded("INV");
  // Chromium can switch raster backends after repeated readback. Stabilize it before taking the sample.
  await evaluate(`(() => {
    const ctx = document.querySelector("#layout-canvas").getContext("2d");
    for (let i = 0; i < 20; i += 1) ctx.getImageData(0, 0, 1, 1);
  })()`);
  await click("#fit");
  await delay(120);
  await canvasDifference(true);
  await click("#zoom-in");
  await until(`document.querySelector("#zoom-level").textContent === "125 %"`, "botón de zoom");
  await click("#zoom-out");
  await until(`document.querySelector("#zoom-level").textContent === "100 %"`, "botón de alejar");
  await click("#fit");
  await delay(60);
  assert((await canvasDifference()) < 200);
  const frame = await evaluate(`(() => {
    const r = document.querySelector("canvas").getBoundingClientRect();
    const label = document.querySelector("#scale-text").textContent;
    return {x: r.left + r.width / 2, y: r.top + r.height / 2,
      length: parseFloat(label), scaleWidth: document.querySelector("#scale-bar").getBoundingClientRect().width};
  })()`);
  const {x, y} = frame;
  await mouse("mouseWheel", x + 30, y + 30, {deltaX: 0, deltaY: -120});
  await until(`parseInt(document.querySelector("#zoom-level").textContent, 10) > 100`, "zoom con rueda");
  await click("#fit");
  await delay(60);
  await mouse("mousePressed", x, y, {button: "left", buttons: 1, clickCount: 1});
  await mouse("mouseMoved", x + 55, y + 44, {button: "left", buttons: 1});
  await mouse("mouseReleased", x + 55, y + 44, {button: "left", clickCount: 1});
  await delay(60);
  assert((await canvasDifference()) > 500, "arrastre cambia el plano");
  await click("#fit");
  await delay(60);
  const restored = await canvasDifference();
  assert(restored < 200, `ajustar restaura encuadre (${restored} píxeles)`);
  await key("ArrowRight", "#layout-canvas");
  await delay(60);
  assert((await canvasDifference()) > 500, "flecha desplaza el plano");
  await key("0", "#layout-canvas");
  await delay(60);
  assert((await canvasDifference()) < 200);

  await click('#layers input[value="68/20"]');
  await delay(60);
  assert((await canvasDifference()) > 250, "conmutar met1 cambia el dibujo");
  await click("#no-layers");
  await until(`document.querySelectorAll("#layers input:checked").length === 0`, "ocultar capas");
  assert((await canvasDifference()) > 3000, "ocultar capas limpia la geometría");
  await click("#all-layers");
  await delay(60);
  assert((await canvasDifference()) < 200, "mostrar capas dibuja geometría");
  await click("#terminals");
  await delay(60);
  assert((await canvasDifference()) > 250, "ocultar terminales cambia el dibujo");
  await click("#reset");
  await delay(60);
  assert((await canvasDifference()) < 200, "restablecer restaura capas y terminales");

  await click("#measure");
  const dx = 120;
  const dy = 65;
  for (const [mx, my] of [[x - 55, y + 40], [x - 55 + dx, y + 40 - dy]]) {
    await mouse("mousePressed", mx, my, {button: "left", buttons: 1, clickCount: 1});
    await mouse("mouseReleased", mx, my, {button: "left", clickCount: 1});
  }
  await until(`document.querySelector("#measurement").textContent.includes("Δx")`, "dos puntos medidos");
  const readout = await evaluate('document.querySelector("#measurement").textContent');
  const [length, measuredX, measuredY] = readout.match(/-?[0-9.]+/g).map(Number);
  const ratio = frame.length / frame.scaleWidth;
  assert(Math.abs(length - Math.hypot(dx, dy) * ratio) <= .005, readout);
  assert(Math.abs(measuredX - dx * ratio) <= .005, readout);
  assert(Math.abs(measuredY - dy * ratio) <= .005, readout);
  await shot("08_INV_medicion.png");
  await key("Escape", "#layout-canvas");
  await until(`document.querySelector("#measurement").hidden`, "salir de medición");
  log.push(`Zoom / rueda / arrastre / teclado / ajuste / capas / terminales / restablecer / medición: conforme (${readout}).`);
}

async function main() {
  await mkdir(output, {recursive: true});
  await call("Runtime.enable");
  await call("Page.enable");
  await call("Network.enable");
  await call("Fetch.enable", {patterns: [{urlPattern: "http://*"}, {urlPattern: "https://*"}]});
  await call("Emulation.setDeviceMetricsOverride", {width: 1440, height: 940, deviceScaleFactor: 1, mobile: false});
  const navigation = await call("Page.navigate", {url: base});
  assert(!navigation.errorText, navigation.errorText);
  await ready();
  await layoutLoaded("INV");
  const version = await evaluate("navigator.userAgent.match(/(?:Edg|HeadlessChrome)\\/[0-9.]+/g)?.at(-1)");
  log.push(`Navegador de prueba: ${version ?? "Chromium"}.`);
  const resources = await evaluate('performance.getEntriesByType("resource").map((item) => item.name)');
  assert.equal(resources.filter((url) => url.includes("/datos/actividades/")).length, 1);
  assert.equal(resources.filter((url) => url.includes("/datos/layouts/")).length, 1);
  assert.equal(resources.filter((url) => url.includes("/datos/assets/")).length, 0);
  log.push("Carga inicial: un archivo de actividad, un layout y cero imágenes o registros históricos.");
  await exerciseTools();

  await click("#open-help");
  assert(await evaluate('document.querySelector("#help-dialog").open'));
  assert(await evaluate(`(async () => {
    const credits = document.querySelector("#help-dialog a").href;
    const response = await fetch(credits);
    const doc = new DOMParser().parseFromString(await response.text(), "text/html");
    const license = new URL(doc.querySelector('a[href^="licencias/"]').getAttribute("href"), credits);
    return response.ok && (await (await fetch(license)).text()).includes("Apache License");
  })()`));
  await click("#help-dialog button");
  assert(!(await evaluate('document.querySelector("#help-dialog").open')));
  await key("/");
  assert.equal(await evaluate("document.activeElement.id"), "query");
  await evaluate(`(() => {
    const search = document.querySelector("#query"); search.value = "full adder";
    search.dispatchEvent(new Event("input", {bubbles: true}));
  })()`);
  assert.equal(await evaluate('document.querySelector("#navigation .nav-entry")?.dataset.id'), "13");
  await key("Enter", "#query");
  await layoutLoaded("FULL_ADDER");
  await key("Escape", "#query");
  assert.equal(await evaluate('document.querySelectorAll("#navigation .nav-entry").length'), 27);
  log.push("Búsqueda por nombre alternativo, selección por teclado y ayuda: conformes.");

  const samples = new Map([[1, "01_INV"], [2, "02_NAND2"], [13, "03_FULL_ADDER"],
    [20, "04_CONTADOR4"], [30, "05_ESPEJO_NMOS"], [32, "06_OPAMP_2STAGE"], [33, "07_RING5"]]);
  for (const item of activities) {
    const data = JSON.parse(await readFile(new URL(`../datos/${item.file}`, import.meta.url), "utf8"));
    await click(`#navigation [data-id="${item.id}"]`);
    await until(`document.title.startsWith(${JSON.stringify(item.code + " ·")})`, `actividad ${item.id}`);
    const primary = data.variants[data.default];
    await layoutLoaded(primary.layouts[0].top);
    if (samples.has(item.id)) await shot(`${samples.get(item.id)}.png`);

    for (let i = 0; i < data.variants.length; i += 1) {
      const variant = data.variants[i];
      if (data.variants.length > 1) await change("#variants", i);
      if (!variant.layouts.length) {
        await until(`document.querySelector("#canvas-message").textContent.includes("evidencia esquemática")`,
          `estado físico de ${variant.name}`);
      }
      for (const [l, layout] of variant.layouts.entries()) {
        if (l) await change("#layout-select", l);
        await layoutLoaded(layout.top);
        assert.equal(await evaluate('document.querySelectorAll("#layers input").length'), layout.layers, layout.top);
        assert.equal(await evaluate('Number(document.querySelector("#terminal-count").textContent)'), layout.terminals);
        assert.equal(await evaluate('document.querySelector("#drc-value").textContent'), "0 violaciones");
        assert.equal(await evaluate('document.querySelector("#lvs-value").textContent'), "Coincidencia única");
      }
      await click("#tab-esquema");
      await imageLoaded("esquema");
      if (item.id === 2) await shot("09_NAND2_esquematico.png");
      await click("#tab-resultados");
      assert(await evaluate('document.querySelector("#panel-resultados").textContent.includes("Evidencia histórica")'));
      if (variant.plots.length) await imageLoaded("resultados");
      if (item.id === 32 && i === data.default) await shot("10_OPAMP_2STAGE_resultados.png");
      await click("#tab-procedencia");
      assert(await evaluate('document.querySelector("#panel-procedencia").textContent.includes("78bb686c")'));
      if (variant.drc.length) {
        const expected = variant.drc[0].lines[0];
        assert(await evaluate(`document.querySelector("#panel-procedencia").textContent.includes(${JSON.stringify(expected)})`));
      }
      if (item.id === 1) {
        assert(await evaluate(`(async () => {
          const links = Array.from(document.querySelectorAll("#panel-procedencia a[download]"));
          const paths = [".gds", ".sch", ".log", ".out"];
          for (const extension of paths) {
            const link = links.find(item => item.download.endsWith(extension));
            if (!link) return false;
            const data = await fetch(link.href);
            if (!data.ok || (await data.arrayBuffer()).byteLength === 0) return false;
          }
          return Array.from(document.querySelectorAll("#panel-procedencia a[target='_blank']"))
            .every(link => link.href.includes("/blob/78bb686c97c01d7411e6e124a90603aa95e89d85/"));
        })()`));
      }
      if (item.id === 30) {
        await click("#panel-procedencia .text-resource");
        await until(`document.querySelector("#panel-procedencia pre:not([hidden])")?.dataset.loaded === "true"`, "apertura de registro histórico");
        await shot("11_ESPEJO_procedencia.png");
      }
      await click("#tab-layout");
      log.push(`${String(item.id).padStart(2, "0")} ${variant.name} · layout, esquema, resultados y procedencia: conforme.`);
    }
  }

  for (const item of activities) {
    const data = JSON.parse(await readFile(new URL(`../datos/${item.file}`, import.meta.url), "utf8"));
    const link = new URL(`#${String(item.id).padStart(2, "0")}/${data.default}/0/layout`, base);
    const navigation = await call("Page.navigate", {url: link.href});
    assert(!navigation.errorText, navigation.errorText);
    await until(`location.hash === ${JSON.stringify(link.hash)}`, `fragmento de la actividad ${item.id}`);
    const previousLoad = await evaluate("performance.timeOrigin");
    await call("Page.reload");
    await until(`performance.timeOrigin !== ${previousLoad}`, `recarga de la actividad ${item.id}`);
    await until(`document.querySelector(".nav-entry[aria-current='true']")?.dataset.id === "${item.id}"`,
      `enlace directo a la actividad ${item.id}`);
    await layoutLoaded(data.variants[data.default].layouts[0].top);
  }
  log.push("27 enlaces directos, créditos, licencia y descargas GDSII, Xschem, DRC y LVS: conformes.");

  await click('#navigation [data-id="27"]');
  await layoutLoaded("INV");
  assert(await evaluate('document.querySelector("#shared-layout").textContent.includes("actividad 01")'));
  await click("#shared-layout a");
  await until('document.title.startsWith("INV ·")', "vínculo GDS compartido");
  await layoutLoaded("INV");
  await evaluate("history.back()");
  await until('document.title.startsWith("INV_AMP ·")', "historial");
  await call("Emulation.setDeviceMetricsOverride", {width: 390, height: 844, deviceScaleFactor: 1, mobile: true});
  await until("innerWidth === 390", "ancho móvil");
  await click("#open-nav");
  assert(await evaluate('document.querySelector("#sidebar").classList.contains("open")'));
  await click('#navigation [data-id="1"]');
  await layoutLoaded("INV");
  assert(await evaluate('document.documentElement.scrollWidth === innerWidth'));
  await shot("12_INV_movil.png");
  log.push("Diseño móvil, enlace de GDSII compartido e historial: conformes.");
  assert.deepEqual([...foreign], [], "solicitudes del visor ajenas al servidor local");
  assert.deepEqual(errors, [], "errores de JavaScript o HTTP");
  if (interceptions.size) log.push("Se interceptaron solicitudes del software de protección local.");
  log.push("Cero solicitudes externas del visor y cero errores HTTP o de JavaScript.");
  await writeFile(from("NAVEGADOR.log"), log.join("\n") + "\n", "utf8");
  console.log(log.at(-1));
}

try {
  await main();
} finally {
  socket.close();
}
