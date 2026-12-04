import assert from "node:assert/strict";
import {readdirSync, readFileSync} from "node:fs";
import {buildScene, pickScene, tessellate, transformPoint, walkInstances} from "../geometria3d.js";
import {Camera3D, cameraRay, project} from "../webgl3d.js";

const read = (path) => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const stack = read("../datos/pila-sky130a.json");
const polygonArea = (points) => points.reduce((sum, [x, y], i) => {
  const [u, v] = points[(i + 1) % points.length];
  return sum + x * v - y * u;
}, 0) / 2;
const square = [[0, 0], [10, 0], [10, 10], [0, 10]];
const hole = [[2, 2], [2, 8], [8, 8], [8, 2]];
const concave = [[0, 0], [8, 0], [8, 5], [4, 2], [0, 5]];
const bridged = [...square, square[0], ...hole, hole[0], square[0]];
assert.equal(tessellate([square, hole]).reduce((sum, triangle) => sum + polygonArea(triangle), 0), 64);
assert.equal(tessellate([bridged]).reduce((sum, triangle) => sum + polygonArea(triangle), 0), 64);
assert.equal(tessellate([concave]).reduce((sum, triangle) => sum + polygonArea(triangle), 0), 28);
const synthetic = buildScene({
  top: "top", dbu: .1, bbox: [0, 0, 40, 45], terminals: [], layers: [{id: "68/20", name: "met1.drawing"}],
  cells: {
    top: {geometry: {}, instances: [{cell: "child", angle: 90, mag: 2, mirror: true,
      at: [0, 0], na: 2, nb: 2, a: [20, 0], b: [0, 25]}]},
    child: {geometry: {"68/20": [["p", [square, hole]]]}, instances: []},
  },
}, stack);
const [group] = synthetic.groups;
assert.equal(group.shapes.length, 4);
assert.equal(synthetic.instances.size, 5);
assert.equal(group.batches.size, 1);
const vertices = group.shapes[3].rings[0].map(([x, y]) => [
  Math.round(x * 10 + 20), Math.round(y * 10 + 22.5)]);
assert.deepEqual(vertices, [[20, 25], [20, 45], [40, 45], [40, 25]]);
const states = new Map([["met1", {visible: true, opacity: 1}]]);
const plane = {offset: () => 0, factor: 1};
const ray = (x, y) => ({origin: [x - 2, y - 2.25, 10], direction: [0, 0, -1]});
assert.equal(pickScene(synthetic, ray(.1, .1), plane, states).shape.path, "top / child [1 · 1,1]");
assert.equal(pickScene(synthetic, ray(.1, .1), {...plane, clip: {axis: 2, at: 1, sign: 1}}, states), undefined);
assert.equal(pickScene(synthetic, ray(.1, .1), {...plane, offset: () => 30}, states), undefined);
assert.equal(pickScene(synthetic, ray(.1, .1), {...plane, offset: () => 4, factor: 2}, states).shape.path,
  "top / child [1 · 1,1]");
