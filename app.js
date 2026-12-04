import {LayoutViewer, format} from "./layout.js";

const $ = (id) => document.getElementById(id);
const pad = (id) => String(id).padStart(2, "0");
const url = (file) => new URL(`datos/${file}`, document.baseURI);
const tabs = [...document.querySelectorAll("[role=tab]")];
const viewer = new LayoutViewer();
const nav = $("navigation");
const query = $("query");
const tabNames = tabs.map((button) => button.dataset.tab);
const labels = {
  definitiva: "Definitiva",
  didactica: "Variante didáctica",
  subcelda: "Subcelda",
};

let catalog;
let activity;
let currentRequest;
let layoutRequest;
let tabController;
let layout3dRequest;
let viewer3d;
let selected = {id: 1, variant: null, layout: 0, tab: "layout"};
let activitySelection = 0;
let renderedTab = "";

function node(tag, text = "", className = "") {
  const element = document.createElement(tag);
  if (text) element.textContent = text;
  if (className) element.className = className;
  return element;
}

async function request(path, signal, text = false) {
  const response = await fetch(url(path), {signal});
  if (!response.ok) throw new Error(`${response.status} al abrir ${path}`);
  return text ? response.text() : response.json();
}

function normalized(value) {
  return value.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().replaceAll("_", " ");
}

function openNavigation(open) {
  $("sidebar").classList.toggle("open", open);
  $("open-nav").setAttribute("aria-expanded", open);
}

function buildNav() {
  const needles = normalized(query.value.trim()).split(/\s+/).filter(Boolean);
  const entries = catalog.activities.filter((a) => {
    const term = normalized([pad(a.id), a.code, a.name, a.description, ...a.search].join(" "));
    return needles.every((needle) => term.includes(needle));
  });
  nav.replaceChildren();
  $("activity-count").textContent = needles.length ? `${entries.length} de 27` : "27 actividades";
  catalog.categories.forEach((name, index) => {
    const matches = entries.filter((a) => a.category === index);
    if (!matches.length) return;
    const group = node("section", "", "nav-group");
    group.append(node("h3", name));
    for (const a of matches) {
      const button = node("button", "", "nav-entry");
      button.type = "button";
      button.dataset.id = a.id;
      button.setAttribute("aria-current", selected.id === a.id ? "true" : "false");
      const arrow = node("span", "›", "nav-arrow");
      arrow.setAttribute("aria-hidden", "true");
      button.append(node("span", pad(a.id), "nav-id"), node("span", a.name), arrow);
      button.onclick = () => {
        openNavigation(false);
        navigate({id: a.id, variant: null, layout: 0, tab: selected.tab});
      };
      group.append(button);
    }
    nav.append(group);
  });
  if (!entries.length) nav.append(node("p", "Sin coincidencias.", "nav-empty"));
}

function currentNav(scroll = false) {
  for (const button of nav.querySelectorAll(".nav-entry")) {
    const active = Number(button.dataset.id) === selected.id;
    button.setAttribute("aria-current", active);
    if (active && scroll) button.scrollIntoView({block: "nearest"});
  }
}

function fromHash() {
  const fields = location.hash.slice(1).split("/");
  return {
    id: Number(fields[0]) || 1,
    variant: /^\d+$/.test(fields[1] ?? "") ? Number(fields[1]) : null,
    layout: /^\d+$/.test(fields[2] ?? "") ? Number(fields[2]) : 0,
    tab: tabNames.includes(fields[3]) ? fields[3] : "layout",
  };
}

function navigate(next, replace = false) {
  const hash = `#${pad(next.id)}/${next.variant ?? "-"}/${next.layout}/${next.tab}`;
  if (location.hash === hash) return;
  if (replace) history.replaceState(null, "", hash);
  else history.pushState(null, "", hash);
  apply(next);
}

function setSelect(select, options, active) {
  select.replaceChildren(...options.map((name, i) => new Option(name, i, false, i === active)));
}

