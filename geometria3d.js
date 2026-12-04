// Los puntos locales permanecen en DBU. Las matrices afines de instancia también
// se componen en DBU antes de convertir las posiciones al espacio de la escena.
const identity = [1, 0, 0, 1, 0, 0];
const radians = Math.PI / 180;
const epsilon = 1e-8;

export function transformPoint([a, b, c, d, x, y], [u, v]) {
  return [a * u + c * v + x, b * u + d * v + y];
}

export function walkInstances(data, visit, cell = data.top, matrix = identity, path = data.top) {
  visit(data.cells[cell], matrix, path);
  for (const [index, ref] of data.cells[cell].instances.entries()) {
    const [a, b, c, d] = matrix;
    const angle = ref.angle * radians;
    const s = Math.sin(angle) * ref.mag, r = Math.cos(angle) * ref.mag;
    const mirror = ref.mirror ? -1 : 1;
    for (let i = 0; i < (ref.na || 1); i++) {
      for (let j = 0; j < (ref.nb || 1); j++) {
        const position = ref.at.map((v, k) => v + i * ref.a[k] + j * ref.b[k]);
        const next = [
          a * r + c * s, b * r + d * s, (c * r - a * s) * mirror, (d * r - b * s) * mirror,
          ...transformPoint(matrix, position),
        ];
        const location = `${path} / ${ref.cell} [${index + 1}${ref.na ? ` · ${i + 1},${j + 1}` : ""}]`;
        walkInstances(data, visit, ref.cell, next, location);
      }
    }
  }
}

function rectangle(left, bottom, right, top) {
  return [[left, bottom], [right, bottom], [right, top], [left, top]];
}

function signedArea(ring) {
  return ring.reduce((sum, [x, y], i) => {
    const [u, v] = ring[(i + 1) % ring.length];
    return sum + x * v - y * u;
  }, 0);
}

// El relleno par-impar se descompone entre las ordenadas de los vértices.
// Admite huecos y los puentes de ancho cero usados al serializar contornos GDSII.
export function tessellate(rings) {
  const edges = rings.flatMap((ring) => ring.map((from, i) => [from, ring[(i + 1) % ring.length]]));
  const levels = [...new Set(edges.map(([[, y]]) => y))].sort((a, b) => a - b);
  const faces = [];
  const at = ([[x0, y0], [x1, y1]], y) => x0 + (x1 - x0) * (y - y0) / (y1 - y0);
  for (let i = 1; i < levels.length; i++) {
    const lo = levels[i - 1], hi = levels[i], mid = (lo + hi) / 2;
    const crossing = edges.filter(([[, a], [, b]]) => mid > Math.min(a, b) && mid < Math.max(a, b));
    crossing.sort((a, b) => at(a, mid) - at(b, mid));
    if (crossing.length % 2) throw new Error("Contorno GDSII abierto");
    for (let j = 0; j < crossing.length; j += 2) {
      const left = crossing[j], right = crossing[j + 1];
      if (at(left, mid) === at(right, mid)) continue;
      const a = [at(left, lo), lo], b = [at(right, lo), lo];
      const c = [at(right, hi), hi], d = [at(left, hi), hi];
      if (a[0] < b[0]) faces.push([a, b, c]);
      if (d[0] < c[0]) faces.push([a, c, d]);
    }
  }
  return faces;
}

function mesh(rings) {
  const solid = [], outline = [], cap = [];
  const vertex = ([x, y], z) => [x, y, z];
  for (const [a, b, c] of tessellate(rings)) {
    cap.push(...vertex(a, 1), ...vertex(b, 1), ...vertex(c, 1));
    solid.push(...vertex(c, 0), ...vertex(b, 0), ...vertex(a, 0));
  }
  solid.push(...cap);
  const walls = new Map();
  for (const [i, ring] of rings.entries()) {
    const points = (signedArea(ring) > 0) === (i === 0) ? ring : [...ring].reverse();
    for (const [j, a] of points.entries()) {
      const b = points[(j + 1) % points.length];
      if (a[0] === b[0] && a[1] === b[1]) continue;
      const key = `${a}/${b}`, reverse = `${b}/${a}`;
      if (walls.has(reverse)) walls.delete(reverse);
      else walls.set(key, [a, b]);
    }
  }
  for (const [a, b] of walls.values()) {
    outline.push(...vertex(a, 1), ...vertex(b, 1));
    solid.push(...vertex(a, 0), ...vertex(b, 0), ...vertex(b, 1),
      ...vertex(a, 0), ...vertex(b, 1), ...vertex(a, 1));
  }
  return {solid, outline, cap};
}

const rectangleMesh = mesh([rectangle(0, 0, 1, 1)]);

