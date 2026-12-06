#!/usr/bin/env python3
"""Copy of the game's tools/art/kling/stand-survey.py for task 279 (Windows): launches the installed Chrome
(channel="chrome") instead of the playwright Chromium, and serves the lab checkout given in KL_REPO (default: this
checkout) to the page through request routing instead of a local web server; nothing else changed.

Measure what the gods-anim-lab stand's NEW Битва титанов arena plays for every god x action slot (task 200).

Usage: serve a gods-anim-lab checkout on :8766 (python3 -m http.server 8766), then
       python3 tools/art/kling/stand-survey.py tools/art/kling/stand-timing.json [god,god,...]
Based on the stand's own pipeline/r9/tools/survey.py; every action starts on a freshly selected god (no form left by an earlier skill). For the middle arena (key new_bt) it records, per action, the sheet
timing the stand's fx2 wrote into F.sheetT[slot]: dur (seconds the 25 frames play = the natural speed the owner accepted),
rel (release fraction actually used, incl. by-eye R9_REL fixes), exp (when the action's script expects the release),
lag (how long the stand held the script = the sim wind-up the game needs), wait (idle pose before the sheet starts),
plus the sim hit times (ms after the trigger) of the live and the new arena. Output feeds tools/art/kling/import-lab.py.
"""
import asyncio, sys, json
from playwright.async_api import async_playwright
out = sys.argv[1]; only = sys.argv[2].split(',') if len(sys.argv) > 2 else None
PORT = 8766
HOOK = """() => {
  const D = window.__STAND_DEBUG, S = window.SIM_STAND, st0 = S.stepStandBattle;
  window.__log = [];
  S.stepStandBattle = function (B, dt) { const ev = st0.call(this, B, dt); const A = D.getArenas().find(x => x.B === B);
    for (const e of ev) if (e.type === 'hit' || e.type === 'heal') window.__log.push([A.key, e.type, Math.round((A.animClock - (window.__t0 || 0)) * 1000)]);
    return ev; };
  D.state.paused = true;
}"""
RUN = """async ([g, sl]) => { const D = window.__STAND_DEBUG;
  // a fresh arena for every action: an earlier skill may leave a form (Jekyll's super makes him Hyde, so his ult would show Hyde's sheet)
  if (D.state.godId === g) { D.selectGod(window.GODS_MANIFEST.gods.find(x => x.id !== g).id); await new Promise(r => setTimeout(r, 200)); }
  D.selectGod(g); await new Promise(r => setTimeout(r, 350));
  window.__log = []; window.__t0 = D.getArenas()[1].animClock; D.triggerSkill(sl);
  const info = D.getArenas().map(a => { const u = a.focusUnit, el = u && u.fig && [...u.fig.querySelectorAll('.atk')].find(x => x._active);
    return { key: a.key, dur: el ? +el._dur.toFixed(3) : null, rel: el && el._A ? el._A.rel : null, impact: el && el._A ? el._A.impact : null,
      src: el && el._A ? String(el._A.src).replace(/^.*\\//, '') : null, ns: !!(el && el._A && el._A.isNewSheet), prev: !!(el && el._A && el._A.isPrevSheet) }; });
  for (let i = 0; i < 260; i++) D.stepManual(.0125);
  const A = D.getArenas();
  return info.map((x, i) => { let sheetT = null;
    try { const acts = A[i].fx2.W.acts.filter(q => q.vu && q.vu.gu === A[i].focusUnit && q.F.sheetT && q.F.sheetT[sl]);
      if (acts.length) { const s = acts[acts.length - 1].F.sheetT[sl]; sheetT = { dur: s.dur, rel: s.rel, exp: s.exp, lag: s.lag || 0, wait: s.wait || 0, stretched: !!s.stretched }; } } catch (e) { }
    return Object.assign(x, { sheetT, hold: +((A[i].holdTotal || 0).toFixed(4)),
      hits: [...new Set(window.__log.filter(l => l[0] === x.key && l[1] === 'hit').map(l => l[2]))].slice(0, 8),
      heals: [...new Set(window.__log.filter(l => l[0] === x.key && l[1] === 'heal').map(l => l[2]))].slice(0, 4) }); }); }"""
async def main():
    errs = []; res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(channel='chrome', headless=True); pg = await b.new_page(viewport={'width': 1920, 'height': 960})
        import os, mimetypes
        ROOTDIR = os.environ.get('KL_REPO') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        async def serve(route):
            path = route.request.url.split(f'localhost:{PORT}/', 1)[1].split('?')[0].split('#')[0] or 'index.html'
            f = os.path.join(ROOTDIR, *path.split('/'))
            if os.path.isfile(f):
                await route.fulfill(status=200, body=open(f, 'rb').read(), headers={'Content-Type': mimetypes.guess_type(f)[0] or 'application/octet-stream'})
            else:
                await route.fulfill(status=404, body=b'')
        await pg.route(f'http://localhost:{PORT}/**', serve)
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'http://localhost:{PORT}/index.html'); await pg.wait_for_timeout(2500)
        gods = await pg.evaluate("() => window.GODS_MANIFEST.gods.filter(g => g.group === 'existing').map(g => g.id)")
        await pg.evaluate(HOOK)
        for g in gods:
            if only and g not in only: continue
            for sl in ('atk', 'sup', 'hyp'):
                n0 = len(errs)
                try: r = await pg.evaluate(RUN, [g, sl])
                except Exception as e: r = [{'err': str(e)[:200]}]
                res[g + ':' + sl] = {'arenas': r, 'errs': errs[n0:][:3]}
        ver = await pg.evaluate("() => (document.querySelector('script[src*=\"app.js\"]') || {}).src || ''")
        await b.close()
    json.dump({'stand': ver, 'actions': res}, open(out, 'w', encoding='utf-8'), indent=1)
    print(len(res), 'actions;', sum(1 for v in res.values() if v['errs']), 'with console errors')
asyncio.run(main())
