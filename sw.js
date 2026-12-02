// Service worker Hoplien : réseau d'abord, copie locale si hors ligne
const CACHE = "hoplien-v23";
const BASE = ["/", "/compte/", "/ia/", "/assets/hop.css?v=20", "/assets/hop.js?v=28", "/assets/qrcode.js", "/assets/icon-192.png"];
self.addEventListener("install", (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(BASE)).catch(() => {})); self.skipWaiting(); });
self.addEventListener("activate", (e) => { e.waitUntil(caches.keys().then((k) => Promise.all(k.filter((n) => n !== CACHE).map((n) => caches.delete(n))))); self.clients.claim(); });
self.addEventListener("fetch", (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== "GET" || u.origin !== location.origin) return;
  // 30 nov 2026 : les pages sont toujours redemandées au serveur (sans cache HTTP), pour que l'appli se mette à jour.
  e.respondWith(fetch(r, r.mode === "navigate" ? { cache: "no-store" } : undefined).then((res) => {
    if (res.ok && (r.mode === "navigate" || u.pathname.startsWith("/assets/"))) { const c = res.clone(); caches.open(CACHE).then((x) => x.put(r, c)); }
    return res;
  }).catch(() => caches.match(r).then((m) => m || (r.mode === "navigate" ? caches.match("/") : undefined))));
});