export function layerIndex(stack) {
  const byId = new Map(stack.layers.map((layer) => [layer.id, layer]));
  const byGds = new Map(stack.layers.flatMap((layer) => layer.gds.map((id) => [id, {layer, outline: false}])));
  for (const {layer, pinDatatype, labelDatatype, surface} of stack.annotations) {
    for (const datatype of [pinDatatype, labelDatatype]) {
      byGds.set(`${layer}/${datatype}`, {layer: byId.get(surface), outline: true});
    }
  }
  return byGds;
}

function bounds(rings) {
  const box = [Infinity, Infinity, -Infinity, -Infinity];
  for (const ring of rings) for (const [x, y] of ring) {
    box[0] = Math.min(box[0], x);
    box[1] = Math.min(box[1], y);
    box[2] = Math.max(box[2], x);
    box[3] = Math.max(box[3], y);
  }
  return box;
}

function within(point, box) {
  return point[0] >= box[0] - epsilon && point[0] <= box[2] + epsilon
    && point[1] >= box[1] - epsilon && point[1] <= box[3] + epsilon;
}

function inside(point, rings) {
  const [x, y] = point;
  let hit = false;
  for (const ring of rings) {
    for (const [i, [x0, y0]] of ring.entries()) {
      const [x1, y1] = ring[(i + 1) % ring.length];
      if (Math.abs((x - x0) * (y1 - y0) - (y - y0) * (x1 - x0)) < epsilon
        && within(point, [Math.min(x0, x1), Math.min(y0, y1), Math.max(x0, x1), Math.max(y0, y1)])) return true;
      if ((y0 > y) !== (y1 > y) && x < x0 + (x1 - x0) * (y - y0) / (y1 - y0)) hit = !hit;
    }
  }
  return hit;
}

function overlaps(a, b) {
  return a[0] < b[2] - epsilon && a[2] > b[0] + epsilon
    && a[1] < b[3] - epsilon && a[3] > b[1] + epsilon;
}

function axisAligned({source, rings}) {
  const ring = rings[0];
  return source[0] === "b" && ring.every(([x, y], i) => {
    const [u, v] = ring[(i + 1) % ring.length];
    return Math.abs(x - u) < epsilon || Math.abs(y - v) < epsilon;
  });
}

function subtractBox(box, mask) {
  if (!overlaps(box, mask)) return [box];
  const [l, b, r, t] = box;
  const [x, y, u, v] = [Math.max(l, mask[0]), Math.max(b, mask[1]), Math.min(r, mask[2]), Math.min(t, mask[3])];
  return [[l, b, x, t], [u, b, r, t], [x, b, u, y], [x, v, u, t]]
    .filter(([a, b, c, d]) => c - a > epsilon && d - b > epsilon);
}

function fullyCovered(shape, candidates) {
  // Una puerta puede estar dibujada con varios rectángulos contiguos.
  if (axisAligned(shape) && candidates.every(axisAligned)) {
    let uncovered = [shape.footprint];
    for (const {footprint} of candidates) uncovered = uncovered.flatMap((box) => subtractBox(box, footprint));
    return uncovered.length === 0;
  }
  return candidates.some(({rings, source}) =>
    source[0] === "b" && shape.rings[0].every((p) => inside(p, rings)));
}