function setTabs() {
  for (const button of tabs) {
    const active = button.dataset.tab === selected.tab;
    button.setAttribute("aria-selected", active);
    button.tabIndex = active ? 0 : -1;
    $(button.getAttribute("aria-controls")).hidden = !active;
  }
  if (selected.tab === "layout") viewer.resize();
}

function cancelTab() {
  tabController?.abort();
  layout3dRequest?.abort();
  viewer3d?.clear();
  for (const name of ["esquema", "resultados", "procedencia"]) $(`panel-${name}`).replaceChildren();
  renderedTab = "";
}

function showActivity(item) {
  $("category").textContent = catalog.categories[item.category];
  $("number").textContent = `Actividad ${pad(item.id)} · ${item.code}`;
  $("title").textContent = item.name;
  $("description").textContent = item.description;
  document.title = `${item.code} · Visor SKY130A`;
}

function resetLayoutLoading() {
  viewer.setData(undefined, "Cargando geometría…");
  $("top-name").textContent = "Cargando…";
  for (const id of ["dimensions", "hierarchy", "drc-value", "lvs-value"]) {
    $(id).textContent = "—";
    $(id).classList.remove("conform");
  }
  $("layout-select").hidden = true;
  $("shared-layout").hidden = true;
}

async function apply(next) {
  const target = catalog.activities.find((item) => item.id === next.id) ?? catalog.activities[0];
  const previous = selected;
  selected = {...next, id: target.id};
  currentNav(true);
  showActivity(target);
  setTabs();
  $("activity-error").hidden = true;
  cancelTab();

  if (activity?.id !== selected.id) {
    const serial = ++activitySelection;
    activity = undefined;
    layoutRequest?.abort();
    currentRequest?.abort();
    currentRequest = new AbortController();
    resetLayoutLoading();
    if (selected.tab === "layout3d") status3d("Cargando geometría 3D…", true);
    $("variant-control").hidden = true;
    $("panels").setAttribute("aria-busy", "true");
    try {
      const result = await request(target.file, currentRequest.signal);
      if (serial !== activitySelection) return;
      activity = result;
    } catch (error) {
      if (error.name === "AbortError" || serial !== activitySelection) return;
      $("panels").setAttribute("aria-busy", "false");
      showError(`No se pudo abrir el catálogo de la actividad. ${error.message}`);
      return;
    }
    showVariant(true);
  } else {
    const changed = previous.id !== selected.id
      || (previous.variant ?? activity.default) !== (selected.variant ?? activity.default)
      || previous.layout !== selected.layout;
    showVariant(changed);
  }
}

function showError(message) {
  $("activity-error").textContent = message;
  $("activity-error").hidden = false;
}

function variantNow() {
  return activity.variants[selected.variant ?? activity.default] ?? activity.variants[activity.default];
}

function showVariant(changed) {
  if (!activity.variants[selected.variant]) selected.variant = activity.default;
  const variant = variantNow();
  if (!variant.layouts[selected.layout]) selected.layout = 0;
  $("variant-control").hidden = activity.variants.length < 2;
  setSelect($("variants"), activity.variants.map(({name}) => name), selected.variant);
  const select = $("layout-select");
  select.hidden = variant.layouts.length < 2;
  setSelect(select, variant.layouts.map(({top}) => top), selected.layout);
  const select3d = $("layout-select3d");
  select3d.hidden = select.hidden;
  setSelect(select3d, variant.layouts.map(({top}) => top), selected.layout);
  if (changed) {
    layoutRequest?.abort();
    layoutRequest = undefined;
    if (selected.tab !== "layout") resetLayoutLoading();
  }
  $("panels").setAttribute("aria-busy", "false");
  if (selected.tab === "layout") {
    if (changed || !layoutRequest) loadLayout(variant);
  } else if (selected.tab === "layout3d") {
    loadLayout3d(variant);
  } else {
    renderDocument(variant);
  }
}

