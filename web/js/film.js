// film.js — draws a moving story on a canvas, like paper puppets on a stage.
//
// A film is films/ID.json with a few sheets of cut-out pictures (made by assets/tools/films).
// It is a list of shots; a shot is a tree of pieces that move, turn and fade with time. Every frame
// depends only on the time, so a film can be stopped, moved to any moment, and drawn the same again.
// This file knows nothing about the page around it: see film-view.js for the buttons and the words.

export const WIDTH = 1600, HEIGHT = 900;
const BORDER = 46; // the painted frame around the stage
const FADE = 0.8; // seconds in which one shot turns into the next
const TURN = Math.PI * 2;

const EASE = [
  (u) => u, // 0 steady
  (u) => u * u * (3 - 2 * u), // 1 soft start and end
  (u) => u * u, // 2 faster and faster
  (u) => 1 - (1 - u) * (1 - u), // 3 slower and slower
  (u) => (u < 1 ? 0 : 1), // 4 a jump
  (u) => 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2, // 5 a little too far, and back
];

/** The value of a list of [time, value, ease] at a time. */
function along(keys, t) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [time, value, ease = 1] = keys[i];
    if (t < time) {
      const [before, from] = keys[i - 1];
      return from + (value - from) * EASE[ease]((t - before) / (time - before));
    }
  }
  return keys.at(-1)[1];
}

/** 0 outside a stretch of time, 1 inside, with soft ends. */
const inside = (t, from, to, soft = 0.25) => Math.max(0, Math.min(1, (t - from) / soft, (to - t) / soft));

/** One of the numbers that place a piece: its keys, plus its swings. */
function channel(node, name, t, otherwise) {
  let value = node.K?.[name] ? along(node.K[name], t) : node[name] ?? otherwise;
  if (node.W) for (const [ch, size, period, phase, from, to] of node.W) {
    if (ch === name) value += size * Math.sin(TURN * (t / period + phase)) * (from === undefined ? 1 : inside(t, from, to));
  }
  return value;
}

/** The same "random" number (0 to 1) for the same pair of numbers. */
function chance(a, b) {
  const n = Math.sin(a * 127.1 + b * 311.7) * 43758.5453;
  return n - Math.floor(n);
}

/** Whether a piece that comes and goes is there: eyelids that blink, a mouth that speaks. */
function gate([kind, a, b, seed], t) {
  if (kind === "blink") return (t + seed) % a < b;
  return t >= a && t < b && chance(Math.floor(t * 7.5), seed) > 0.45;
}

export class Film {
  /** Loads the film and its pictures. */
  static async load(id) {
    const answer = await fetch(`films/${id}.json`);
    if (!answer.ok) throw new Error(`films/${id}.json: ${answer.status}`);
    const data = await answer.json();
    const picture = async (src) => { const image = new Image(); image.src = src; await image.decode(); return image; };
    const [border, ...sheets] = await Promise.all(["films/border.avif", ...data.sheets.map((s) => `films/${s}`)].map(picture));
    return new Film(data, sheets, border);
  }

  constructor(data, sheets, border) {
    Object.assign(this, { data, sheets, border, length: data.length });
  }

  /** Draws the moment t (in seconds) on a canvas of any size. */
  draw(canvas, t) {
    const ctx = canvas.getContext("2d");
    this.size = canvas.width / WIDTH;
    const { shots } = this.data;
    let now = shots.findLastIndex((s) => s.t <= t);
    if (now < 0) now = 0;
    const since = t - shots[now].t;
    const fading = now > 0 && !shots[now].cut && since < FADE;
    this.#stage(ctx, shots[now], since);
    if (fading) {
      // the shot before is drawn on a second canvas, and laid over this one more and more thinly
      this.other ??= document.createElement("canvas");
      if (this.other.width !== canvas.width) Object.assign(this.other, { width: canvas.width, height: canvas.height });
      this.#stage(this.other.getContext("2d"), shots[now - 1], t - shots[now - 1].t);
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.globalAlpha = 1 - EASE[1](since / FADE);
      ctx.drawImage(this.other, 0, 0);
      ctx.globalAlpha = 1;
    }
  }

