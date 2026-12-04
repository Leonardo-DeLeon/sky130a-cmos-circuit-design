const byId = (id) => document.getElementById(id);
const numberFormat = new Intl.NumberFormat("es-MX", {maximumFractionDigits: 6, useGrouping: false});
export const format = (value) => numberFormat.format(value);

function localPath(shapes) {
  const path = new Path2D();
  for (const [kind, data] of shapes) {
    if (kind === "b") {
      const [left, bottom, right, top] = data;
      path.rect(left, bottom, right - left, top - bottom);
    } else {
      const polygon = new Path2D();
      for (const ring of data) {
        const area = ring.reduce((total, [x, y], i) => {
          const [nx, ny] = ring[(i + 1) % ring.length];
          return total + x * ny - nx * y;
        }, 0);
        const points = (area > 0) === (ring === data[0]) ? ring : [...ring].reverse();
        polygon.moveTo(...points[0]);
        for (const point of points.slice(1)) polygon.lineTo(...point);
        polygon.closePath();
      }
      path.addPath(polygon);
    }
  }
  return path;
}

function renderPaths(data) {
  const paths = Object.fromEntries(data.layers.map(({id}) => [id, new Map()]));
  const local = Object.fromEntries(Object.entries(data.cells).map(([name, cell]) => [
    name, Object.entries(cell.geometry).map(([id, shapes]) => [id, localPath(shapes)]),
  ]));

  function visit(name, transform) {
    const cell = data.cells[name];
    const reflected = transform.a * transform.d - transform.b * transform.c < 0;
    for (const [id, path] of local[name]) {
      if (!paths[id].has(reflected)) paths[id].set(reflected, new Path2D());
      paths[id].get(reflected).addPath(path, transform);
    }
    for (const {cell: child, at, angle, mirror, mag, na, nb, a, b} of cell.instances) {
      for (let i = 0; i < (na || 1); i += 1) {
        for (let j = 0; j < (nb || 1); j += 1) {
          const x = at[0] + i * a[0] + j * b[0];
          const y = at[1] + i * a[1] + j * b[1];
          visit(child, transform.translate(x, y).rotate(angle).scale(mag, mirror ? -mag : mag));
        }
      }
    }
  }
  visit(data.top, new DOMMatrix());
  return paths;
}

export class LayoutViewer {
  #data;
  #paths;
  #visible = new Set();
  #scale = 1;
  #fitScale = 0;
  #offset = [0, 0];
  #width = 0;
  #height = 0;
  #ratio = 1;
  #measuring = false;
  #points = [];
  #cursor;
  #pointers = new Map();
  #frameRequest = 0;