export function buildScene(data, stack) {
  const mapping = layerIndex(stack);
  const [l, b, r, t] = data.bbox;
  const scale = data.dbu;
  const origin = [(l + r) / 2, (b + t) / 2];
  const point = (xy) => xy.map((v, i) => (v - origin[i]) * scale);
  const sourceMeshes = new WeakMap();
  const groups = new Map();
  const physical = new Map();
  const instances = new Set();
  const colors = new Map(data.layers.map(({id, name}) => [id, name]));
  walkInstances(data, (cell, matrix, path) => {
    instances.add(path);
    const [a, b, c, d] = matrix;
    for (const [gds, records] of Object.entries(cell.geometry)) {
      const spec = mapping.get(gds);
      if (!spec) throw new Error(`Capa GDSII sin definición 3D (${gds})`);
      const {layer, outline} = spec;
      if (!groups.has(layer.id)) groups.set(layer.id, {layer, batches: new Map(), shapes: [], ids: new Set()});
      const group = groups.get(layer.id);
      group.ids.add(gds);
      for (const record of records) {
        const [kind, shape] = record;
        let geometry = sourceMeshes.get(record);
        if (!geometry) {
          const rings = kind === "b" ? [rectangle(...shape)] : shape;
          geometry = {rings, mesh: kind === "b" ? rectangleMesh : mesh(rings)};
          sourceMeshes.set(record, geometry);
        }
        const rings = geometry.rings.map((ring) => ring.map((xy) => point(transformPoint(matrix, xy))));
        const footprint = bounds(rings);
        let transform = [a * scale, b * scale, c * scale, d * scale, ...point(matrix.slice(4))];
        if (kind === "b") {
          const [x0, y0, x1, y1] = shape;
          transform = [a * (x1 - x0) * scale, b * (x1 - x0) * scale,
            c * (y1 - y0) * scale, d * (y1 - y0) * scale, ...rings[0][0]];
        }
        const item = {gds, name: colors.get(gds), path, rings, footprint, source: record, matrix};
        const line = outline || layer.kind === "mask";
        const plane = outline ? layer.zMax : layer.plane;
        Object.assign(item, {outline, line, low: plane ?? layer.zMin, high: plane ?? layer.zMax});
        const vertices = line ? geometry.mesh.outline : geometry.mesh.solid;
        if (!group.batches.has(vertices)) group.batches.set(vertices, {vertices, line, entries: []});
        group.batches.get(vertices).entries.push({transform, item});
        group.shapes.push(item);
        if (!outline) {
          if (!physical.has(layer.id)) physical.set(layer.id, []);
          physical.get(layer.id).push(item);
        }
      }
    }
  });

  // En este catálogo los contactos caen dentro o fuera de la unión inferior.
  // Para un solape parcial se conserva XY y la cota nominal se marca como incierta.
  for (const {layer, shapes} of groups.values()) {
    if (!layer.over) continue;
    const support = physical.get(layer.over.layer) ?? [];
    for (const shape of shapes) {
      if (shape.outline) continue;
      const candidates = support.filter((candidate) => overlaps(shape.footprint, candidate.footprint));
      if (fullyCovered(shape, candidates)) shape.low = layer.over.zMin;
      else if (candidates.length) shape.ambiguous = true;
    }
  }

  const terminals = data.terminals.map(([gds, name, x, y]) => {
    const layer = mapping.get(gds)?.layer;
    return {name, gds, layer, xy: point([x, y]), original: [x * scale, y * scale]};
  }).filter(({layer}) => layer);
  const reference = stack.layers.find(({kind}) => kind === "reference");
  return {
    data, origin, groups: [...groups.values()].sort((a, b) => a.layer.order - b.layer.order),
    terminals, instances, reference, size: [(r - l) * scale, (t - b) * scale],
  };
}

function onVisibleSide(point, clip) {
  return !clip || clip.sign * (point[clip.axis] - clip.at) <= epsilon;
}

export function pickScene(scene, ray, display, states) {
  let nearest = Infinity, selection;
  for (const {layer, shapes} of scene.groups) {
    const state = states.get(layer.id);
    if (!state.visible || state.opacity === 0) continue;
    const order = display.offset(layer);
    for (const shape of shapes) {
      if (shape.line && layer.kind !== "mask") continue;
      const bottom = shape.low * display.factor + order, top = shape.high * display.factor + order;
      const [left, floor, right, ceil] = shape.footprint;
      // Intersección de la caja como filtro antes de comprobar la huella y paredes.
      let near = 0, far = nearest;
      for (const [axis, lo, hi] of [[0, left, right], [1, floor, ceil], [2, bottom, top]]) {
        const v = ray.direction[axis], o = ray.origin[axis];
        if (Math.abs(v) < epsilon) {
          if (o < lo - epsilon || o > hi + epsilon) far = -1;
        } else {
          const a = (lo - o) / v, b = (hi - o) / v;
          near = Math.max(near, Math.min(a, b));
          far = Math.min(far, Math.max(a, b));
        }
      }
      if (near > far + epsilon) continue;
      const accept = (distance) => {
        if (distance < 0 || distance >= nearest) return;
        const p = ray.origin.map((v, i) => v + distance * ray.direction[i]);
        if (onVisibleSide(p, display.clip) && inside(p, shape.rings)) {
          nearest = distance;
          selection = {shape, layer};
        }
      };
      if (Math.abs(ray.direction[2]) > epsilon) {
        for (const z of [top, bottom]) accept((z - ray.origin[2]) / ray.direction[2]);
      }
      if (top === bottom) continue;
      const [x, y] = ray.origin, [dx, dy] = ray.direction;
      for (const ring of shape.rings) for (const [i, [ax, ay]] of ring.entries()) {
        const [bx, by] = ring[(i + 1) % ring.length];
        const u = bx - ax, v = by - ay, determinant = dx * v - dy * u;
        if (Math.abs(determinant) < epsilon) continue;
        const distance = ((ax - x) * v - (ay - y) * u) / determinant;
        const edge = ((ax - x) * dy - (ay - y) * dx) / determinant;
        const z = ray.origin[2] + distance * ray.direction[2];
        if (edge >= -epsilon && edge <= 1 + epsilon && z >= bottom - epsilon && z <= top + epsilon) accept(distance);
      }
    }
  }
  return selection;
}
