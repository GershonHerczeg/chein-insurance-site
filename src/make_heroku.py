"""Package the main site for Heroku (www.chein-insurance.com).

Run from the repo root after `python3 src/build.py`:
    python3 src/make_heroku.py
Writes dist/ : the main site only (no /option-b/ or /concepts/), with the
preview-only `noindex` tag removed, plus a tiny Node server that serves the
files and redirects the old Django URLs (/about-us/ etc.) to the new pages.
"""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

# Old site paths -> new pages, so Google results and bookmarks keep working.
REDIRECTS = {
    "/about-us": "/about.html",
    "/certificate": "/certificates.html",
    "/claim": "/claims.html",
    "/contact-us": "/contact.html",
    "/insurance-definitions": "/definitions.html",
    "/quote": "/quote.html",
    "/personal": "/personal.html",
    "/business": "/business.html",
    "/pay": "/pay.html",
}

SERVER = r"""// Static server for www.chein-insurance.com (no dependencies).
const http = require('http');
const fs = require('fs');
const path = require('path');
const ROOT = path.join(__dirname, 'public');
const REDIRECTS = __REDIRECTS__;
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.svg': 'image/svg+xml',
  '.ico': 'image/x-icon', '.webp': 'image/webp', '.txt': 'text/plain', '.xml': 'application/xml' };

http.createServer((req, res) => {
  const host = (req.headers.host || '').toLowerCase();
  const proto = req.headers['x-forwarded-proto'];
  // One canonical address: https://www.chein-insurance.com
  if (host === 'chein-insurance.com' || (proto === 'http' && host.endsWith('chein-insurance.com'))) {
    res.writeHead(301, { Location: 'https://www.chein-insurance.com' + req.url }); return res.end();
  }
  let url;
  try { url = decodeURIComponent(req.url.split('?')[0]); } catch (e) { url = '/'; }
  const bare = url.replace(/\/+$/, '') || '/';
  if (REDIRECTS[bare]) { res.writeHead(301, { Location: REDIRECTS[bare] }); return res.end(); }
  let file = path.normalize(path.join(ROOT, url));
  if (!file.startsWith(ROOT)) { res.writeHead(400); return res.end(); }
  if (url.endsWith('/')) file = path.join(file, 'index.html');
  fs.readFile(file, (err, data) => {
    if (err) {
      return fs.readFile(path.join(ROOT, '404.html'), (e2, page) => {
        res.writeHead(404, { 'Content-Type': TYPES['.html'] }); res.end(page || 'Not found');
      });
    }
    const ext = path.extname(file).toLowerCase();
    const cache = ext === '.html' ? 'no-cache' : 'public, max-age=86400';
    res.writeHead(200, { 'Content-Type': TYPES[ext] || 'application/octet-stream', 'Cache-Control': cache,
      'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'SAMEORIGIN' });
    res.end(data);
  });
}).listen(process.env.PORT || 5000);
"""


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    pub = DIST / "public"
    pub.mkdir(parents=True)
    for f in ROOT.glob("*.html"):
        s = f.read_text(encoding="utf-8")
        s = re.sub(r'\s*<meta name="robots" content="noindex, nofollow">', "", s)
        (pub / f.name).write_text(s, encoding="utf-8")
    shutil.copytree(ROOT / "assets", pub / "assets", ignore=shutil.ignore_patterns("concepts.css", ".DS_Store"))
    pages = sorted(p.name for p in pub.glob("*.html") if p.name != "404.html")
    (pub / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://www.chein-insurance.com/sitemap.xml\n")
    urls = "".join(f"<url><loc>https://www.chein-insurance.com/{'' if p == 'index.html' else p}</loc></url>" for p in pages)
    (pub / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (DIST / "server.js").write_text(SERVER.replace("__REDIRECTS__", json.dumps(REDIRECTS)))
    (DIST / "package.json").write_text(json.dumps({
        "name": "chein-insurance-site", "private": True, "version": "2.0.0",
        "scripts": {"start": "node server.js"}, "engines": {"node": "22.x"}}, indent=2) + "\n")
    (DIST / "Procfile").write_text("web: node server.js\n")
    print("Packaged", len(pages) + 1, "pages into", DIST)


if __name__ == "__main__":
    main()
