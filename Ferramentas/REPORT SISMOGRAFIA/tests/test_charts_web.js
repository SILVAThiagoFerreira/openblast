const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

// Fake canvas records the exact paths drawn by the browser chart renderer.
const paths = [];
const drawn = [];
const fills = [];
let path = [];
let fillStyle = null;
const ctx = new Proxy({
  beginPath() { path = []; },
  moveTo(x, y) { path.push(["M", x, y]); },
  lineTo(x, y) { path.push(["L", x, y]); },
  stroke() { paths.push(path.slice()); },
  fill() { fills.push({ style: fillStyle, len: path.length }); },
  fillText(text, x, y) { drawn.push({ text, x, y }); },
  measureText(text) { return { width: text.length * 10 }; },
}, { get(target, key) { return key in target ? target[key] : () => {}; }, set(target, key, value) { if (key === "fillStyle") fillStyle = value; target[key] = value; return true; } });
const window = { SismoCompliance: { interpolateLimit(x) { return x < 40 ? 20 + (x - 15) * 30 / 25 : 50; } } };
const sandbox = { window, document: { createElement() { return { getContext() { return ctx; } }; } }, console };
vm.runInNewContext(fs.readFileSync("pages/js/charts.js", "utf8"), sandbox);
const curve = [[0, 15], [4, 15], [15, 20], [40, 50], [1000, 50]];
const records = [{ point_name: "Ponto", tran_freq_hz: 30, tran_ppv_mm_s: 0.5, evaluation: { ppv_max_freq_hz: 30, ppv_max_mm_s: 0.5 } }];
window.SismoCharts.makeVibrationChart(records, { limits: { nbr9653_curve: curve }, charts: { vibration_use_broken_y: true } });
// Frequency maximum is 60 Hz: four configured vertices and the interpolated endpoint.
const line = paths.find(p => p.length === 5 && p.every((step, i) => step[0] === (i ? "L" : "M")));
assert.ok(line, "Curva normativa deve preservar os quatro vértices e o extremo interpolado");
const x = line.map(p => p[1]);
const y = line.map(p => p[2]);
assert.ok(x.every((v, i) => i === 0 || v > x[i - 1]));
assert.equal(y[0], y[1], "Limite permanece constante até 4 Hz");
assert.ok(y[2] < y[1] && y[3] < y[2], "Trechos normativos crescentes preservados");
assert.equal(y[3], y[4], "Limite permanece constante após 40 Hz");
console.log("Curva ABNT desenhada com trechos e vértices exatos: OK");

// Rótulos dos pontos: nenhum par de linhas de texto pode se sobrepor e todas ficam dentro do canvas.
const assertLabelsClear = (labelTexts, canvasW, canvasH) => {
  const fs = 23;
  const boxes = drawn
    .filter((d) => labelTexts.includes(d.text))
    .map((d) => {
      const w = d.text.length * 10;
      return { text: d.text, x0: d.x - w / 2, x1: d.x + w / 2, y0: d.y - fs * 0.95, y1: d.y + fs * 0.25 };
    });
  assert.equal(boxes.length, labelTexts.length, "Cada texto de rótulo deve ser desenhado uma vez");
  const tol = 0.5;
  boxes.forEach((a) => {
    assert.ok(a.x0 >= 0 && a.x1 <= canvasW && a.y0 >= 0 && a.y1 <= canvasH, `Rótulo ${a.text} deve ficar dentro do canvas`);
  });
  for (let i = 0; i < boxes.length; i++) {
    for (let j = i + 1; j < boxes.length; j++) {
      const a = boxes[i];
      const b = boxes[j];
      const overlap = a.x0 < b.x1 - tol && b.x0 < a.x1 - tol && a.y0 < b.y1 - tol && b.y0 < a.y1 - tol;
      assert.ok(!overlap, `Rótulos ${a.text} e ${b.text} não podem se sobrepor`);
    }
  }
};

const { CANVAS_W, CANVAS_H } = window.SismoCharts;
drawn.length = 0;
window.SismoCharts.makePressureChart([
  { point_name: "Alpha", gps_distance_m: 1400, pspl_db: 106.0 },
  { point_name: "Beta", gps_distance_m: 1420, pspl_db: 105.6 },
  { point_name: "Gamma", gps_distance_m: 1450, pspl_db: 106.2 },
], { limits: { sound_pressure_db: 134 } });
assertLabelsClear(["Alpha", "106,0", "Beta", "105,6", "Gamma", "106,2"], CANVAS_W, CANVAS_H);

drawn.length = 0;
fills.length = 0;
window.SismoCharts.makeVibrationChart([
  { point_name: "Alpha", tran_freq_hz: 30, tran_ppv_mm_s: 0.5, evaluation: { ppv_max_freq_hz: 30, ppv_max_mm_s: 0.5 } },
  { point_name: "Beta", long_freq_hz: 30.4, long_ppv_mm_s: 0.48, evaluation: { ppv_max_freq_hz: 30.4, ppv_max_mm_s: 0.48 } },
  { point_name: "Gamma", tran_freq_hz: 29.8, tran_ppv_mm_s: 0.46, evaluation: { ppv_max_freq_hz: 29.8, ppv_max_mm_s: 0.46 } },
], { limits: { nbr9653_curve: curve }, charts: { vibration_use_broken_y: true, vibration_y_tick_step: 0.2 } });
assertLabelsClear(["Alpha", "Beta", "Gamma"], CANVAS_W, CANVAS_H);
// Uma seta por ponto monitorado: cabeça preenchida (3 vértices) na cor escura do texto.
const arrowHeads = fills.filter((f) => f.style === "#3D4148" && f.len === 3);
assert.equal(arrowHeads.length, 3, "PPV deve ter exatamente 3 setas, uma por ponto");
// Uma comunidade com transversal, longitudinal e vertical recebe três setas, uma para cada ponto.
drawn.length = 0;
fills.length = 0;
window.SismoCharts.makeVibrationChart([
  { point_name: "Delta", tran_freq_hz: 30, tran_ppv_mm_s: 0.5, long_freq_hz: 27, long_ppv_mm_s: 0.4, vert_freq_hz: 33, vert_ppv_mm_s: 0.3, evaluation: { ppv_max_freq_hz: 30, ppv_max_mm_s: 0.5 } },
], { limits: { nbr9653_curve: curve }, charts: { vibration_use_broken_y: true, vibration_y_tick_step: 0.2 } });
assertLabelsClear(["Delta"], CANVAS_W, CANVAS_H);
const deltaArrows = fills.filter((f) => f.style === "#3D4148" && f.len === 3);
assert.equal(deltaArrows.length, 3, "Comunidade com 3 pontos deve ter 3 setas");
console.log("Rótulos de pressão e PPV sem sobreposição dentro do canvas: OK");