assert.equal(pickScene(synthetic, ray(.1, .1), {...plane, factor: 10}, states), undefined);
assert.equal(pickScene(synthetic, ray(.1, .1), plane, new Map([["met1", {visible: false, opacity: 1}]])), undefined);
assert.equal(pickScene(synthetic, ray(.1, .1), plane, new Map([["met1", {visible: true, opacity: 0}]])), undefined);
assert.equal(pickScene(synthetic, ray(1, 1), plane, states), undefined);
const rotated = {
  top: "parent",
  cells: {parent: {instances: [{cell: "child", at: [2, -4], angle: 45, mag: 2, mirror: true, a: [0, 0], b: [0, 0]}]},
    child: {instances: []}},
};
walkInstances(rotated, (_, matrix, path) => {
  if (path === "parent") return;
  const [x, y] = transformPoint(matrix, [0, 3]);
  assert(Math.abs(x - (2 + 3 * Math.SQRT2)) < 1e-12);
  assert(Math.abs(y - (-4 - 3 * Math.SQRT2)) < 1e-12);
});
const camera = new Camera3D();
camera.az = -Math.PI / 2;
camera.el = Math.PI / 2;
camera.fit({min: [-2,-2,0], max: [2,2,2]});
assert(project([1, 0, 1], camera.describe(), 400, 400)[0] > 200);
assert(project([0, 1, 1], camera.describe(), 400, 400)[1] < 200);
for (const perspective of [false, true]) {
  camera.perspective = perspective;
  const view = camera.describe();
  const [x, y] = project([.4, -.6, 0], view, 400, 400);
  const ray = cameraRay(view, x / 200 - 1, 1 - y / 200);
  const t = -ray.origin[2] / ray.direction[2];
  assert(Math.abs(ray.origin[0] + t * ray.direction[0] - .4) < 1e-9);
  assert(Math.abs(ray.origin[1] + t * ray.direction[1] + .6) < 1e-9);
}

for (const entry of stack.layers) {
  if (entry.zMin !== null) {
    assert(Math.abs(entry.zMax - entry.zMin - entry.thickness) < 1e-10, entry.id);
    if (entry.over) assert(Math.abs(entry.zMax - entry.over.zMin - entry.over.thickness) < 1e-10, entry.id);
  } else assert.equal(entry.thickness, null);
}

const fixtures = ["INV", "NAND2", "FULL_ADDER", "CONTADOR4", "espejo_corriente", "OPAMP_2STAGE", "RING5"];
const folder = new URL("../datos/layouts/", import.meta.url);
const data = readdirSync(folder).map((name) => read(`../datos/layouts/${name}`)).sort((a, b) =>
  (fixtures.indexOf(a.top) + 8) % 8 - (fixtures.indexOf(b.top) + 8) % 8);
const audit = [];
for (const layout of data) {
  const scene = buildScene(layout, stack);
  const shapes = [];
  for (const {layer, shapes: all, batches} of scene.groups) {
    for (const shape of all) {
      assert(!shape.ambiguous, `${layout.top} ${layer.id} ${shape.footprint}`);
      shapes.push({gds: shape.gds, outline: shape.outline, low: shape.low,
        rings: shape.rings.map((ring) => ring.map((xy) => xy.map((v, i) => {
          const dbu = v / layout.dbu + scene.origin[i];
          assert(Math.abs(dbu - Math.round(dbu)) < 1e-7, `${layout.top} ${shape.path} DBU fraccionario`);
          return Math.round(dbu);
        }))),
      });
    }
    for (const {vertices, entries} of batches.values()) {
      if (entries[0].item.source[0] !== "b") continue;
      // Verifica la huella X-Y de la malla instanciada que se pasa al GPU.
      for (const {transform, item} of entries) {
        const xy = [];
        for (let i = 0; i < vertices.length; i += 3) xy.push(transformPoint(transform, vertices.slice(i, i + 2)));
        const unique = new Set(xy.map((p) => p.map((v, i) => Math.round(v / layout.dbu + scene.origin[i])).join(",")));
        assert.deepEqual(unique, new Set(item.rings[0].map((p) =>
          p.map((v, i) => Math.round(v / layout.dbu + scene.origin[i])).join(","))), item.path);
        for (let i = 0; i < vertices.length; i += 3) {
          const rounded = transformPoint(transform.map(Math.fround), vertices.slice(i, i + 2));
          assert(rounded.every((p, j) => Math.abs(p - xy[i / 3][j]) < layout.dbu * .05), item.path);
        }
      }
    }
  }
  audit.push({sha256: layout.sha256, top: layout.top, dbu: layout.dbu, bbox: layout.bbox,
    cells: Object.keys(layout.cells).length, instances: scene.instances.size, groups: scene.groups.length,
    terminals: scene.terminals.length, shapes});
}
console.log(JSON.stringify(audit));