function status3d(message, loading = false) {
  $("content3d").hidden = true;
  $("message3d").hidden = false;
  $("status3d").textContent = message;
  $("back2d").hidden = loading;
}

async function loadLayout3d(variant) {
  const item = variant.layouts[selected.layout];
  if (!item) {
    status3d("Esta variante cuenta con evidencia esquemática. Su layout 3D requiere un GDSII acreditado.");
    return;
  }
  const controller = new AbortController();
  layout3dRequest = controller;
  status3d("Cargando geometría 3D…", true);
  try {
    const [{Layout3D}, data, stack] = await Promise.all([
      import("./layout3d.js"),
      request(item.geometry, controller.signal),
      request("pila-sky130a.json", controller.signal),
    ]);
    if (controller.signal.aborted) return;
    viewer3d ??= new Layout3D(status3d);
    if (!viewer3d.available()) {
      status3d("Este navegador requiere WebGL 2 disponible para abrir el layout tridimensional.");
      return;
    }
    $("message3d").hidden = true;
    $("content3d").hidden = false;
    viewer3d.setData(data, stack);
  } catch (error) {
    if (!controller.signal.aborted) {
      viewer3d?.clear();
      status3d(`No se pudo abrir el Layout 3D. ${error.message}`);
    }
  }
}

async function loadLayout(variant) {
  const item = variant.layouts[selected.layout];
  const controller = new AbortController();
  layoutRequest = controller;
  resetLayoutLoading();
  $("layout-select").hidden = variant.layouts.length < 2;
  if (!item) {
    viewer.setData(undefined, "Esta variante cuenta con evidencia esquemática.");
    return;
  }
  try {
    const data = await request(item.geometry, controller.signal);
    if (controller.signal.aborted) return;
    viewer.setData(data);
    const [left, bottom, right, top] = data.bbox;
    $("dimensions").textContent = `${format((right - left) * data.dbu)} × ${format((top - bottom) * data.dbu)} µm`;
    $("hierarchy").textContent = `${item.cells} ${item.cells === 1 ? "celda" : "celdas"} · ${format(data.dbu)} µm`;
    const drc = variant.drc.length && variant.drc.every(({ok}) => ok);
    const lvs = variant.lvs.length && variant.lvs.every(({ok}) => ok);
    $("drc-value").textContent = drc ? "0 violaciones" : "Consultar registros";
    $("lvs-value").textContent = lvs ? "Coincidencia única" : "Consultar registros";
    $("drc-value").classList.toggle("conform", !!drc);
    $("lvs-value").classList.toggle("conform", !!lvs);
    const peers = (catalog.shared[item.binary.sha256] ?? []).filter((ref) => ref.number !== selected.id);
    const shared = $("shared-layout");
    shared.hidden = !peers.length;
    if (peers.length) shared.replaceChildren(document.createTextNode("GDSII compartido con "),
      ...peers.map((ref) => {
        const link = node("a", `actividad ${pad(ref.number)} · ${ref.name}`);
        link.href = `#${pad(ref.number)}/${ref.variant}/0/layout`;
        return link;
      }));
  } catch (error) {
    if (error.name !== "AbortError" && !controller.signal.aborted) {
      layoutRequest = undefined;
      viewer.setData(undefined, `No se pudo cargar la geometría. ${error.message}`);
    }
  }
}

function linkFor(item, label = "Descargar", inline = false) {
  const link = node("a", label, "download");
  link.href = url(item.url);
  if (inline) {
    link.target = "_blank";
    link.rel = "noopener";
  } else {
    link.download = item.name;
  }
  return link;
}

function originalLink(source) {
  const repo = "https://github.com/Leonardo-DeLeon/sky130a-cmos-circuit-design";
  const link = node("a", "Ver original en GitHub ↗", "download");
  link.href = `${repo}/blob/${catalog.commit}/${source.split("/").map(encodeURIComponent).join("/")}`;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  return link;
}

