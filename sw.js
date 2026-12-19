/* Learn Islam offline support. Page: network first (updates arrive at once). Data and icons: served from cache, refreshed in the background. */
const CACHE = "learn-islam-v16";
const CORE = ["./", "index.html", "manifest.webmanifest", "pwa/icon-192.png", "pwa/icon-512.png", "pwa/apple-touch-icon.png",
  "fonts/kfgqpc-hafs.woff2", "fonts/scheherazade-new.woff2", "fonts/scheherazade-new-700.woff2", "data/books.json", "data/duas.json", "data/hajj.json", "data/slides.json", "data/stories.json", "data/quran.json"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const req = e.request; if (req.method !== "GET") return;
  const url = new URL(req.url); if (url.origin !== location.origin) return;   // outside services (counter) go straight to the network
  if (req.mode === "navigate" || url.pathname.endsWith("/") || url.pathname.endsWith("index.html")) {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(CACHE).then(c => c.put("index.html", copy)); return r; })
      .catch(() => caches.match("index.html").then(r => r || caches.match("./"))));
    return;
  }
  e.respondWith(caches.open(CACHE).then(c => c.match(req).then(hit => {
    const net = fetch(req).then(r => { if (r.ok) c.put(req, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  })));
});