  #stage(ctx, shot, t) {
    const z = this.size;
    ctx.setTransform(z, 0, 0, z, 0, 0);
    ctx.globalAlpha = 1;
    ctx.fillStyle = shot.sky ?? "#1a3277";
    ctx.fillRect(0, 0, WIDTH, HEIGHT);
    const camera = shot.camera ? { x: channel(shot.camera, "x", t, 0), y: channel(shot.camera, "y", t, 0), s: channel(shot.camera, "s", t, 1) } : { x: 0, y: 0, s: 1 };
    const place = (node) => {
      const d = node.d ?? 1, s = 1 + (camera.s - 1) * d; // far things move less than near ones
      ctx.setTransform(z * s, 0, 0, z * s, z * (WIDTH / 2 - s * (WIDTH / 2 + camera.x * d)), z * (HEIGHT / 2 - s * (HEIGHT / 2 + camera.y * d)));
    };
    for (const node of shot.c) if (!node.over) { place(node); this.#piece(ctx, node, t, 1); }
    ctx.setTransform(z, 0, 0, z, 0, 0);
    ctx.globalAlpha = 1;
    ctx.fillStyle = this.data.ground;
    const b = BORDER;
    for (const r of [[0, 0, WIDTH, b], [0, HEIGHT - b, WIDTH, b], [0, b, b, HEIGHT - 2 * b], [WIDTH - b, b, b, HEIGHT - 2 * b]]) ctx.fillRect(...r);
    ctx.drawImage(this.border, 0, 0, WIDTH, HEIGHT);
    // as in the old miniatures, some figures step over the frame
    for (const node of shot.c) if (node.over) { place(node); this.#piece(ctx, node, t, 1); }
  }

  #piece(ctx, node, t, alpha) {
    const o = alpha * Math.max(0, Math.min(1, channel(node, "o", t, 1)));
    if (o <= 0.004 || (node.gate && !gate(node.gate, t))) return;
    ctx.save();
    ctx.translate(channel(node, "x", t, 0), channel(node, "y", t, 0));
    const r = channel(node, "r", t, 0), k = channel(node, "k", t, 0);
    if (r) ctx.rotate((r * Math.PI) / 180);
    if (k) ctx.transform(1, 0, Math.tan((k * Math.PI) / 180), 1, 0, 0);
    const s = channel(node, "s", t, 1), sx = channel(node, "sx", t, 1) * s, sy = channel(node, "sy", t, 1) * s;
    if (sx !== 1 || sy !== 1) ctx.scale(sx, sy);
    if (node.c) for (const child of node.c) if (child.z) this.#piece(ctx, child, t, o);
    ctx.globalAlpha = o;
    if (node.i !== undefined) node.wave ? this.#waving(ctx, node, t) : this.#picture(ctx, this.data.parts[node.i]);
    if (node.glow) this.#glow(ctx, node.glow);
    if (node.wash) this.#wash(ctx, node.wash);
    if (node.dust) this.#dust(ctx, node.dust, t, o);
    if (node.c) for (const child of node.c) if (!child.z) this.#piece(ctx, child, t, o);
    ctx.restore();
  }

