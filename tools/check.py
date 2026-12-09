#!/usr/bin/env python3
"""Coal Haul check: runs the game's own self-check (the same as /check in the game's chat)
in a test browser, on a new game, and prints what passed and what failed.

  python3 tools/check.py              # check index.html next to this folder
  python3 tools/check.py --shots DIR  # also save a picture of the map after the check
  python3 tools/check.py --keep-save  # also keep this version's save in tools/saves/ (do it once per version pushed)

It also starts each town preset and checks it, and loads every save file in tools/saves/ (old versions of the game) and checks that
each one loads without errors, so a change that breaks old saves is caught.
Exit code 0: everything passed. 1: something failed. 2: the check could not run.

Needs: pip install playwright, and Chrome or Chromium (set CHROME=/path/to/chrome if it
is not found by itself).
"""
import asyncio, glob, json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = 'file://' + os.path.join(ROOT, 'index.html')


def chrome_path():
    for p in [os.environ.get('CHROME'), shutil.which('google-chrome'), shutil.which('chromium'),
              shutil.which('chromium-browser')]:
        if p:
            return p
    return None


async def new_page(b, errs):
    pg = await b.new_page(viewport={'width': 1200, 'height': 900})
    pg.on('pageerror', lambda e: errs.append(str(e)))
    return pg


