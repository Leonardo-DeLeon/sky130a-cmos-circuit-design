const vertex = `#version 300 es
layout(location=0) in vec3 vertex;
layout(location=1) in vec4 xyBasis;
layout(location=2) in vec4 originHeights;
uniform vec3 eye, right, up, forward;
uniform vec4 projection;
uniform bool perspective, line;
uniform vec2 vertical;
out vec3 world;
flat out int reflected;
void main() {
  world = vec3(originHeights.xy + xyBasis.xy * vertex.x + xyBasis.zw * vertex.y,
    mix(originHeights.z, originHeights.w, vertex.z) * vertical.x + vertical.y);
  reflected = int(xyBasis.x * xyBasis.w < xyBasis.y * xyBasis.z);
  vec3 delta = world - eye;
  float depth = dot(delta, forward);
  float w = perspective ? depth : 1.0;
  gl_Position = vec4(dot(delta, right) * projection.x, dot(delta, up) * projection.y,
    depth * projection.z + projection.w - (line ? 0.00004 * w : 0.0), w);
}`;

const fragment = `#version 300 es
precision highp float;
precision highp int;
in vec3 world;
flat in int reflected;
uniform vec4 tint, clipPlane;
uniform bool line;
out vec4 pixel;
void main() {
  if (dot(clipPlane.xyz, world) > clipPlane.w) discard;
  if (line) { pixel = tint; return; }
  if (gl_FrontFacing == (reflected != 0) && dot(clipPlane.xyz, clipPlane.xyz) == 0.0) discard;
  vec3 n = normalize(cross(dFdx(world), dFdy(world)));
  float light = clamp(0.65 + 0.35 * dot(n, normalize(vec3(-0.35, -0.45, 0.9))), 0.47, 1.0);
  pixel = vec4(tint.rgb * light, tint.a);
}`;

function program(gl) {
  const result = gl.createProgram();
  for (const [type, source] of [[gl.VERTEX_SHADER, vertex], [gl.FRAGMENT_SHADER, fragment]]) {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    gl.attachShader(result, shader);
    gl.deleteShader(shader);
  }
  gl.linkProgram(result);
  if (!gl.getProgramParameter(result, gl.LINK_STATUS)) {
    const detail = [gl.getProgramInfoLog(result), ...gl.getAttachedShaders(result).map((s) => gl.getShaderInfoLog(s))]
      .filter(Boolean).join(" · ");
    gl.deleteProgram(result);
    throw new Error(detail);
  }
  gl.useProgram(result);
  return result;
}

function parseColor(color) {
  return [1, 3, 5].map((offset) => Number.parseInt(color.slice(offset, offset + 2), 16) / 255);
}

export const dot = (a, b) => a.reduce((sum, value, i) => sum + value * b[i], 0);
const sum = (a, b, factor = 1) => a.map((value, i) => value + b[i] * factor);
const unit = (a) => a.map((v) => v / Math.hypot(...a));
const fov = Math.PI / 8;

export class Camera3D {
  constructor() {
    this.target = [0, 0, 0];
    this.az = -2.13;
    this.el = .88;
    this.size = 1;
    this.aspect = 1;
    this.perspective = false;
  }

  describe() {
    const x = Math.cos(this.az), y = Math.sin(this.az), h = Math.cos(this.el), z = Math.sin(this.el);
    const right = [-y, x, 0], up = [-x * z, -y * z, h], forward = [-x * h, -y * h, -z];
    const distance = this.size / Math.tan(fov);
    // Mantener el ojo fuera del volumen también con zoom ortográfico.
    const eye = sum(this.target, forward, -(this.perspective ? distance : distance + this.span * 2));
    const near = Math.max(1e-5, this.span * .0005);
    const far = Math.max(near * 2, this.span * 12 + distance);
    const inv = this.perspective ? 1 / Math.tan(fov) : 1 / this.size;
    const projection = [inv / this.aspect, inv, this.perspective ? (far + near) / (far - near) : 2 / (far - near),
      this.perspective ? -2 * far * near / (far - near) : -(far + near) / (far - near)];
    return {eye, right, up, forward, projection, perspective: this.perspective, near, far};
  }

