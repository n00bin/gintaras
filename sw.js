/* Wordami service worker: lets the app install, and open without signal.
   - The page and its scripts: network first, so updates arrive as soon as you are online; the saved copy is the fallback.
   - Audio: each file is saved the first time it plays (or when the app saves what comes next), then served from the
     device. The player asks for byte ranges, so ranges are cut from the saved file.
   - Pictures: saved the first time they show, then served from the device (checked for a newer drawing once a visit).
   - Recordings and pictures keep the same cache name across updates, so an update never throws them away; only the
     page and its scripts (SHELL) are replaced with each version.
   - Fonts and the sign-in library from CDNs: saved copy first.
   - Supabase (accounts, leaderboard) is never touched.
   - Notifications: a push shows on the phone, unless the app is open on screen, which then shows it itself. */
const SHELL = 'gintaras-shell-v314';
const AUDIO = 'gintaras-audio-v2';
const CDN = 'gintaras-cdn-v1';
const PICS = 'gintaras-pics-v1';
const KEEP = [SHELL, AUDIO, CDN, PICS];
// recordings come from a site per language (audio-host.js) but are saved under the app's own address
importScripts('audio-host.js');
importScripts('learner-art.js');
importScripts('lithuanian-learner-art.js');
importScripts('lithuanian-stairwell-story.js');
importScripts('lithuanian-river-story.js');
importScripts('lithuanian-language-evening-story.js');
importScripts('lithuanian-dialogue-context.js');
importScripts('lithuanian-dialogue-audio.js');
importScripts('market-writing-cues.js');
const HOST = WordamiAudioHost.create(self.registration.scope);
const CORE = ['./', 'index.html', 'audio-host.js', 'lang/lt.js', 'lang/es.js', 'avatars.js', 'cloud.js', 'config.js', 'manifest.json', 'icon.svg', 'gem.svg', 'icon-192.png', 'icon-512.png'];
CORE.push('teaching-pilot-content.js','teaching-pilot.js');
CORE.push('learner-art.js');
CORE.push('lithuanian-learner-art.js');
CORE.push('model-situation-checks.js');
CORE.push('function-word-cues.js');
CORE.push('written-picture-cues.js');
CORE.push('market-writing-cues.js',...WordamiMarketWriting.files());
CORE.push('lithuanian-dialogue-audio.js','lithuanian-partner-preparation.js');
CORE.push('lithuanian-stairwell-story.js', 'lithuanian-river-story.js',...WordamiStairwellStory.files(), ...WordamiRiverStory.files());
CORE.push('lithuanian-language-evening-story.js',...WordamiLanguageEveningStory.files());
CORE.push('pattern-application-content.js','pattern-application.js');
CORE.push('implied-meaning-content.js','implied-meaning.js');
CORE.push('written-interaction-content.js','written-interaction.js','form-practice-content.js','form-practice.js','document-reading-content.js','document-reading.js','extended-reading-content.js','extended-reading.js');
CORE.push('pics/1f1f1-1f1f9.svg','pics/1f1f2-1f1fd.svg','pics/1f1e8-1f1f3.svg','pics/1f1ee-1f1f3.svg','pics/1f30d.svg','pics/1f1eb-1f1f7.svg','pics/1f1e7-1f1e9.svg');
CORE.push('adventures.js','pics/art-v2/portrait-danute.webp','pics/art-v2/coffee.webp','pics/art-v2/tea.webp','pics/art-v2/menu.webp');
CORE.push('pics/art-v2/portrait-agne.webp','pics/art-v2/portrait-aldona.webp','pics/art-v2/portrait-andrius.webp','pics/art-v2/portrait-antanas.webp','pics/art-v2/portrait-birute.webp','pics/art-v2/portrait-daiva.webp','pics/art-v2/portrait-darius.webp','pics/art-v2/portrait-egle.webp','pics/art-v2/portrait-inga.webp','pics/art-v2/portrait-irena.webp','pics/art-v2/portrait-jonas.webp','pics/art-v2/portrait-jurgita.webp','pics/art-v2/portrait-laura.webp','pics/art-v2/portrait-learner.webp','pics/art-v2/portrait-mindaugas.webp','pics/art-v2/portrait-paulius.webp','pics/art-v2/portrait-petras.webp','pics/art-v2/portrait-rasa.webp','pics/art-v2/portrait-ruta.webp','pics/art-v2/portrait-vytautas.webp');
CORE.push('activity-core.js','activities.js','native-application-content.js','unit-application-content.js','unit-application.js','unit-progress.js','unit-application-path.js','course-path.js','assessment-portfolio.js');
CORE.push('introductions.js');
CORE.push('topic-content.js','topic-practice.js');
CORE.push('writing-content.js','writing-studio.js');
CORE.push('a1-course.js');
CORE.push('independent-checks.js');
CORE.push('a1-message-coach.js');
CORE.push('a1-route.js');
CORE.push('curriculum-content.js');
CORE.push('foundation-evidence.js','foundation-ui.js','foundation-content.js','foundation-practice.js','foundation-path.js','foundation-unit-skills.js');
CORE.push("capstone-content.js","capstone-audio.js");
CORE.push('vocabulary-content.js','learning-design.js','source-support.js','a2-source-support.js','b1-source-support.js','b2-source-support.js','c1-source-support.js','c2-source-support.js','a1-feedback.js','writing-preparation.js','a2-writing-preparation.js','b1-writing-preparation.js','b2-writing-preparation.js','c1-writing-preparation.js','c2-writing-preparation.js','interaction-practice-content.js','higher-interaction-content.js','interaction-practice.js','transfer-content.js','a2-transfer-content.js','transfer-checks.js','listening-transfer-content.js','a2-listening-transfer-content.js','b1-application-content.js','b2-application-content.js','c1-application-content.js','c2-application-content.js');
CORE.push('grammar-content.js','grammar-practice.js','phrase-review.js');
// (3.229) French (lang/fr.js, graded-content-fr.js, course-content-fr.js, workshops-audio-fr.js, french-dialogue-context.js) is open as a beta (3.242) but not saved ahead for everyone (about 4.5 MB): it is kept once someone opens French
CORE.push('graded-content-lt.js','graded-content-es.js','graded-audio.js','graded-reading.js','unit-readings.js');
CORE.push('skills-content.js','skills-audio.js','skills-studio.js');
CORE.push('a1-dialogue-content.js','a1-dialogue-assets.js','a1-listening.js','speaking-check.js');
const AMI_FILES = ["pics/ami/welcome.webp", "pics/ami/happy.webp", "pics/ami/cheer.webp", "pics/ami/think.webp", "pics/ami/rest.webp", "pics/ami/encourage.webp", "pics/ami/listen.webp", "pics/ami/speak.webp"];
CORE.push('wordami-icon-180.png','wordami-icon-192.png','wordami-icon-512.png','wordami-icon-maskable-192.png','wordami-icon-maskable-512.png');
const CDN_HOSTS = ['cdn.jsdelivr.net', 'fonts.googleapis.com', 'fonts.gstatic.com'];
const CDN_CORE = ['https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js'];
// the app's fonts (the same address as in index.html), saved at install so even the first offline open has them
const FONT_CSS = 'https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap';

