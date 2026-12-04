import {format} from "./layout.js";
import {buildScene, pickScene} from "./geometria3d.js";
import {Camera3D, WebGLScene, cameraRay, dot, project} from "./webgl3d.js";

const $ = (id) => document.getElementById(id);
const clamp = (n, low, high) => Math.min(Math.max(n, low), high);
const orientations = {
  iso: [-3 * Math.PI / 4, Math.asin(1 / Math.sqrt(3))],
  top: [-Math.PI / 2, Math.PI / 2], front: [-Math.PI / 2, 0], side: [0, 0],
};

function element(tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

export class Layout3D {
  constructor(unavailable) {
    this.canvas = $("canvas3d");
    this.overlay = $("axes3d");
    this.frame = $("frame3d");
    this.camera = new Camera3D();
    this.pointers = new Map();
    this.states = new Map();
    this.controls = new Map();
    this.gl = this.canvas.getContext("webgl2", {alpha: false, antialias: true});
    if (this.gl) this.renderer = new WebGLScene(this.gl);
    this.canvas.addEventListener("webglcontextlost", (event) => {
      event.preventDefault();
      const active = this.scene;
      this.clear();
      this.renderer = undefined;
      if (active) unavailable("Se perdió el contexto WebGL. Puedes abrir Layout 2D y volver a intentar.");
    });
    this.canvas.addEventListener("webglcontextrestored", () => {
      try {
        this.renderer = new WebGLScene(this.gl);
      } catch {
        unavailable("WebGL 2 no pudo recuperar el visor tridimensional.");
      }
    });
    new ResizeObserver(() => this.resize()).observe(this.frame);
    this.bindControls();
    this.bindCanvas();
  }

  available() {
    return !!this.renderer && !this.gl.isContextLost();
  }

  clear() {
    cancelAnimationFrame(this.pending);
    this.pending = 0;
    this.renderer?.clear();
    this.scene = this.selection = undefined;
    this.controls.clear();
    this.states.clear();
    this.pointers.clear();
    $("layers3d").replaceChildren();
    $("pins3d").replaceChildren();
    this.frame.classList.remove("dragging");
  }

  setData(data, stack) {
    this.scene = buildScene(data, stack);
    this.renderer.setScene(this.scene);
    const distinct = [...new Set(this.scene.groups.map(({layer}) => layer.order))];
    this.ranks = new Map(distinct.map((order, i) => [order, i]));
    $("top3d").textContent = data.top;
    $("dimensions3d").textContent = `${this.scene.size.map(format).join(" × ")} µm`;
    $("hierarchy3d").textContent = `${Object.keys(data.cells).length} · ${format(data.dbu)} µm`;
    this.buildControls();
    this.reset();
    this.resize();
  }

  buildControls() {
    $("layer-count3d").textContent = this.scene.groups.length;
    for (const {layer, ids} of this.scene.groups) {
      const row = element("div", "", "layer-row3d");
      const label = element("label");
      const check = element("input");
      check.type = "checkbox";
      const swatch = element("span", "", "swatch3d");
      swatch.style.background = layer.color;
      label.append(check, swatch, element("span", layer.name));
      const opacity = element("input");
      opacity.setAttribute("aria-label", `Opacidad de ${layer.name}`);
      const solo = element("button", "Solo");
      solo.type = "button";
      solo.setAttribute("aria-label", `Mostrar solo ${layer.name}`);
      solo.setAttribute("aria-pressed", "false");
      opacity.type = "range";
      opacity.min = 0; opacity.max = 100;
      row.dataset.layer = layer.id;
      row.append(label, solo, opacity, element("code", [...ids].sort().join(" · ")));
      $("layers3d").append(row);
      const state = {visible: true, opacity: 1};
      this.states.set(layer.id, state);
      this.controls.set(layer.id, {check, opacity, solo});
      check.onchange = () => {
        state.visible = check.checked;
        this.refreshLayers();
      };
      opacity.oninput = () => {
        state.opacity = Number(opacity.value) / 100;
        this.refreshLayers();
      };
      solo.onclick = () => {
        const restore = solo.getAttribute("aria-pressed") === "true";
        for (const [id, state] of this.states) state.visible = restore || id === layer.id;
        if (!restore && state.opacity === 0) state.opacity = 1;
        this.refreshLayers();
      };
    }
    $("pin-count3d").textContent = this.scene.terminals.length;
    for (const terminal of this.scene.terminals) {
      const button = element("button", terminal.name, "pin3d");
      button.type = "button";
      button.title = `${terminal.name} · Terminal verificado`;
      button.onclick = () => this.inspectTerminal(terminal);
      terminal.marker = button;
      $("pins3d").append(button);
    }
  }

  bindControls() {
    $("view3d").onchange = () => this.orient($("view3d").value);
    $("projection3d").onchange = () => {
      this.camera.perspective = $("projection3d").value === "perspective";
      this.fit();
    };
    $("zoom3d-in").onclick = () => this.zoom(.8);
    $("zoom3d-out").onclick = () => this.zoom(1.25);
    $("fit3d").onclick = () => this.fit();
    $("reset3d").onclick = () => this.reset();
    $("explode3d").oninput = () => this.fit();
    $("factor3d").onchange = () => this.fit();
    $("zero3d").onclick = () => {
      $("explode3d").value = 0;
      $("factor3d").value = 1;
      this.fit();
    };
    $("clip3d").onchange = () => this.schedule();
    $("cut3d").oninput = () => this.schedule();
    $("flip3d").onclick = () => {
      const button = $("flip3d");
      button.setAttribute("aria-pressed", button.getAttribute("aria-pressed") === "false");
      this.schedule();
    };
    $("terminals3d").onchange = $("grid3d").onchange = () => this.schedule();
    $("all3d").onclick = () => this.showLayers(true);
    $("none3d").onclick = () => this.showLayers(false);
    $("selected3d").onclick = () => $("inspection-title3d").focus();
  }

  reset() {
    if (!this.scene) return;
    this.camera.perspective = false;
    $("projection3d").value = "ortho";
    $("explode3d").value = 0;
    $("factor3d").value = 1;
    $("clip3d").value = "";
    $("cut3d").value = 50;
    $("flip3d").setAttribute("aria-pressed", "false");
    $("terminals3d").checked = $("grid3d").checked = true;
    for (const {layer} of this.scene.groups) {
      const state = this.states.get(layer.id);
      state.visible = layer.visible ?? true;
      state.opacity = layer.opacity ?? 1;
    }
    this.inspect();
    this.refreshLayers();
    this.orient("iso");
  }

  showLayers(visible) {
    for (const state of this.states.values()) state.visible = visible;
    this.refreshLayers();
  }

  refreshLayers() {
    const visible = [...this.states.values()].filter((layer) => layer.visible).length;
    for (const [id, {visible: checked, opacity}] of this.states) {
      const row = this.controls.get(id);
      row.check.checked = checked;
      row.opacity.value = opacity * 100;
      row.solo.setAttribute("aria-pressed", visible === 1 && checked);
    }
    if (this.selection) {
      const state = this.states.get(this.selection.layer.id);
      if (!state.visible || !state.opacity) this.inspect();
    }
    this.schedule();
  }

  display() {
    const factor = Number($("factor3d").value);
    const amount = Number($("explode3d").value);
    const gap = Math.max(.12, Math.max(...this.scene.size) * .052) * amount / 100;
    const offset = (layer) => (this.ranks.get(layer.order) ?? 0) * gap;
    const [halfX, halfY] = this.scene.size.map((value) => value / 2);
    const min = [-halfX, -halfY, 0], max = [halfX, halfY, 0];
    for (const {layer} of this.scene.groups) {
      min[2] = Math.min(min[2], (layer.zMin ?? layer.plane) * factor + offset(layer));
      max[2] = Math.max(max[2], (layer.zMax ?? layer.plane) * factor + offset(layer));
    }
    const axis = $("clip3d").value;
    const clip = axis === "" ? null : {
      axis: Number(axis),
      at: min[axis] + (max[axis] - min[axis]) * Number($("cut3d").value) / 100,
      sign: $("flip3d").getAttribute("aria-pressed") === "true" ? -1 : 1,
    };
    return {factor, amount, offset, box: {min, max}, clip, grid: $("grid3d").checked};
  }

  orient(name) {
    const orientation = orientations[name];
    if (!orientation) return;
    [this.camera.az, this.camera.el] = orientation;
    $("view3d").value = name;
    this.fit();
  }

  fit() {
    if (!this.scene) return;
    const ratio = this.frame.clientWidth / this.frame.clientHeight;
    this.camera.aspect = ratio > 0 && Number.isFinite(ratio) ? ratio : 1;
    this.camera.fit(this.display().box);
    this.schedule();
  }

  zoom(factor) {
    if (!this.scene) return;
    this.camera.zoom(factor);
    this.schedule();
  }

  resize() {
    if (!this.scene) return;
    const {width, height} = this.frame.getBoundingClientRect();
    if (!width || !height) return;
    const dpi = Math.min(devicePixelRatio, 2);
    const w = Math.round(width * dpi), h = Math.round(height * dpi);
    if (this.canvas.width !== w || this.canvas.height !== h) {
      this.canvas.width = this.overlay.width = w;
      this.canvas.height = this.overlay.height = h;
      this.fit();
    }
    this.schedule();
  }

  schedule() {
    if (this.pending || !this.scene) return;
    this.pending = requestAnimationFrame(() => {
      this.pending = 0;
      this.draw();
    });
  }

  draw() {
    const display = this.display(), view = this.camera.describe();
    const selected = this.selection ? this.renderer.highlight(this.selection, display) : null;
    this.renderer.draw(view, display, this.states, selected);
    this.drawOverlay(view, display);
    this.placeTerminals(view, display);
    const nominal = !display.amount && display.factor === 1;
    $("mode3d").textContent = nominal ? "Perfil nominal didáctico · Z ×1"
      : `Escala visual Z ×${format(display.factor)}${display.amount ? " · Vista explosionada" : ""}`;
    $("amount3d").textContent = display.amount ? `${display.amount}% visual` : "0% · Nominal";
    $("cut-control3d").hidden = $("flip3d").hidden = !display.clip;
    if (display.clip) {
      const {axis, at} = display.clip;
      const offset = axis === 2 ? 0 : this.scene.origin[axis] * this.scene.data.dbu;
      const horizontal = axis < 2;
      const value = horizontal || nominal ? `${format(at + offset)} µm` : `${$("cut3d").value}% visual`;
      $("cut-label3d").textContent = `${"XYZ"[axis]} · ${value}`;
    }
  }

  drawOverlay(view, {clip, box}) {
    const width = this.frame.clientWidth, height = this.frame.clientHeight;
    const context = this.overlay.getContext("2d");
    context.setTransform(this.overlay.width / width, 0, 0, this.overlay.height / height, 0, 0);
    context.clearRect(0, 0, width, height);
    if (clip) {
      const axes = [0, 1, 2].filter((axis) => axis !== clip.axis);
      const points = [[0, 0], [0, 1], [1, 1], [1, 0]].map((ends) => {
        const p = [...box.min];
        p[clip.axis] = clip.at;
        axes.forEach((axis, i) => { if (ends[i]) p[axis] = box.max[axis]; });
        return project(p, view, width, height);
      });
      if (points.every((p) => p[2] > view.near)) {
        context.beginPath();
        for (const [x, y] of points) context.lineTo(x, y);
        context.closePath();
        context.strokeStyle = "#c4b1fa9c";
        context.setLineDash([5, 4]);
        context.stroke();
        context.setLineDash([]);
      }
    }
    const center = [43, height - 42];
    context.beginPath();
    context.arc(...center, 33, 0, Math.PI * 2);
    context.fillStyle = "#10182ae6";
    context.fill();
    context.strokeStyle = "#34435b";
    context.stroke();
    context.font = "bold 11px system-ui";
    context.textAlign = "center";
    context.textBaseline = "middle";
    const axes = [[1, 0, 0], [0, 1, 0], [0, 0, 1]];
    const colors = ["#ff9c98", "#94e3a9", "#9dc8ff"];
    for (const [i, axis] of axes.entries()) {
      const x = dot(axis, view.right), y = -dot(axis, view.up);
      context.fillStyle = context.strokeStyle = colors[i];
      context.beginPath();
      context.moveTo(...center);
      context.lineTo(center[0] + 19 * x, center[1] + 19 * y);
      context.stroke();
      context.fillText("XYZ"[i], center[0] + 25 * x, center[1] + 25 * y);
    }
  }

  placeTerminals(view, display) {
    const width = this.frame.clientWidth, height = this.frame.clientHeight;
    const context = this.overlay.getContext("2d"), placed = [];
    for (const {xy, layer, marker} of this.scene.terminals) {
      const state = this.states.get(layer.id);
      const p = [...xy, layer.zMax * display.factor + display.offset(layer)];
      const [x, y, depth] = project(p, view, width, height);
      const {clip} = display;
      marker.hidden = !$("terminals3d").checked || !state?.visible || !state.opacity || depth <= view.near
        || x < 9 || x > width - 15 || y < 18 || y > height - 6
        || !!(clip && clip.sign * (p[clip.axis] - clip.at) > 0);
      if (!marker.hidden) {
        const w = marker.textContent.length * 6.1 + 10, h = 17;
        const shifts = x > width * .69 ? [-w - 5, 5] : [5, -w - 5];
        const offsets = [-h - 2, 5, -2 * h - 4, h + 7];
        const choices = offsets.flatMap((dy) => shifts.map((dx) =>
          [clamp(x + dx, 2, width - w - 2), clamp(y + dy, 2, height - h - 2)]));
        const [left, top] = choices.find(([a, b]) =>
          placed.every(([c, d, e, f]) => a + w + 2 < c || a - 2 > e || b + h + 2 < d || b - 2 > f)) ?? choices[0];
        placed.push([left, top, left + w, top + h]);
        marker.style.left = `${left}px`;
        marker.style.top = `${top}px`;
        context.beginPath();
        context.moveTo(x, y);
        context.lineTo(clamp(x, left, left + w), clamp(y, top, top + h));
        context.strokeStyle = "#fff8cfaa";
        context.stroke();
        context.beginPath();
        context.arc(x, y, 2, 0, Math.PI * 2);
        context.fillStyle = "#fff8cf";
        context.fill();
      }
    }
  }

  inspect(selection) {
    this.selection = selection;
    $("details3d").hidden = !selection;
    $("selected3d").hidden = !selection;
    if (!selection) $("inspection3d").textContent = "Selecciona una región o un terminal.";
    else {
      const {layer, shape} = selection;
      const [left, bottom, right, top] = shape.footprint;
      const {origin, data} = this.scene;
      const bbox = [left, bottom, right, top].map((v, i) => format(v + origin[i % 2] * data.dbu));
      const height = shape.line || shape.ambiguous ? "Z sin espesor acreditado para esta huella."
        : `Z nominal ${format(shape.low)} a ${format(shape.high)} µm · espesor ${format(shape.high - shape.low)} µm.`;
      $("inspection3d").textContent = `${layer.name} · ${shape.gds} (${shape.name}) · ${layer.function}`;
      $("selected3d").textContent = `${layer.name} · ${format(right - left)} × ${format(top - bottom)} µm · Ver detalle`;
      $("details3d").textContent = `${shape.path} · Límites XY [${bbox.join(", ")}] µm · caja ${format(right - left)} × ${format(top - bottom)} µm. ${height} ${layer.assumption}`;
    }
    this.schedule();
  }

  inspectTerminal({name, gds, layer, original}) {
    this.inspect();
    $("inspection3d").textContent = `${name} · Terminal verificado en ${layer.name} (${gds})`;
    $("selected3d").textContent = `${name} · Terminal verificado · Ver detalle`;
    $("selected3d").hidden = false;
    $("details3d").hidden = false;
    $("details3d").textContent = `Punto XY del GDSII [${original.map(format).join(", ")}] µm · texto GDSII cotejado con puerto de Magic.`;
  }

  pick(x, y) {
    const rect = this.canvas.getBoundingClientRect();
    const ray = cameraRay(this.camera.describe(), 2 * (x - rect.left) / rect.width - 1,
      1 - 2 * (y - rect.top) / rect.height);
    this.inspect(pickScene(this.scene, ray, this.display(), this.states));
  }

  orbit(dx, dy) {
    this.camera.az -= dx;
    this.camera.el = clamp(this.camera.el + dy, -Math.PI / 2, Math.PI / 2);
    $("view3d").value = "custom";
    this.schedule();
  }

  bindCanvas() {
    const canvas = this.canvas;
    const end = (event) => {
      const item = this.pointers.get(event.pointerId);
      this.pointers.delete(event.pointerId);
      if (item && !item.moved && !item.pan && event.type === "pointerup" && this.scene) {
        this.pick(event.clientX, event.clientY);
      }
      if (!this.pointers.size) this.frame.classList.remove("dragging");
    };
    canvas.addEventListener("pointerdown", (event) => {
      if (!this.scene || event.button > 2) return;
      canvas.setPointerCapture(event.pointerId);
      this.pointers.set(event.pointerId, {x: event.clientX, y: event.clientY,
        pan: event.shiftKey || event.button > 0, moved: false, distance: 0});
      if (this.pointers.size > 1) for (const input of this.pointers.values()) input.moved = true;
    });
    canvas.addEventListener("pointermove", (event) => {
      const item = this.pointers.get(event.pointerId);
      if (!item) return;
      const dx = event.clientX - item.x, dy = event.clientY - item.y;
      const factor = 2 / this.frame.clientHeight;
      const other = this.pointers.size === 2 && [...this.pointers.values()].find((p) => p !== item);
      item.distance += Math.hypot(dx, dy);
      item.moved ||= item.distance > 4;
      if (item.moved) {
        this.frame.classList.add("dragging");
        if (other) {
          const previous = Math.hypot(item.x - other.x, item.y - other.y);
          const current = Math.hypot(event.clientX - other.x, event.clientY - other.y);
          if (previous > 6 && current > 6) this.zoom(previous / current);
          this.camera.pan(dx * factor / 2, dy * factor / 2);
        } else if (item.pan || event.shiftKey) this.camera.pan(dx * factor, dy * factor);
        else this.orbit(dx * .008, dy * .008);
      }
      item.x = event.clientX;
      item.y = event.clientY;
      this.schedule();
    });
    for (const name of ["pointerup", "pointercancel", "lostpointercapture"]) canvas.addEventListener(name, end);
    canvas.addEventListener("contextmenu", (event) => event.preventDefault());
    canvas.addEventListener("wheel", (event) => {
      event.preventDefault();
      const step = event.deltaMode === 1 ? 17 : event.deltaMode === 2 ? 140 : 1;
      this.zoom(Math.exp(clamp(event.deltaY * step, -280, 280) * .002));
    }, {passive: false});
    canvas.addEventListener("keydown", (event) => {
      if (!this.scene) return;
      const delta = {ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1]}[event.key];
      if (delta && event.shiftKey) this.camera.pan(delta[0] * .12, delta[1] * .12);
      else if (delta) this.orbit(delta[0] * .12, delta[1] * .12);
      else if (["+", "="].includes(event.key)) this.zoom(.8);
      else if (["-", "−"].includes(event.key)) this.zoom(1.25);
      else if (event.key.toLowerCase() === "f") this.fit();
      else if (event.key === "0") this.reset();
      else if (event.key === "Escape") this.inspect();
      else if (event.key === "Enter") {
        const rect = canvas.getBoundingClientRect();
        this.pick(rect.left + rect.width / 2, rect.top + rect.height / 2);
      } else return;
      event.preventDefault();
      this.schedule();
    });
  }
}