  fit(box) {
    this.target = box.min.map((value, i) => (value + box.max[i]) / 2);
    this.span = Math.hypot(...box.max.map((value, i) => value - box.min[i])) || 1;
    const {right, up, forward} = this.describe();
    let size = 0;
    for (const x of [box.min[0], box.max[0]]) {
      for (const y of [box.min[1], box.max[1]]) {
        for (const z of [box.min[2], box.max[2]]) {
          const offset = sum([x, y, z], this.target, -1);
          const depth = this.perspective ? dot(offset, forward) * Math.tan(fov) : 0;
          size = Math.max(size, Math.max(Math.abs(dot(offset, up)),
            Math.abs(dot(offset, right)) / this.aspect) * 1.16 - depth);
        }
      }
    }
    this.size = Math.max(size, this.span * .015);
  }

  pan(dx, dy) {
    const {right, up} = this.describe();
    this.target = sum(sum(this.target, right, -dx * this.size), up, dy * this.size);
  }

  zoom(factor) {
    this.size = Math.max(this.span * .012, Math.min(this.span * 25, this.size * factor));
  }
}

export function project(point, view, width, height) {
  const delta = sum(point, view.eye, -1);
  const depth = dot(delta, view.forward);
  const w = view.perspective ? depth : 1;
  return [(1 + dot(delta, view.right) * view.projection[0] / w) * width / 2,
    (1 - dot(delta, view.up) * view.projection[1] / w) * height / 2, depth];
}

export function cameraRay(view, x, y) {
  const plane = sum(sum([0, 0, 0], view.right, x / view.projection[0]), view.up, y / view.projection[1]);
  return view.perspective
    ? {origin: view.eye, direction: unit(sum(view.forward, plane))}
    : {origin: sum(view.eye, plane), direction: view.forward};
}

export class WebGLScene {
  constructor(gl) {
    this.gl = gl;
    this.shader = program(gl);
    const names = ["eye", "right", "up", "forward", "projection", "perspective", "line", "vertical", "clipPlane", "tint"];
    this.uniforms = Object.fromEntries(names.map((name) => [name, gl.getUniformLocation(this.shader, name)]));
    this.meshes = new Map();
    this.vaos = [];
    this.instanceBuffers = [];
    gl.enable(gl.DEPTH_TEST);
    gl.depthFunc(gl.LEQUAL);
    gl.clearColor(.058, .083, .135, 1);
    gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }

  buffer(values) {
    const gl = this.gl, buffer = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
    gl.bufferData(gl.ARRAY_BUFFER, Float32Array.from(values), gl.STATIC_DRAW);
    this.bytes += values.length * 4;
    return buffer;
  }

  batch(values, items, line) {
    const gl = this.gl, vao = gl.createVertexArray();
    this.vaos.push(vao);
    gl.bindVertexArray(vao);
    if (!this.meshes.has(values)) this.meshes.set(values, this.buffer(values));
    const vertexBuffer = this.meshes.get(values);
    gl.bindBuffer(gl.ARRAY_BUFFER, vertexBuffer);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
    const buffer = this.buffer(items);
    this.instanceBuffers.push(buffer);
    for (const [index, offset] of [[1, 0], [2, 16]]) {
      gl.enableVertexAttribArray(index);
      gl.vertexAttribPointer(index, 4, gl.FLOAT, false, 32, offset);
      gl.vertexAttribDivisor(index, 1);
    }
    return {vao, vertexBuffer, count: values.length / 3, instances: items.length / 8, line};
  }

  clear() {
    const gl = this.gl;
    gl.bindVertexArray(null);
    gl.bindBuffer(gl.ARRAY_BUFFER, null);
    for (const vao of this.vaos) gl.deleteVertexArray(vao);
    for (const buffer of this.instanceBuffers) gl.deleteBuffer(buffer);
    for (const buffer of this.meshes.values()) gl.deleteBuffer(buffer);
    this.vaos.length = this.instanceBuffers.length = 0;
    this.meshes.clear();
    this.groups = [];
    this.grid = undefined;
    this.selection = this.highlighted = undefined;
    this.bytes = 0;
  }

