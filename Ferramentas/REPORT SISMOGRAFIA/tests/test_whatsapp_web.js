const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const window = { SismoCompliance: { formatExceedance: () => "" } };
vm.runInNewContext(fs.readFileSync("pages/js/whatsapp.js", "utf8"), { window });
const note = window.SismoWhatsapp.buildWhatsappNote(
  [{ point_name: "PONTO A", evaluation: {} }],
  { all_conforme_abnt: true, missing_evaluation_points: ["PONTO A"], nbr_exceedance_points: [] },
  { limits: {} },
);
assert.ok(!note.includes("Todos os parâmetros estão em conformidade"), "Dado ausente impede declarar conformidade");
assert.ok(note.includes("Dado ausente para avaliação: PONTO A"));
console.log("Nota WhatsApp com dado ausente não declara conformidade: OK");