CORE.push('listening-transfer-audio.js');
CORE.push('interaction-practice-audio.js');
// BEGIN SEMANTIC IMAGE CACHE
CORE.push("pics/art-v2/cafe-bill-v2.webp","pics/art-v2/cafe-counter.webp","pics/art-v2/cafe-empty-cup.webp","pics/art-v2/cafe-empty-table.webp","pics/art-v2/cafe-payment-terminal.webp","pics/art-v2/free-seat-v2.webp","pics/art-v2/semantic-a-tall-man-v2.webp","pics/art-v2/semantic-a1x-dede-v2.webp","pics/art-v2/semantic-a1x-grindys-v2.webp","pics/art-v2/semantic-a1x-popiete.webp","pics/art-v2/semantic-a1x-pusbrolis-v2.webp","pics/art-v2/semantic-a1x-pussesere-v2.webp","pics/art-v2/semantic-a1x-stogas.webp","pics/art-v2/semantic-a1x-teta-v2.webp","pics/art-v2/semantic-bedroom.webp","pics/art-v2/semantic-bird.webp","pics/art-v2/semantic-books.webp","pics/art-v2/semantic-breakfast-v2.webp","pics/art-v2/semantic-brother-v2.webp","pics/art-v2/semantic-bye.webp","pics/art-v2/semantic-cake.webp","pics/art-v2/semantic-cat-v2.webp","pics/art-v2/semantic-child.webp","pics/art-v2/semantic-coffee.webp","pics/art-v2/semantic-es-chair-v2.webp","pics/art-v2/semantic-es-city-block.webp","pics/art-v2/semantic-es-dog.webp","pics/art-v2/semantic-es-hotel-room.webp","pics/art-v2/semantic-es-wake-up.webp","pics/art-v2/semantic-far.webp","pics/art-v2/semantic-fish.webp","pics/art-v2/semantic-good-evening.webp","pics/art-v2/semantic-hello-formal.webp","pics/art-v2/semantic-house.webp","pics/art-v2/semantic-how-are-you.webp","pics/art-v2/semantic-i-get-dressed.webp","pics/art-v2/semantic-milk.webp","pics/art-v2/semantic-money.webp","pics/art-v2/semantic-offer-help.webp","pics/art-v2/semantic-personal-name.webp","pics/art-v2/semantic-personal-origin.webp","pics/art-v2/semantic-please.webp","pics/art-v2/semantic-please-help.webp","pics/art-v2/semantic-shampoo.webp","pics/art-v2/semantic-sister-v2.webp","pics/art-v2/semantic-some-coffee.webp","pics/art-v2/semantic-some-tea.webp","pics/art-v2/semantic-table.webp","pics/art-v2/semantic-tea.webp","pics/art-v2/semantic-white-v5.webp","pics/art-v2/semantic-wife.webp");
CORE.push("pics/art-v2/ruta-greets.webp","pics/art-v2/ruta-points-seat.webp","pics/art-v2/cafe2-introduces.webp","pics/art-v2/cafe2-handshake.webp","pics/art-v2/cafe2-how-are-you.webp","pics/art-v2/cafe2-asks-where.webp","pics/art-v2/cafe2-darius-arrives.webp","pics/art-v2/cafe2-offers-coffee.webp","pics/art-v2/cafe2-offers-tea.webp","pics/art-v2/cafe2-two-cups.webp","pics/art-v2/cafe2-phone-rings.webp","pics/art-v2/cafe2-sorry-phone.webp","pics/art-v2/cafe2-hurry.webp","pics/art-v2/cafe2-bye.webp","pics/art-v2/cup-tea.webp","pics/art-v2/cup-coffee.webp");
// END SEMANTIC IMAGE CACHE
// The pilot uses object/time cues and named partners; no fixed learner portrait.
for(const file of ['morning','day','evening','hello','semantic-how-are-you','semantic-bye','es-door-v3','cafe','station','a1x-parkas','es-park','portrait-mariana','portrait-diego'].map(n=>'pics/art-v2/'+n+'.webp'))if(!CORE.includes(file))CORE.push(file);
for(const file of WordamiLearnerArt.files('lt'))if(!CORE.includes(file))CORE.push(file);
for(const file of WordamiLithuanianArt.files())if(!CORE.includes(file))CORE.push(file);
CORE.push('name-voice.js');
CORE.push('spanish-dialogue-context.js');  // its pictures are saved by the app when Spanish is the language
for(const file of ['lithuanian-dialogue-context.js',...WordamiDialogueCues.files()])if(!CORE.includes(file))CORE.push(file);
self.addEventListener('install', e => {
  e.waitUntil(Promise.all([
    // (3.129) no recordings here: each one is saved when it plays or when the app saves the lessons ahead
    caches.open(SHELL).then(c => c.addAll(CORE)),
    // Paired question correction is tiny and must remain audible after a profile change offline.
    caches.open(AUDIO).then(c => c.addAll(WordamiDialogueAudio.files())),
    caches.open(PICS).then(c => c.addAll(AMI_FILES)),
    caches.open(CDN).then(c => Promise.all(CDN_CORE.map(async url => {const response=await fetchRemote(url);if(response.ok||response.type==='opaque')await c.put(url,response);}))).catch(() => {}),
    saveFonts().catch(() => {}),
  ]).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(async keys => {
      // pictures saved by an older version (with the page, or with the recordings) move to their own cache first
      const pics = await caches.open(PICS);
      for (const k of keys.filter(k => k !== PICS && k !== CDN)) {
        const c = await caches.open(k);
        for (const r of await c.keys()) if (new URL(r.url).pathname.includes('/pics/')) {
          if (!(await pics.match(r.url))) { const hit = await c.match(r); if (hit) await pics.put(r.url, hit); }
          if (k === AUDIO) await c.delete(r);
        }
      }
      return Promise.all(keys.filter(k => !KEEP.includes(k)).map(k => caches.delete(k)));
    })
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    if (url.pathname.endsWith('.mp3')) e.respondWith(audio(req, req.url));
    else if (url.pathname.includes('/pics/')) e.respondWith(picture(req, e));
    else e.respondWith(networkFirst(req, e));
  } else if (HOST.home(req.url)) {
    e.respondWith(audio(req, HOST.home(req.url)));
  } else if (CDN_HOSTS.includes(url.hostname)) {
    e.respondWith(cacheFirst(req));
  }
});

