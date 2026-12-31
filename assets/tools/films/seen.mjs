// seen.mjs — finds which part of each piece is ever on the stage, by playing the film without a picture. Used by pack.mjs.
import { Film, WIDTH, HEIGHT } from "../../../web/js/film.js";

const FRAME = 44; // the painted frame hides a little more than this at each side
const EVERY = 1 / 30, MORE = 6; // seconds between two looks; pixels kept around what is seen

/** The box [left, top, right, bottom] of each piece that is seen, in its own pixels; undefined for a piece that never is. */
export function seen(data, pieces) {
  const boxes = [];
  let m, kept, framed;
  const by = (a, b, c, d, e, f) => { m = [m[0] * a + m[2] * b, m[1] * a + m[3] * b, m[0] * c + m[2] * d, m[1] * c + m[3] * d, m[0] * e + m[2] * f + m[4], m[1] * e + m[3] * f + m[5]]; };
  const nothing = () => {};
  const ctx = {
    canvas: { width: WIDTH, height: HEIGHT }, beginPath: nothing, fill: nothing, arc: nothing, ellipse: nothing, rect: nothing,
    createRadialGradient: () => ({ addColorStop: nothing }),
    fillRect: (x, y, w, h) => { if (!kept.length && w === WIDTH && h === HEIGHT) framed = true; }, // the sky: a shot begins
    setTransform: (...to) => { m = to; },
    save: () => kept.push(m), restore: () => { m = kept.pop(); },
    transform: by, translate: (x, y) => by(1, 0, 0, 1, x, y), scale: (x, y) => by(x, 0, 0, y, 0, 0),
    rotate: (r) => by(Math.cos(r), Math.sin(r), -Math.sin(r), Math.cos(r), 0, 0),
    drawImage(piece, x, y, w, h, left, top, wide, high) {
      if (piece === "border") return void (framed = false); // what comes after it steps over the frame
      if (piece === canvas) return;
      const det = m[0] * m[3] - m[1] * m[2];
      if (Math.abs(det) < 1e-9) return;
      // the stage as the piece sees it, cut to the piece
      const f = framed ? FRAME : 0;
      let shape = [[f, f], [WIDTH - f, f], [WIDTH - f, HEIGHT - f], [f, HEIGHT - f]].map(([a, b]) => {
        a -= m[4]; b -= m[5];
        return [x + (((m[3] * a - m[2] * b) / det - left) * w) / wide, y + (((m[0] * b - m[1] * a) / det - top) * h) / high];
      });
      for (const [axis, edge, side] of [[0, x, 1], [0, x + w, -1], [1, y, 1], [1, y + h, -1]]) {
        shape = shape.flatMap((p, i) => {
          const q = shape[(i + 1) % shape.length], a = (p[axis] - edge) * side, b = (q[axis] - edge) * side;
          const cross = a * b < 0 ? [[0, 1].map((n) => p[n] + ((q[n] - p[n]) * a) / (a - b))] : [];
          return a >= 0 ? [p, ...cross] : cross;
        });
      }
      if (!shape.length) return;
      const xs = shape.map((p) => p[0]), ys = shape.map((p) => p[1]), b = (boxes[piece] ??= [1e9, 1e9, -1e9, -1e9]);
      boxes[piece] = [Math.min(b[0], ...xs), Math.min(b[1], ...ys), Math.max(b[2], ...xs), Math.max(b[3], ...ys)];
    },
  };
  const canvas = { width: WIDTH, height: HEIGHT, getContext: () => ctx };
  const parts = pieces.map((p, i) => [i, 0, 0, p.w, p.h, p.left, p.top, p.size]);
  const film = new Film({ ...data, parts }, pieces.map((_, i) => i), "border");
  film.other = canvas;
  for (let t = 0; t < data.length; t += EVERY) { kept = []; film.draw(canvas, t); }
  const waving = new Set(), look = (n) => { if (n.wave) waving.add(n.i); n.c?.forEach(look); };
  data.shots.forEach((s) => s.c.forEach(look));
  return pieces.map((p, i) => boxes[i] && (waving.has(i) ? [0, 0, p.w, p.h]
    : [Math.max(0, Math.floor(boxes[i][0]) - MORE), Math.max(0, Math.floor(boxes[i][1]) - MORE), Math.min(p.w, Math.ceil(boxes[i][2]) + MORE), Math.min(p.h, Math.ceil(boxes[i][3]) + MORE)]));
}
