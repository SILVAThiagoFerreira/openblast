/* Roboto Light também no texto desenhado em canvas (gráficos, plantas, imagens exportadas) */
(() => {
  "use strict";
  const FAMILY = '"OB Roboto Light", sans-serif';
  const SIZE = /(\d*\.?\d+(?:px|pt|em|rem|%))(?:\s*\/\s*[\w.%]+)?\s+\S.*$/;
  for (const name of ["CanvasRenderingContext2D", "OffscreenCanvasRenderingContext2D"]) {
    const proto = window[name] && window[name].prototype;
    const desc = proto && Object.getOwnPropertyDescriptor(proto, "font");
    if (!desc || !desc.set) continue;
    Object.defineProperty(proto, "font", {
      ...desc,
      set(value) {
        const match = SIZE.exec(String(value));
        desc.set.call(this, match ? `300 ${match[1]} ${FAMILY}` : value);
      },
    });
  }
  // Redesenha gráficos criados antes de a fonte terminar de carregar
  if (document.fonts) {
    const redraw = () => document.fonts.load('300 12px "OB Roboto Light"').then(() => window.dispatchEvent(new Event("resize"))).catch(() => {});
    if (document.readyState === "complete") redraw(); else window.addEventListener("load", redraw, { once: true });
  }
})();
