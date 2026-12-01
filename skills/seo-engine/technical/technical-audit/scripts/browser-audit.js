// browser-audit.js — выборочный технический аудит без краулера.
// Запуск: открыть любую страницу целевого сайта в браузере, вставить в консоль (или выполнить через javascript_tool).
// Работает только с тем же origin. Запускать порциями (≤8 URL за раз), чтобы вывод не обрезался.
// Ограничение: из браузера не виден код редиректа (301/302) — для этого curl -I или вкладка Network.
//
// 1) Пробы служебных файлов и типовые страницы:
//    await audit(['/', '/robots.txt', '/sitemap.xml', '/nonexistent-test-page'])
// 2) Выборка из sitemap по типам страниц (по первым сегментам пути):
//    const s = await sitemapSample(3); await audit(s.slice(0, 8))
// 3) Состав sitemap: await sitemapStats()

const clean = s => (s == null ? null : String(s).replace(/[?&=]/g, '~'));

async function audit(urls) {
  const out = [];
  for (const u of urls) {
    try {
      const r = await fetch(u, { redirect: 'follow' });
      const txt = await r.text();
      const ct = (r.headers.get('content-type') || '').split(';')[0];
      const o = { u: clean(u.slice(0, 70)), s: r.status, redirected: r.redirected, final: clean(r.url.replace(location.origin, '').slice(0, 70)), ct, xr: r.headers.get('x-robots-tag'), len: txt.length };
      if (ct.includes('html')) {
        const doc = new DOMParser().parseFromString(txt, 'text/html');
        const g = (sel, a) => { const e = doc.querySelector(sel); return e ? (a ? e.getAttribute(a) : e.textContent.trim()) : null; };
        const canon = g('link[rel=canonical]', 'href');
        o.title_len = (g('title') || '').length;
        o.desc_len = (g('meta[name=description]', 'content') || '').length;
        o.robots = g('meta[name=robots]', 'content');
        o.canonical_self = canon ? canon === location.origin + u : null;
        o.h1 = doc.querySelectorAll('h1').length;
        o.hreflang = doc.querySelectorAll('link[rel=alternate][hreflang]').length;
        o.jsonld = [...doc.querySelectorAll('script[type="application/ld+json"]')].map(e => { try { const j = JSON.parse(e.textContent); return (Array.isArray(j) ? j : [j]).map(i => i['@type'] || '?').join('+'); } catch (_) { return 'invalid'; } }).join(',');
        o.words = (doc.body ? doc.body.innerText : '').split(/\s+/).length;
      } else {
        o.directives = txt.split('\n').filter(l => /^(user-agent|disallow|allow|sitemap)/i.test(l.trim())).slice(0, 30).map(l => clean(l.trim().slice(0, 90)));
      }
      out.push(o);
    } catch (e) { out.push({ u, error: String(e).slice(0, 60) }); }
  }
  return JSON.stringify(out);
}

async function sitemapLocs() {
  const x = await (await fetch('/sitemap.xml')).text();
  return [...x.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1].replace(location.origin, ''));
}

async function sitemapStats() {
  const locs = await sitemapLocs();
  const types = {};
  locs.forEach(l => { const p = l.split('/').filter(Boolean); const k = (p[0] || '') + '/' + (p[1] || ''); types[k] = (types[k] || 0) + 1; });
  return JSON.stringify({ total: locs.length, unique: new Set(locs).size, types });
}

async function sitemapSample(perType) {
  const locs = await sitemapLocs();
  const by = {};
  locs.forEach(l => { const p = l.split('/').filter(Boolean); const k = (p[0] || '') + '/' + (p[1] || ''); (by[k] = by[k] || []).push(l); });
  const sample = [];
  Object.values(by).forEach(a => { const step = Math.max(1, Math.floor(a.length / perType)); a.filter((_, i) => i % step === 0).slice(0, perType).forEach(x => sample.push(x)); });
  return sample;
}
