// serve.mjs — a tiny web server for trying the app on your computer.
//   node assets/serve.mjs          → open http://localhost:8000
//   node assets/serve.mjs 9000     → use another port
// (Any static server works too, for example: cd web && python3 -m http.server)
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, join, normalize } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const root = fileURLToPath(new URL("../web/", import.meta.url));
const types = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json",
  ".webmanifest": "application/manifest+json",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".avif": "image/avif",
  ".woff2": "font/woff2",
  ".pdf": "application/pdf",
  ".txt": "text/plain; charset=utf-8",
};

/** `instead(path)`, for tests: what to answer for a path in place of its file, or undefined; an answer without text is a failure. */
export function startServer(port = 8000, instead = () => undefined) {
  const server = createServer(async (req, res) => {
    let path;
    try { path = decodeURIComponent(new URL(req.url, "http://x").pathname); } catch { res.writeHead(400).end(); return; }
    if (path.endsWith("/")) path += "index.html";
    const answer = instead(path);
    if (answer === "") { res.writeHead(503).end(); return; }
    const file = normalize(join(root, path));
    if (!file.startsWith(root)) {
      res.writeHead(403).end();
      return;
    }
    try {
      const body = answer ? Buffer.from(answer) : await readFile(file);
      const headers = { "Content-Type": types[extname(file)] ?? "application/octet-stream", "Accept-Ranges": "bytes" };
      const range = /^bytes=(\d+)-(\d*)$/.exec(req.headers.range ?? ""); // a part of the file, as GitHub Pages also gives
      if (range) {
        if (Number(range[1]) >= body.length) { res.writeHead(416, { "Content-Range": `bytes */${body.length}` }).end(); return; }
        const part = body.subarray(Number(range[1]), range[2] ? Number(range[2]) + 1 : undefined);
        res.writeHead(206, { ...headers, "Content-Length": part.length, "Content-Range": `bytes ${range[1]}-${Number(range[1]) + part.length - 1}/${body.length}` });
        res.end(part);
        return;
      }
      res.writeHead(200, { ...headers, "Content-Length": body.length });
      res.end(body);
    } catch {
      res.writeHead(404).end("Not found");
    }
  });
  return new Promise((resolve) => server.listen(port, "127.0.0.1", () => resolve(server)));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const port = Number(process.argv[2]) || 8000;
  await startServer(port);
  console.log(`Shahnameh: http://localhost:${port}  (Ctrl+C to stop)`);
}