async def main():
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print('Playwright is missing: pip install playwright')
        return 2
    shots = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
    ok = True
    async with async_playwright() as p:
        exe = chrome_path()
        b = await p.chromium.launch(**({'executable_path': exe} if exe else {}), args=['--no-sandbox'])
        # 1. the self-check on a new game
        errs = []
        pg = await new_page(b, errs)
        await pg.goto(GAME)
        await pg.wait_for_timeout(800)
        await pg.click('#mm-new')
        await pg.wait_for_timeout(300)
        await pg.click('#town-own')   # the start window: build your own (the empty map)
        await pg.wait_for_timeout(300)
        await pg.click('button[data-c]')
        await pg.click('#colok')   # the colour window: select, then Confirm
        await pg.wait_for_timeout(1500)
        # a new game starts on an empty map: only the player's garage, somewhere near the middle, and no roads (decided 19 Nov)
        st = await pg.evaluate("()=>({b:NETX.units.filter(([k])=>!isGone(k)).map(([k,U])=>k+' '+U.c0+','+U.r0),roads:RC.size+WT.size+WD.size,kit:GI.filter(i=>i.rm===garageB.id).map(i=>i.type).sort().join(','),tap:garageB.hose||'',inh:!!IN&&IN.o.n==='garage',pk:Object.values(veh).filter(v=>v.starter).map(v=>v.bed).join(','),tr:Object.values(trl).map(t=>t.kind+(t.out?'':'(stored)')).sort().join(',')})")
        # and the player in the house, with 2 short hoses and a water pump on its floor, and no hose on the tap (decided 25 Nov)
        # a flatbed pickup and no trailer; a small bulk container, a small tank container and (2 Dec) a small log container behind the house, by the garage crane (decided 1 Dec)
        start_ok = len(st['b']) == 1 and st['b'][0].startswith('garage ') and st['roads'] == 0 and st['kit'] == 'hoses,hoses,pump' and not st['tap'] and st['inh'] and st['pk'] == 'flat' and st['tr'] == 'ctbs,ctls,ctqs'
        res = await pg.evaluate("async()=>{const R=await runChecks({restore:false});const L=chkLines(R);return {ver:R.ver,sum:L.sum,fails:L.fails,ok:L.ok,groups:R.groups}}")
        print('Coal Haul v%s check' % res['ver'])
        for g, v in res['groups'].items():
            n = v['pass'] + len(v['fail'])
            print('  %s %-10s %d/%d' % ('✓' if not v['fail'] else '✗', g, v['pass'], n))
        for f in res['fails']:
            print('  ✗ ' + f)
        for e in errs:
            print('  ✗ page error: ' + e)
        print('  %s start     new game: %s, %d road tiles; in the house: %s; on the tap: %s; pickup bed: %s; trailers / containers: %s' % ('✓' if start_ok else '✗', ', '.join(st['b']) or 'nothing', st['roads'], st['kit'] or 'nothing', st['tap'] or 'nothing', st['pk'] or 'none', st['tr'] or 'none'))
        ok = res['ok'] and not errs and start_ok
        if '--keep-save' in sys.argv:
            # a save of this version, every building built: later versions must still load it
            d = await pg.evaluate("()=>{const d=gameSave();d.name='check v'+VER;return JSON.stringify(d)}")
            os.makedirs(os.path.join(ROOT, 'tools', 'saves'), exist_ok=True)
            fn = os.path.join(ROOT, 'tools', 'saves', 'v%s.json' % res['ver'])
            open(fn, 'w', encoding='utf-8').write(d)
            print('  kept the save %s (%d KB)' % (os.path.relpath(fn, ROOT), len(d) // 1024))
        if shots:
            os.makedirs(shots, exist_ok=True)
            await pg.screenshot(path=os.path.join(shots, 'after-check.png'))
        await pg.close()
        # 2. every town preset (0.1.48; the oil block with the refinery, asphalt plant and oil pump since 0.1.51): all its 21 buildings stand (the zinc mine in the oil block since 0.1.54), its roads are all gravel (0.1.53), every yard that needs power touches a power plant, every gate has a road, the roads are all joined, and the player starts in the host's garage
        TOWN_JS = """()=>{const on=Object.keys(YB).filter(k=>!isGone(k)),pow=Object.keys(PWANT).filter(k=>!isGone(k)),bad=[];
 for(const k of on){const l=LOTS[YB[k].li];for(const g of GATES(l)){let ok=false;for(const[k2,m]of RC){const[c,r]=k2.split(',').map(Number);if(!(gateBits(c,r)&m))continue;ok=ok||(g.side==='S'&&r*TS===l.y1&&c*TS>=g.a&&c*TS<g.b)||(g.side==='N'&&(r+1)*TS===l.y0&&c*TS>=g.a&&c*TS<g.b)||(g.side==='E'&&c*TS===l.x1&&r*TS>=g.a&&r*TS<g.b)||(g.side==='W'&&(c+1)*TS===l.x0&&r*TS>=g.a&&r*TS<g.b)}if(!ok)bad.push(k+' '+g.side)}}
 const seen=new Set(),st=[[...RC.keys()][0]];while(st.length){const k=st.pop();if(!k||seen.has(k))continue;seen.add(k);const[c,r]=k.split(',').map(Number),m=RC.get(k);for(const d of BDIR)if(m&d.b){const n=ck(c+d.dc,r+d.dr);if(RC.has(n))st.push(n)}}
 const sites=on.filter(k=>yardSite(k)&&ytype(k)!=='garage'&&ytype(k)!=='mine'&&BLD[k]&&BLD[k].built);
 return{n:on.length,types:[...new Set(on.map(ytype))].length,nopower:pow.filter(k=>!pwLinks(k).length),gates:bad,roads:RC.size,joined:seen.size,built:sites,garage:!isGone('garage')&&!!IN&&IN.o.n==='garage',paved:[...RC.keys()].filter(k=>rkOf(k)!=='gravel').length}}"""
        for town in ['line', 'grid', 'village']:
            errs = []
            pg = await new_page(b, errs)
            await pg.goto(GAME)
            await pg.wait_for_timeout(800)
            await pg.click('#mm-new')
            await pg.wait_for_timeout(300)
            await pg.click('#town-' + town)
            await pg.wait_for_timeout(300)
            await pg.click('button[data-c]')
            await pg.click('#colok')
            await pg.wait_for_timeout(1500)
            t = await pg.evaluate(TOWN_JS)
            good = not errs and t['n'] == 21 and t['types'] == 19 and not t['nopower'] and not t['gates'] and t['roads'] > 0 and t['joined'] == t['roads'] and not t['built'] and t['garage'] and not t['paved']
            print('  %s town %-8s %d buildings, %d road tiles (%d joined, gravel)%s%s%s%s%s%s' % ('✓' if good else '✗', town, t['n'], t['roads'], t['joined'], '; no power: ' + ', '.join(t['nopower']) if t['nopower'] else '', '; no road at the gate: ' + ', '.join(t['gates']) if t['gates'] else '', '; not a site: ' + ', '.join(t['built']) if t['built'] else '', '' if t['garage'] else '; the player is not in the garage', ('; %d road tiles not gravel' % t['paved']) if t['paved'] else '', '; ' + '; '.join(errs[:3]) if errs else ''))
            ok = ok and good
            await pg.close()
        # 3. every old save loads
        saves = sorted(glob.glob(os.path.join(ROOT, 'tools', 'saves', '*.json')))
        for f in saves:
            errs = []
            pg = await new_page(b, errs)
            await pg.goto(GAME)
            await pg.wait_for_timeout(600)
            raw = open(f, encoding='utf-8').read()
            await pg.evaluate("raw=>loadFrom(raw)", raw)
            await pg.wait_for_timeout(2500)
            st = await pg.evaluate("()=>({menu:MENU,n:Object.keys(veh).length})")
            good = not errs and not st['menu']
            print('  %s old save %s' % ('✓' if good else '✗', os.path.basename(f)) + ('' if good else ': ' + '; '.join(errs[:3] or ['did not start'])))
            ok = ok and good
            await pg.close()
        await b.close()
    print('Everything passed.' if ok else 'Something failed.')
    return 0 if ok else 1


if __name__ == '__main__':
    try:
        sys.exit(asyncio.run(main()))
    except Exception as e:
        print('The check could not run: %s' % e)
        sys.exit(2)