// (Round 12) set when the network was too slow and the saved copy stood in: for 20 seconds the app's files come from the
// device straight away (each one waited 3 s in turn, so opening on a weak signal took 10 s); fresh copies still land in the cache
let slowUntil = 0;
async function networkFirst(req, ev) {
  const cache = await caches.open(SHELL);
  const saved = async () => await cache.match(req, { ignoreSearch: true }) || (req.mode === 'navigate' && await cache.match('index.html'));
  // 'no-cache' asks the server whether the file changed, so an update shows up on the next open, not 10 minutes later.
  const net = fetch(req, { cache: 'no-cache' }).then(res => { if (res.ok) cache.put(req, res.clone()); return res; });
  if (ev) ev.waitUntil(net.catch(() => {}));
  if (Date.now() < slowUntil) { const hit = await saved(); if (hit) return hit; }
  let netDone = false; net.then(() => { netDone = true; }, () => {});
  // (Round 10) on a weak signal the network can hang for half a minute: after 3 seconds the saved copy is shown, and the
  // fresh one still lands in the cache for the next open
  const slow = new Promise(r => setTimeout(r, 3000)).then(saved).then(hit => { if (hit && !netDone) slowUntil = Date.now() + 20000; return hit || net; });
  try {
    return await Promise.race([net, slow]);
  } catch (err) {
    const hit = await saved();
    if (hit) return hit;
    throw err;
  }
}