  constructor() {
    this.canvas = byId("layout-canvas");
    this.frame = byId("canvas-frame");
    this.context = this.canvas.getContext("2d", {alpha: false});
    this.terminals = byId("terminals");
    this.layerList = byId("layers");

    new ResizeObserver(() => this.resize()).observe(this.canvas);
    byId("zoom-in").onclick = () => this.zoom(1.25);
    byId("zoom-out").onclick = () => this.zoom(0.8);
    byId("fit").onclick = () => this.fit();
    byId("reset").onclick = () => this.reset();
    byId("measure").onclick = () => this.measure(!this.#measuring);
    byId("all-layers").onclick = () => this.setLayers(true);
    byId("no-layers").onclick = () => this.setLayers(false);
    this.terminals.onchange = () => this.schedule();

    this.canvas.addEventListener("wheel", (event) => {
      if (!this.#data) return;
      event.preventDefault();
      const step = event.deltaMode === 1 ? 17 : event.deltaMode === 2 ? 140 : 1;
      this.zoom(Math.exp(-Math.max(-380, Math.min(380, event.deltaY * step)) * 0.0018),
        this.eventPoint(event));
    }, {passive: false});
    this.canvas.addEventListener("pointerdown", (event) => this.pointerDown(event));
    this.canvas.addEventListener("pointermove", (event) => this.pointerMove(event));
    this.canvas.addEventListener("pointerup", (event) => this.pointerUp(event));
    this.canvas.addEventListener("lostpointercapture", (event) => this.release(event.pointerId));
    this.canvas.addEventListener("pointercancel", (event) => this.release(event.pointerId));
    this.canvas.addEventListener("pointerleave", () => {
      if (!this.#pointers.size) {
        this.#cursor = undefined;
        this.schedule();
      }
    });
    this.canvas.addEventListener("keydown", (event) => this.key(event));
  }

  setData(data, message = "") {
    this.#data = data;
    this.#paths = data ? renderPaths(data) : undefined;
    this.#visible.clear();
    this.layerList.replaceChildren();
    byId("canvas-tools").hidden = !data;
    byId("scale").hidden = !data;
    byId("canvas-message").textContent = message;
    byId("canvas-message").hidden = !message;
    byId("top-name").textContent = data?.top ?? (message ? "Layout" : "Cargando…");
    byId("layer-count").textContent = data?.layers.length ?? "0";
    byId("terminal-count").textContent = data?.terminals.length ?? "0";
    this.terminals.disabled = !data?.terminals.length;
    byId("all-layers").disabled = !data;
    byId("no-layers").disabled = !data;
    for (const layer of data?.layers ?? []) {
      const row = document.createElement("label");
      row.className = "layer-row";
      row.title = `${layer.name} · ${layer.id}`;
      const checkbox = document.createElement("input");
      checkbox.type = "checkbox";
      checkbox.value = layer.id;
      checkbox.onchange = () => {
        if (checkbox.checked) this.#visible.add(layer.id);
        else this.#visible.delete(layer.id);
        this.schedule();
      };
      const swatch = document.createElement("span");
      swatch.className = "swatch";
      swatch.style.backgroundColor = layer.fill;
      swatch.style.borderColor = layer.frame;
      swatch.setAttribute("aria-hidden", "true");
      const name = document.createElement("span");
      name.className = "layer-name";
      name.textContent = layer.name;
      const code = document.createElement("code");
      code.textContent = layer.id;
      row.append(checkbox, swatch, name, code);
      this.layerList.append(row);
    }
    this.layerList.scrollTop = 0;
    this.#fitScale = 0;
    this.reset();
    // A tab can be hidden while its earlier data is replaced.
    this.resize();
  }

  setLayers(visible) {
    for (const checkbox of this.layerList.querySelectorAll("input")) {
      checkbox.checked = visible;
      if (visible) this.#visible.add(checkbox.value);
    }
    if (!visible) this.#visible.clear();
    this.schedule();
  }

  reset() {
    this.#pointers.clear();
    this.frame.classList.remove("dragging");
    this.setLayers(true);
    this.terminals.checked = !!this.#data?.terminals.length;
    this.measure(false);
    this.fit();
  }

  fit() {
    if (!this.#data || !this.#width || !this.#height) return;
    const [left, bottom, right, top] = this.#data.bbox;
    const paddingX = Math.min(145, this.#width / 2.7);
    const paddingY = Math.min(110, this.#height / 3);
    this.#fitScale = Math.min((this.#width - paddingX) / Math.max(1, right - left),
      (this.#height - paddingY) / Math.max(1, top - bottom));
    this.#scale = this.#fitScale;
    this.#offset = [this.#width / 2 - (left + right) * this.#scale / 2,
      this.#height / 2 + (bottom + top) * this.#scale / 2];
    this.schedule();
  }

  resize() {
    const rect = this.canvas.getBoundingClientRect();
    if (!rect.width || !rect.height) return;
    const ratio = window.devicePixelRatio || 1;
    if (this.#width === rect.width && this.#height === rect.height && this.#ratio === ratio) {
      if (!this.#fitScale) this.fit();
      return;
    }
    this.#width = rect.width;
    this.#height = rect.height;
    this.#ratio = ratio;
    this.canvas.width = Math.round(rect.width * ratio);
    this.canvas.height = Math.round(rect.height * ratio);
    this.fit();
    this.schedule();
  }

  world([x, y]) {
    return [(x - this.#offset[0]) / this.#scale, (this.#offset[1] - y) / this.#scale];
  }

  screen([x, y]) {
    return [x * this.#scale + this.#offset[0], this.#offset[1] - y * this.#scale];
  }

  zoom(factor, at = [this.#width / 2, this.#height / 2]) {
    if (!this.#data || !this.#fitScale) return;
    const [x, y] = this.world(at);
    // One native database unit can always be resolved at the upper zoom limit.
    const maxScale = Math.max(12, this.#fitScale * 64);
    this.#scale = Math.min(maxScale, Math.max(this.#fitScale / 8, this.#scale * factor));
    this.#offset = [at[0] - x * this.#scale, at[1] + y * this.#scale];
    this.schedule();
  }

  pan(x, y) {
    this.#offset[0] += x;
    this.#offset[1] += y;
    this.schedule();
  }

  eventPoint(event) {
    const {left, top} = this.canvas.getBoundingClientRect();
    return [event.clientX - left, event.clientY - top];
  }

  pointerDown(event) {
    if (!this.#data || event.button !== 0) return;
    const point = this.eventPoint(event);
    this.canvas.focus({preventScroll: true});
    this.canvas.setPointerCapture(event.pointerId);
    this.#pointers.set(event.pointerId, {point, start: point, moved: this.#pointers.size > 0});
    if (this.#pointers.size > 1) for (const pointer of this.#pointers.values()) pointer.moved = true;
    if (!this.#measuring) this.frame.classList.add("dragging");
  }

  pointerMove(event) {
    if (!this.#data) return;
    const point = this.eventPoint(event);
    const pointer = this.#pointers.get(event.pointerId);
    if (pointer) {
      const previous = pointer.point;
      pointer.point = point;
      const delta = [point[0] - previous[0], point[1] - previous[1]];
      pointer.moved ||= Math.hypot(point[0] - pointer.start[0], point[1] - pointer.start[1]) > 3;
      if (this.#pointers.size === 2) {
        const other = [...this.#pointers.entries()].find(([id]) => id !== event.pointerId)[1].point;
        const distance = Math.hypot(previous[0] - other[0], previous[1] - other[1]);
        if (distance > 0) this.zoom(Math.hypot(point[0] - other[0], point[1] - other[1]) / distance,
          [(previous[0] + other[0]) / 2, (previous[1] + other[1]) / 2]);
        this.pan(delta[0] / 2, delta[1] / 2);
      } else if (!this.#measuring && this.#pointers.size === 1) this.pan(...delta);
    }
    this.#cursor = point;
    if (this.#measuring) this.schedule();
  }

  pointerUp(event) {
    const pointer = this.#pointers.get(event.pointerId);
    if (pointer && this.#measuring && !pointer.moved) this.addPoint(this.eventPoint(event));
    this.release(event.pointerId);
  }

  release(id) {
    this.#pointers.delete(id);
    if (!this.#pointers.size) this.frame.classList.remove("dragging");
  }

  key(event) {
    if (!this.#data) return;
    const move = 36;
    switch (event.key.toLowerCase()) {
      case "+": case "=": this.zoom(1.25); break;
      case "-": this.zoom(0.8); break;
      case "arrowup": this.pan(0, move); break;
      case "arrowdown": this.pan(0, -move); break;
      case "arrowleft": this.pan(move, 0); break;
      case "arrowright": this.pan(-move, 0); break;
      case "f": this.fit(); break;
      case "0": this.reset(); break;
      case "m": this.measure(!this.#measuring); break;
      case "escape": this.measure(false); break;
      case "enter":
        if (!this.#measuring) return;
        this.addPoint([this.#width / 2, this.#height / 2]); break;
      default: return;
    }
    event.preventDefault();
  }

  measure(enabled) {
    this.#measuring = enabled && !!this.#data;
    this.#points = [];
    this.#cursor = undefined;
    this.frame.classList.toggle("measuring", this.#measuring);
    byId("measure").setAttribute("aria-pressed", this.#measuring);
    byId("canvas-help").textContent = this.#measuring
      ? "Marca dos puntos · Esc para salir"
      : "Arrastra para desplazar · Usa la rueda para ampliar";
    this.schedule();
  }

  addPoint(point) {
    if (this.#points.length === 2) this.#points = [];
    this.#points.push(this.world(point).map(Math.round));
    this.schedule();
  }

  schedule() {
    if (this.#frameRequest) return;
    this.#frameRequest = requestAnimationFrame(() => {
      this.#frameRequest = 0;
      this.draw();
    });
  }

  grid(ctx) {
    const step = 22;
    const x0 = ((this.#offset[0] % step) + step) % step;
    const y0 = ((this.#offset[1] % step) + step) % step;
    ctx.fillStyle = "#101727";
    ctx.fillRect(0, 0, this.#width, this.#height);
    ctx.fillStyle = "#35405a";
    for (let x = x0; x < this.#width; x += step) {
      for (let y = y0; y < this.#height; y += step) ctx.fillRect(Math.floor(x), Math.floor(y), 1, 1);
    }
  }

  drawLayers(ctx) {
    ctx.save();
    ctx.translate(...this.#offset);
    ctx.scale(this.#scale, -this.#scale);
    const rank = (layer) => {
      const [number, purpose] = layer.id.split("/").map(Number);
      if (purpose === 44) return 200 + number;
      if (purpose === 16) return 400 + number;
      if (purpose === 5) return 600 + number;
      return number;
    };
    const styles = [...this.#data.layers].sort((a, b) => rank(a) - rank(b) || a.order - b.order);
    for (const layer of styles) {
      if (!this.#visible.has(layer.id)) continue;
      const entries = this.#paths[layer.id];
      for (const path of entries.values()) {
        ctx.globalAlpha = layer.id === "64/20" ? .18 : layer.id.endsWith("/44") ? .72 : .35;
        ctx.fillStyle = layer.fill;
        ctx.fill(path, "nonzero");
        ctx.globalAlpha = .82;
        ctx.strokeStyle = layer.frame;
        ctx.lineWidth = .9 / this.#scale;
        ctx.stroke(path);
      }
    }
    ctx.restore();
  }

  drawLabels(ctx) {
    if (!this.terminals.checked) return;
    const boxes = [];
    ctx.font = "600 11px Consolas, monospace";
    for (const [id, name, px, py] of this.#data.terminals) {
      if (!this.#visible.has(id)) continue;
      const [x, y] = this.screen([px, py]);
      if (x < 1 || x >= this.#width || y < 1 || y >= this.#height) continue;
      const width = ctx.measureText(name).width + 10;
      const left = Math.min(this.#width - width - 2, Math.max(2, x + 6));
      let top = y - 21;
      while (boxes.some(([bx, by, bw]) => left < bx + bw + 2 && bx < left + width + 2
        && Math.abs(by - top) < 17)) top += 18;
      if (top > this.#height - 19) top = Math.max(1, y - 38);
      top = Math.max(1, top);
      boxes.push([left, top, width]);
      ctx.fillStyle = "#eff1ff";
      ctx.beginPath();
      ctx.arc(x, y, 2.3, 0, Math.PI * 2);
      ctx.fill();
      ctx.strokeStyle = "#9fadd4";
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(left, top + 15);
      ctx.stroke();
      ctx.fillStyle = "#171f34ed";
      ctx.fillRect(left, top, width, 16);
      ctx.fillStyle = "#f4f3ff";
      ctx.fillText(name, left + 5, top + 11.5);
    }
  }

  drawMeasurement(ctx) {
    const output = byId("measurement");
    output.hidden = !this.#measuring;
    if (!this.#measuring) return;
    const [first, second] = this.#points;
    let text = first ? "Selecciona el segundo punto" : "Selecciona el primer punto";
    if (first) {
      const a = this.screen(first);
      const b = second ? this.screen(second) : this.#cursor ?? a;
      ctx.strokeStyle = "#fff0a2";
      ctx.fillStyle = "#fff0a2";
      ctx.lineWidth = 1.5;
      ctx.setLineDash([4, 3]);
      ctx.beginPath();
      ctx.moveTo(...a);
      ctx.lineTo(...b);
      ctx.stroke();
      ctx.setLineDash([]);
      for (const [x, y] of [a, b]) {
        ctx.beginPath();
        ctx.arc(x, y, 3, 0, Math.PI * 2);
        ctx.fill();
      }
      if (second) {
        const dx = (second[0] - first[0]) * this.#data.dbu;
        const dy = (second[1] - first[1]) * this.#data.dbu;
        text = `${format(Math.hypot(dx, dy))} µm · Δx ${format(dx)} µm · Δy ${format(dy)} µm`;
      }
    }
    if (output.textContent !== text) output.textContent = text;
  }

  drawScale() {
    const physical = 90 * this.#data.dbu / this.#scale;
    const factor = 10 ** Math.floor(Math.log10(physical));
    const length = ([5, 2, 1].find((n) => n * factor <= physical) ?? 1) * factor;
    byId("scale-text").textContent = `${format(length)} µm`;
    byId("scale-bar").style.width = `${length * this.#scale / this.#data.dbu}px`;
    byId("zoom-level").textContent = `${Math.round(100 * this.#scale / this.#fitScale)} %`;
  }

  draw() {
    const ctx = this.context;
    ctx.setTransform(this.#ratio, 0, 0, this.#ratio, 0, 0);
    this.grid(ctx);
    if (this.#data && this.#fitScale) {
      this.drawLayers(ctx);
      this.drawLabels(ctx);
      this.drawScale();
    } else {
      byId("zoom-level").textContent = "";
    }
    this.drawMeasurement(ctx);
  }
}