function note(parent, label, value) {
  if (!value) return;
  const line = node("p");
  line.append(node("strong", label + " "), document.createTextNode(value));
  parent.append(line);
}

function figure(parent, items, caption) {
  const card = node("figure", "", "figure-card");
  const image = node("img");
  image.decoding = "async";
  const legend = node("figcaption");
  const problem = node("p", "No se pudo cargar la imagen.", "notice");
  problem.hidden = true;
  image.onerror = () => { problem.hidden = false; };
  card.append(image, problem, legend);
  function show(index) {
    const item = items[index];
    const {file, title, source, detail} = caption(item);
    image.alt = title;
    image.src = url(file.url);
    problem.hidden = true;
    const lines = node("span", title);
    if (source || detail) lines.append(node("span", [detail, source].filter(Boolean).join(" · "), "resource-meta"));
    legend.replaceChildren(lines, linkFor(file, "Abrir imagen ↗", true));
    if (item.view) legend.append(linkFor(item, "Descargar .sch"));
  }
  if (items.length > 1) {
    const field = node("label", "Seleccionar evidencia", "select-field");
    const select = node("select");
    setSelect(select, items.map((item) => item.phase ? `${item.phase} · ${item.label}` : item.label), 0);
    select.onchange = () => show(Number(select.value));
    field.append(select);
    parent.append(field);
  }
  parent.append(card);
  show(0);
}

function resourceList(parent, title, items, signal, details = false) {
  if (!items.length) return;
  parent.append(node("h3", title));
  const list = node("ul", "", "resource-list");
  for (const item of items) {
    const entry = node("li");
    const previewable = /\.(?:csv|json|md|log|txt|out)$/i.test(item.name);
    if (previewable) {
      const button = node("button", item.label, "text-resource");
      button.type = "button";
      button.setAttribute("aria-expanded", "false");
      const preview = node("pre", "", "text-preview");
      preview.hidden = true;
      button.onclick = async () => {
        preview.hidden = !preview.hidden;
        button.setAttribute("aria-expanded", String(!preview.hidden));
        if (preview.hidden || preview.dataset.loaded) return;
        preview.textContent = "Cargando…";
        try {
          const content = await request(item.url, signal, true);
          preview.textContent = content.length > 220_000
            ? content.slice(0, 220_000) + "\n\nVista parcial. Descarga el archivo para consultar el contenido completo."
            : content || "Archivo vacío.";
          preview.dataset.loaded = "true";
        } catch (error) {
          if (error.name !== "AbortError") preview.textContent = "No se pudo abrir el registro.";
        }
      };
      entry.append(button, linkFor(item));
      if (details) entry.append(originalLink(item.source));
      if (item.lines?.length) entry.append(node("span", item.lines.join(" · "), "resource-meta"));
      if (details) entry.append(node("span", item.source, "resource-meta"),
        node("code", item.sha256, "resource-meta"));
      entry.append(preview);
    } else {
      entry.append(node("span", item.label), linkFor(item));
      if (details) entry.append(originalLink(item.source));
      if (details) entry.append(node("span", item.source, "resource-meta"),
        node("code", item.sha256, "resource-meta"));
    }
    list.append(entry);
  }
  parent.append(list);
}