// A picture: the saved copy straight away; once a visit it is also checked for a newer drawing in the background.
const checked = new Set();
async function picture(req, e) {
  const cache = await caches.open(PICS);
  const hit = await cache.match(req.url);
  const fresh = () => fetch(req.url, { cache: 'no-cache' }).then(res => { if (res.ok) cache.put(req.url, res.clone()); return res; });
  if (hit) {
    if (!checked.has(req.url)) { checked.add(req.url); e.waitUntil(fresh().catch(() => {})); }
    return hit;
  }
  checked.add(req.url);
  return fresh();
}

// The font stylesheet and its files for the letters the app uses (latin and latin-ext, which has ą č ę ė į š ų ū ž).
function fetchRemote(url){return fetch(url,{signal:AbortSignal.timeout(12000)});}
async function saveFonts() {
  const cache = await caches.open(CDN);
  // the saved font list when there is one (its files are what the page asks for), otherwise a fresh one
  const had = await cache.match(FONT_CSS);
  const res = had || await fetchRemote(FONT_CSS);
  if (!res.ok) return;
  const css = await res.clone().text(), files = [];
  // (Round 12) latin and latin-ext, and the one small cyrillic file: it also holds the combining accent mark (U+0301) the
  // page uses, so the browser asks for it, and offline it was missing
  css.replace(/\/\*\s*(latin(?:-ext)?|cyrillic)\s*\*\/[^}]*?url\(([^)]+)\)/g, (m, sub, u) => { if (!files.includes(u)) files.push(u); });
  await Promise.all(files.map(async u => { if (!(await cache.match(u))) { const r = await fetchRemote(u); if (r.ok) await cache.put(u, r); } }));
  if (!had) await cache.put(FONT_CSS, res);
}