  #picture(ctx, [sheet, x, y, w, h, left, top, scale]) {
    ctx.drawImage(this.sheets[sheet], x, y, w, h, left, top, w / scale, h / scale);
  }

  /** A feather, a flag or a flame: drawn in thin slices, each pushed a little more than the one before. */
  #waving(ctx, node, t) {
    const [size, waves, period, phase, upright, fromEnd] = node.wave;
    const [sheet, x, y, w, h, left, top, scale] = this.data.parts[node.i];
    const image = this.sheets[sheet], long = upright ? h : w, n = Math.max(8, Math.min(40, Math.round(long / 14)));
    const push = (u) => { const far = fromEnd ? 1 - u : u; return size * far ** 1.3 * Math.sin(TURN * (far * waves - t / period + phase)); };
    for (let i = 0; i < n; i++) {
      const a = Math.floor((long * i) / n), b = Math.floor((long * (i + 1)) / n), more = Math.min(b + 1, long);
      const from = push(a / long), slope = ((push(b / long) - from) * scale) / (b - a);
      ctx.save();
      if (upright) {
        ctx.transform(1, 0, slope, 1, left + from, top + a / scale);
        ctx.drawImage(image, x, y + a, w, more - a, 0, 0, w / scale, (more - a) / scale);
      } else {
        ctx.transform(1, slope, 0, 1, left + a / scale, top + from);
        ctx.drawImage(image, x + a, y, more - a, h, 0, 0, (more - a) / scale, h / scale);
      }
      ctx.restore();
    }
  }

  /** One colour over the whole stage: night, a dream, the world going dark. */
  #wash(ctx, color) {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.fillStyle = color;
    ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height);
  }

  #glow(ctx, [radius, color]) {
    const light = ctx.createRadialGradient(0, 0, 0, 0, 0, radius);
    light.addColorStop(0, color);
    light.addColorStop(1, `${color.slice(0, 7)}00`);
    ctx.globalCompositeOperation = "screen";
    ctx.fillStyle = light;
    ctx.fillRect(-radius, -radius, 2 * radius, 2 * radius);
    ctx.globalCompositeOperation = "source-over";
  }

  /** Sparks, snow, petals, stars: many small things that live for a while and come again. */
  #dust(ctx, { n, box: [x0, y0, x1, y1], vx = 0, vy = 0, sway = 0, life, size: [small, large], colors, shape, from = -1e9, to = 1e9 }, t, alpha) {
    for (let i = 0; i < n; i++) {
      const age = t / life + chance(i, 1), round = Math.floor(age), u = age - round;
      const born = t - u * life;
      if (born < from || born > to) continue;
      const x = x0 + (x1 - x0) * chance(i, round + 2) + vx * u * life * (0.6 + 0.8 * chance(i, 5)) + sway * Math.sin(TURN * (u * 1.5 + chance(i, 6)));
      const y = y0 + (y1 - y0) * chance(i, round + 3) + vy * u * life * (0.6 + 0.8 * chance(i, 7));
      const r = small + (large - small) * chance(i, 8);
      ctx.globalAlpha = alpha * Math.min(1, u * 5, (1 - u) * 3);
      ctx.fillStyle = colors[i % colors.length];
      ctx.beginPath();
      if (shape === "petal") ctx.ellipse(x, y, r, r * 0.5, TURN * (u * 1.3 + chance(i, 9)), 0, TURN);
      else if (shape === "line") ctx.rect(x, y, r * 9, r);
      else ctx.arc(x, y, r, 0, TURN);
      ctx.fill();
    }
  }
}

/**
 * Cuts the paragraphs of a story into captions with their times: [{from, to, text, paragraph}].
 * The film says when each paragraph begins and ends; within it, longer sentences stay longer.
 */
export function captions(data, paragraphs) {
  return data.paragraphs.flatMap(([from, to], paragraph) => {
    const sentences = (paragraphs[paragraph].match(/[^.!?…。！？؟]+[.!?…。！？؟]+[”"»’)]*(?:\s+—[^.!?؟]*[.!?؟]+[”"»]*)?\s*|[^.!?…。！？؟]+$/g) ?? [paragraphs[paragraph]]).map((s) => s.trim());
    const cjk = /[\u4e00-\u9fff]/.test(paragraphs[paragraph]), short = cjk ? 14 : 38, long = cjk ? 60 : 150;
    const pieces = [];
    for (const s of sentences) {
      const last = pieces.at(-1);
      if (last && (last.length < short || s.length < short) && last.length + s.length < long) pieces[pieces.length - 1] += (cjk ? "" : " ") + s;
      else pieces.push(s);
    }
    const all = pieces.reduce((sum, p) => sum + p.length + 8, 0);
    let at = from;
    return pieces.map((text) => {
      const start = at;
      at += ((to - from) * (text.length + 8)) / all;
      return { from: start, to: at, text, paragraph };
    });
  });
}