function renderDocument(variant) {
  if (renderedTab === selected.tab) return;
  renderedTab = selected.tab;
  tabController = new AbortController();
  const {signal} = tabController;
  const panel = $(`panel-${selected.tab}`);
  switch (selected.tab) {
    case "esquema":
      panel.append(node("h2", "Esquemático de la revisión"));
      if (variant.schematics.length) {
        figure(panel, variant.schematics, (item) => ({file: item.view,
          title: item.name, source: item.view.source, detail: item.view.kind}));
      } else {
        panel.append(node("p", "El catálogo carece de una vista esquemática para esta variante."));
      }
      break;
    case "resultados":
      panel.append(node("h2", "Resultados eléctricos"));
      note(panel, "", "Evidencia histórica de las corridas documentadas.");
      note(panel, "Hallazgo", variant.summary);
      note(panel, "Condiciones", variant.conditions);
      note(panel, "Extracción", variant.extraction);
      note(panel, "Limitaciones", variant.limits);
      if (variant.plots.length) {
        figure(panel, variant.plots, (item) => ({file: item, title: item.label,
          source: item.source, detail: item.phase}));
      } else {
        panel.append(node("p", "El catálogo no incluye una gráfica eléctrica propia para esta subcelda."));
      }
      resourceList(panel, "Tablas y archivos de medidas", variant.medidas, signal);
      resourceList(panel, "Informes de la revisión", variant.informe, signal);
      break;
    case "procedencia": {
      panel.append(node("h2", "Procedencia y verificación"));
      note(panel, "Revisión", variant.revision);
      note(panel, "Alcance", labels[variant.role]);
      note(panel, "Versión académica", `${catalog.release} · ${catalog.commit}`);
      note(panel, "Fuente", variant.note);
      resourceList(panel, "GDSII original y layout Magic", variant.layouts.flatMap((item) => [item.binary, item.magic]), signal, true);
      resourceList(panel, "Esquemáticos Xschem originales", variant.schematics, signal, true);
      resourceList(panel, "Registros DRC históricos", variant.drc, signal, true);
      resourceList(panel, "Registros LVS históricos", variant.lvs, signal, true);
      resourceList(panel, "Informes, matrices y manifiestos de la revisión",
        [...new Map([...variant.informe, ...variant.matriz, ...variant.manifiesto].map((item) => [item.source, item])).values()],
        signal, true);
      if (!variant.drc.length && !variant.lvs.length) note(panel, "Verificación física", "Sin registros acreditados para este antecedente.");
      break;
    }
  }
}

function setup() {
  query.oninput = buildNav;
  query.onkeydown = (event) => {
    if (event.key === "Enter") nav.querySelector(".nav-entry")?.click();
    if (event.key === "Escape") { query.value = ""; buildNav(); }
  };
  $("open-nav").onclick = () => {
    openNavigation(!$("sidebar").classList.contains("open"));
    if ($("sidebar").classList.contains("open")) query.focus();
  };
  $("open-help").onclick = () => $("help-dialog").showModal();
  $("variants").onchange = (event) => navigate({...selected, variant: Number(event.target.value), layout: 0});
  $("layout-select").onchange = (event) => navigate({...selected, layout: Number(event.target.value)});
  $("layout-select3d").onchange = $("layout-select").onchange;
  $("back2d").onclick = () => $("tab-layout").click();
  for (const button of tabs) {
    button.onclick = () => {
      if (button.dataset.tab !== selected.tab) navigate({...selected, tab: button.dataset.tab});
    };
    button.onkeydown = (event) => {
      const index = tabs.indexOf(button);
      const move = {ArrowLeft: index - 1, ArrowRight: index + 1, Home: 0, End: tabs.length - 1}[event.key];
      if (move === undefined) return;
      event.preventDefault();
      const target = tabs[(move + tabs.length) % tabs.length];
      target.click();
      target.focus();
    };
  }
  document.addEventListener("keydown", (event) => {
    if (event.key !== "/" || /INPUT|TEXTAREA|SELECT/.test(event.target.tagName) || $("help-dialog").open) return;
    event.preventDefault();
    openNavigation(true);
    query.focus();
  });
  window.addEventListener("hashchange", () => apply(fromHash()));
}

try {
  catalog = await request("catalogo.json");
  setup();
  buildNav();
  await apply(fromHash());
} catch (error) {
  $("panels").setAttribute("aria-busy", "false");
  showError(`No se pudo iniciar el visor. Abre la dirección del servidor local indicada en el manual. ${error.message}`);
}