async function cacheFirst(req) {
  const cache = await caches.open(CDN);
  const hit = await cache.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok || res.type === 'opaque') cache.put(req, res.clone());
  return res;
}

// key: the app's own address of the recording (what it is saved under); it is downloaded from its recordings site
async function audio(req, key) {
  const cache = await caches.open(AUDIO);
  let full = await cache.match(key);
  if (!full) {
    const from = HOST.remote(key) || key;
    try {
      const res = await fetch(from);
      if (!res.ok) return res;
      await cache.put(key, res.clone());
      full = res;
      // a newer recording of the same file replaces the old one
      const path = new URL(key).pathname;
      for (const k of await cache.keys()) if (new URL(k.url).pathname === path && k.url !== key) cache.delete(k);
    } catch (err) {
      return fetch(from);
    }
  }
  const range = req.headers.get('range');
  if (!range) return full;
  const buf = await full.arrayBuffer();
  const m = /bytes=(\d*)-(\d*)/.exec(range) || [];
  const len = buf.byteLength;
  // "bytes=-500" means the last 500 bytes
  let start = m[1] ? Number(m[1]) : m[2] ? Math.max(0, len - Number(m[2])) : 0;
  let end = m[1] && m[2] ? Math.min(Number(m[2]), len - 1) : len - 1;
  if (start >= len || end < start) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${len}` } });
  return new Response(buf.slice(start, end + 1), {
    status: 206,
    headers: {
      'Content-Type': 'audio/mpeg',
      'Content-Range': `bytes ${start}-${end}/${buf.byteLength}`,
      'Content-Length': String(end - start + 1),
      'Accept-Ranges': 'bytes',
    },
  });
}

self.addEventListener('push', e => {
  let d = {};
  try { d = e.data ? e.data.json() : {}; } catch (err) {}
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    // Skip the phone notification only when the app is open in front of you (it shows the message itself).
    const open = list.find(c => c.visibilityState === 'visible' && c.focused !== false);
    if (open) { open.postMessage({ type: 'gintaras-note' }); return; }
    return self.registration.showNotification(!d.title || d.title === 'Gintaras' ? 'Wordami' : d.title, {
      body: d.body || '', icon: 'wordami-icon-192.png', badge: 'wordami-icon-192.png', tag: d.tag || 'gintaras', renotify: true, data: { tag: d.tag },
    });
  }));
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  const tag = (e.notification.data && e.notification.data.tag) || '';
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    if (list.length) { list[0].postMessage({ type: 'gintaras-open', tag }); return list[0].focus(); }
    return self.clients.openWindow('./?from=' + tag);
  }));
});
