// Flowy offline cache. Flowy doesn't change without asking: pages are served from this cache,
// and a new version is fetched only when the person says yes (or has turned on automatic updates).
const C='flowy-app',FILES=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(async c=>{if(!(await c.keys()).length)await c.addAll(FILES)}).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
 if(u.pathname.endsWith('/version.json'))return;
 e.respondWith(caches.open(C).then(async c=>{const hit=await c.match(r,{ignoreSearch:true});if(hit)return hit;
  try{const n=await fetch(r);if(n.ok)c.put(r,n.clone());return n}catch(x){return (r.mode==='navigate'&&await c.match('./index.html'))||Response.error()}}))});
// Update: download every file first and only then swap them in, so a dropped connection halfway through
// leaves the old, working copy in place instead of an empty cache.
self.addEventListener('message',e=>{if(e.data!=='update')return;const port=e.ports&&e.ports[0];
 e.waitUntil((async()=>{const got=[];for(const f of FILES){try{const n=await fetch(f,{cache:'reload'});if(n.ok)got.push([f,n])}catch(x){}}
  if(got.length===FILES.length){const c=await caches.open(C);for(const k of await c.keys())await c.delete(k);for(const [f,n] of got)await c.put(f,n)}
  port&&port.postMessage(got.length===FILES.length?'done':'failed')})())});