  setScene(scene) {
    this.clear();
    this.groups = scene.groups.map((group) => ({
      ...group, color: parseColor(group.layer.color),
      gpu: [...group.batches.values()].map(({vertices, entries, line}) =>
        this.batch(vertices, entries.flatMap(({transform, item}) => [...transform, item.low, item.high]), line)),
    }));
    const [x, y] = scene.size.map((value) => value / 2);
    const span = Math.max(x, y);
    const power = 10 ** Math.floor(Math.log10(span / 8));
    const step = [1, 2, 5, 10].map((n) => n * power).find((n) => span / n <= 10);
    const grid = [], [u, v] = [x, y].map((value) => Math.ceil(value / step) * step);
    for (let i = -Math.round(u / step); i <= Math.round(u / step); i++) grid.push(i * step, -v, 0, i * step, v, 0);
    for (let i = -Math.round(v / step); i <= Math.round(v / step); i++) grid.push(-u, i * step, 0, u, i * step, 0);
    this.grid = this.batch(grid, [1, 0, 0, 1, 0, 0, 0, 0], true);
  }

  draw(view, display, states, selected) {
    const gl = this.gl, u = this.uniforms;
    gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform3fv(u.eye, view.eye);
    gl.uniform3fv(u.right, view.right);
    gl.uniform3fv(u.up, view.up);
    gl.uniform3fv(u.forward, view.forward);
    gl.uniform4fv(u.projection, view.projection);
    gl.uniform1i(u.perspective, view.perspective);
    const plane = [0, 0, 0, 0];
    if (display.clip) {
      plane[display.clip.axis] = display.clip.sign;
      plane[3] = display.clip.at * display.clip.sign;
    }
    gl.uniform4fv(u.clipPlane, plane);

    const visible = this.groups.filter(({layer}) => states.get(layer.id).visible && states.get(layer.id).opacity);
    const opacity = ({layer}) => states.get(layer.id).opacity;
    const translucents = visible.filter((group) => opacity(group) < 1).sort((a, b) => {
      const height = ({layer}) => (layer.zMax ?? layer.plane) * display.factor + display.offset(layer);
      return (height(b) - height(a)) * view.forward[2];
    });
    const draw = (batch) => {
      gl.uniform1i(u.line, batch.line);
      gl.bindVertexArray(batch.vao);
      gl.drawArraysInstanced(batch.line ? gl.LINES : gl.TRIANGLES, 0, batch.count, batch.instances);
    };
    const drawGroups = (groups) => {
      for (const group of groups) {
        gl.uniform2f(u.vertical, display.factor, display.offset(group.layer));
        for (const batch of group.gpu) {
          const color = batch.line && group.layer.kind !== "mask" ? [.72, .81, .9] : group.color;
          gl.uniform4f(u.tint, ...color, batch.line ? opacity(group) * .74 : opacity(group));
          draw(batch);
        }
      }
    };
    drawGroups(visible.filter((group) => opacity(group) === 1));
    gl.enable(gl.BLEND);
    gl.depthMask(false);
    if (display.grid) {
      gl.uniform2f(u.vertical, 1, 0);
      gl.uniform4f(u.tint, .33, .43, .57, .34);
      draw(this.grid);
    }
    drawGroups(translucents);
    if (selected) {
      gl.uniform2f(u.vertical, 1, 0);
      gl.uniform4f(u.tint, 1, .96, .75, 1);
      draw(selected);
    }
    gl.depthMask(true);
    gl.disable(gl.BLEND);
    gl.bindVertexArray(null);
  }

  highlight(selection, display) {
    // Un búfer de contorno se reutiliza entre selecciones y cambios de vista.
    const gl = this.gl;
    if (!this.selection) {
      this.selection = this.batch([], [1, 0, 0, 1, 0, 0, 0, 0], true);
    }
    const {shape, layer} = selection;
    const lift = display.offset(layer);
    const bottom = shape.low * display.factor + lift, top = shape.high * display.factor + lift;
    if (this.highlighted?.shape === shape && this.highlighted.bottom === bottom && this.highlighted.top === top) {
      return this.selection;
    }
    const wire = [];
    for (const ring of shape.rings) for (const [i, [x, y]] of ring.entries()) {
      const [u, v] = ring[(i + 1) % ring.length];
      wire.push(x, y, top, u, v, top);
      if (bottom !== top) wire.push(x, y, bottom, u, v, bottom, x, y, bottom, x, y, top);
    }
    gl.bindBuffer(gl.ARRAY_BUFFER, this.selection.vertexBuffer);
    gl.bufferData(gl.ARRAY_BUFFER, Float32Array.from(wire), gl.DYNAMIC_DRAW);
    this.selection.count = wire.length / 3;
    this.highlighted = {shape, bottom, top};
    return this.selection;
  }
}
