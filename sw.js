// Offline copy. Other games share this address: only ever touch caches that start with "solcity-".
const C='solcity-2',F=['./','manifest.webmanifest','icons/icon-180.png','icons/icon-192.png','icons/icon-512.png','icons/favicon-32.png','music/surface.mp3','music/cave.mp3'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('solcity-')&&n!==C).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
// newest version when there is a connection, the stored one when there is none
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;
 e.respondWith(fetch(e.request,{cache:'no-cache'}).then(r=>{if(r.ok){const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)))}return r}).catch(()=>caches.open(C).then(c=>c.match(e.request,{ignoreSearch:true}).then(r=>r||c.match('./')))))});
