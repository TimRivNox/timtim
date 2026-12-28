"""Gereedschap om cursus.html open te maken, aan te passen en weer dicht te doen.

cursus.html is één groot bestand. Dit script splitst het in kleine bestanden per slide, en maakt er daarna
weer één geheel van. Je hebt enkel Python nodig, geen extra packages.

    python cursusgereedschap.py lees 3.1/maak            de tekst van één slide (of van een hele les: lees 3.1)
    python cursusgereedschap.py zoek "steekproef"        op welke slides staat dit?
    python cursusgereedschap.py uitpakken                cursus.html wordt de map werk/
    python cursusgereedschap.py vorm 3.1                 welke data gebruikt deze les, en hoe zit die in elkaar?
    python cursusgereedschap.py inpakken                 werk/ wordt "mijn cursus.html"
    python cursusgereedschap.py controle [3.1]           is de structuur nog gelijk? Wat bleef er staan?
    python cursusgereedschap.py bekijk 3.1/maak          foto van een slide, en fouten in de pagina
    python cursusgereedschap.py doorloop 2.11            klikt en schuift alles in een les, en schrijft elke zin op
    python cursusgereedschap.py stand                    welke lessen zijn al van jou?

Opties: --cursus <pad naar cursus.html>   --werk <map>   --uit <bestand>   --doe "<javascript>" (bij bekijk)
"""
import argparse, base64, hashlib, html, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

for s_ in (sys.stdout, sys.stderr):
    try: s_.reconfigure(encoding='utf-8')
    except Exception: pass

BLOK = re.compile(r'(<script id="([\w.-]+)" type="application/json">)(.*?)(</script>)', re.S)
START = re.compile(r'<section class="scene[ "]|<div class="deel|<section class="verder"')
SCENE = re.compile(r'<section class="scene[ "]')
JSONBLOK = re.compile(r'(<script[^>]*type="application/json"[^>]*>)(.*?)(</script>)', re.S)
OUD = {'vliegtuigcrashes': r'crash(?!t)|vliegtuig|Boeing|luchtvaart', 'treinen': r'\btrein|Infrabel|halte\b|\bperron|spoorlijn',
       'luchthaven': r'luchthaven|boarding|check-in|de-icing|passagier', 'brouwerij': r'brouwer|gisttank|\btank',
       'geiser': r'geiser|Old Faithful|uitbarsting', 'wijn': r'\bwijn', 'huizen': r'\bhuizen|advertentie|\bEPC\b|Immoweb',
       'schoolstraat': r'schoolstraat|Telraam', 'krantentitels': r'Upworthy|\bkrantentitel|\bkoppen\b', 'weerbericht': r'weerbericht|weermodel|almanak',
       'fabriek': r'\bfabriek', 'verkeersongevallen': r'ongeval'}


def lees(p): return Path(p).read_text(encoding='utf-8')
def schrijf(p, t):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t, encoding='utf-8', newline='\n')
def dump(o): return json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def veilig(t): return t.replace('</', '<\\/')
def stop(t): print('STOP:', t); sys.exit(1)


def vind_cursus(a):
    if a.cursus: p = Path(a.cursus)
    else:
        hier = Path(__file__).resolve().parent
        kan = [Path.cwd() / 'origineel' / 'cursus.html', Path.cwd() / 'cursus.html', hier / 'cursus.html', hier.parent / 'cursus.html', hier.parent / 'origineel' / 'cursus.html']
        p = next((k for k in kan if k.exists()), None)
    if not p or not p.exists(): stop('cursus.html niet gevonden. Geef het pad mee met --cursus "C:\\...\\cursus.html"')
    return p


def platte_tekst(s):
    s = re.sub(r'<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<(/p|/li|/h\d|/tr|br|/div|/summary|/pre)[^>]*>', '\n', s); s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', s)).strip()


def slide_info(s):
    """id, korte naam, titel en zoektekst van een slide, zoals het register ze nodig heeft"""
    g = re.search(r'id="([\w-]+)"[^>]*data-t="([^"]*)"[^>]*>\s*(?:<p class="opg">[^<]*</p>\s*)?<h[12]>(.*?)</h[12]>', s, re.S)
    if not g: return None
    k = re.sub(r'<(script|style|svg|details).*?</\1>', '', s, flags=re.S)
    k = ' '.join(html.unescape(re.sub('<[^>]+>', ' ', k)).split())
    return [g[1], html.unescape(g[2]), html.unescape(re.sub('<[^>]+>', '', g[3])), k[:2500]]


def blokken(t): return {m[2]: m[3] for m in BLOK.finditer(t)}


def splits(main):
    """de inhoud van een les in stukken: elke slide en elke tussentitel apart. Aan elkaar geplakt is het weer het geheel."""
    pl = [m.start() for m in START.finditer(main)]; r = [('00_begin', main[:pl[0]])] if pl[0] else []; laatste = 'begin'
    for i, (a, b) in enumerate(zip(pl, pl[1:] + [len(main)]), 1):
        s = main[a:b]; g = re.match(r'<section class="scene[^>]*?id="([\w-]+)"', s)
        n = g[1] if g else ('einde' if 'verder' in s[:30] else 'tussentitel'); r.append((f'{i:02d}_{n}', s))
    return r


def pak_uit(cursus, werk, kaal=False):
    t = lees(cursus); B = blokken(t); werk = Path(werk); order = [k[2:] for k in B if k.startswith('l-')]
    schrijf(werk / 'schil.html', BLOK.sub(lambda m: f'{m[1]}@@{m[2]}@@{m[4]}', t))
    schrijf(werk / 'inhoudspagina.html', json.loads(B['b-home'])); schrijf(werk / 'register.json', json.dumps(json.loads(B['b-reg']), ensure_ascii=False, indent=1))
    I = {x['k']: x for x in json.loads(B['b-info'])}
    for k in order:
        d = werk / 'lessen' / k; L = json.loads(B['l-' + k]); h = L['h']; a, b = h.index('<main>') + 6, h.index('</main>'); n = 0
        def eruit(m):
            nonlocal n; n += 1; i = re.search(r'id="([\w-]+)"', m[1]); naam = i[1] if i else f'blok{n}'; schrijf(d / 'data' / f'{naam}.json', m[2]); return f'{m[1]}@@data:{naam}@@{m[3]}'
        schrijf(d / 'voor.html', JSONBLOK.sub(eruit, h[:a])); schrijf(d / 'na.html', JSONBLOK.sub(eruit, h[b:]))
        for naam, s in splits(h[a:b]): schrijf(d / 'slides' / f'{naam}.html', JSONBLOK.sub(eruit, s))
        schrijf(d / 'script.js', L['j']); L['d'] and schrijf(d / 'script_vooraf.js', L['d'])
        for bn, u in json.loads(B['p-' + k]).items():
            g = re.match(r'data:image/([\w+]+);base64,(.*)', u, re.S)
            (d / 'beelden').mkdir(parents=True, exist_ok=True); (d / 'beelden' / f'{bn}.{g[1].replace("svg+xml", "svg")}').write_bytes(base64.b64decode(g[2]))
        i = I[k]; schrijf(d / 'les.json', json.dumps({'titel': L['t'], 'bestanden': i['f'], 'crisp': i['c'], 'vragen': i['v'], 'aantal': i['n']}, ensure_ascii=False, indent=1))
    schrijf(werk / 'volgorde.json', dump(order)); return order


def pak_in(werk, uit, mijn=True):
    werk = Path(werk); order = json.loads(lees(werk / 'volgorde.json')); V = {}; I = []
    for k in order:
        d = werk / 'lessen' / k; J = json.loads(lees(d / 'les.json'))
        def erin(t):
            def f(m):
                x = lees(d / 'data' / f'{m[1]}.json')
                try: json.loads(x)
                except ValueError as e: stop(f'les {k}: data/{m[1]}.json is geen geldige json ({e})')
                return x if '</' not in x else veilig(x)
            return re.sub(r'@@data:([\w-]+)@@', f, t)
        S = [lees(p) for p in sorted((d / 'slides').glob('*.html'))]; main = ''.join(S)
        h = erin(lees(d / 'voor.html') + main + lees(d / 'na.html')); pre = d / 'script_vooraf.js'
        V['l-' + k] = {'t': J['titel'], 'h': h, 'd': lees(pre) if pre.exists() else '', 'j': lees(d / 'script.js')}
        V['p-' + k] = {p.stem: f'data:image/{"svg+xml" if p.suffix == ".svg" else p.suffix[1:]};base64,' + base64.b64encode(p.read_bytes()).decode() for p in sorted((d / 'beelden').glob('*.*'))} if (d / 'beelden').exists() else {}
        s = [x for x in (slide_info(m) for m in re.findall(r'<section class="scene[ "].*?</section>', main, re.S)) if x]
        I.append({'c': J['crisp'], 'k': k, 't': J['titel'], 's': s, 'n': J['aantal'], 'v': J['vragen'], 'f': J['bestanden']})
    V['b-info'] = I; V['b-reg'] = json.loads(lees(werk / 'register.json')); V['b-home'] = lees(werk / 'inhoudspagina.html')
    t = re.sub(r'@@([\w.-]+)@@(?=</script>)', lambda m: veilig(dump(V[m[1]])), lees(werk / 'schil.html'))
    if mijn: t = t.replace("'ds2-'", "'ds2mijn-'").replace("'ds2-thema'", "'ds2mijn-thema'").replace("indexedDB.open('ds2'", "indexedDB.open('ds2mijn'")   # eigen voortgang en comments, los van het origineel
    schrijf(uit, t); return t


def vingerafdruk(d):
    d = Path(d); return {str(p.relative_to(d)).replace('\\', '/'): hashlib.md5(p.read_bytes()).hexdigest() for p in d.rglob('*') if p.is_file()}


def origineel(a):
    """het origineel uitgepakt naast het werk, om mee te vergelijken"""
    o = Path(a.werk).parent / '.origineel_uitgepakt'
    if not (o / 'volgorde.json').exists(): pak_uit(vind_cursus(a), o)
    return o


def node(f):
    n = shutil.which('node')
    if not n: return None
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / 'x.cjs'; p.write_text('((addEventListener,MutationObserver,ResizeObserver,history,location)=>{' + lees(f) + '\n})', encoding='utf-8')
        r = subprocess.run([n, '--check', str(p)], capture_output=True, text=True, encoding='utf-8'); return '' if r.returncode == 0 else (r.stderr or '').strip().split('\n')[-1] + ' ' + ' '.join((r.stderr or '').split('\n')[1:3])


def controle(a):
    o, w = origineel(a), Path(a.werk); fout = 0; order = json.loads(lees(o / 'volgorde.json'))
    if json.loads(lees(w / 'volgorde.json')) != order: print('FOUT  de lessen of hun volgorde zijn veranderd'); fout += 1
    for k in [a.wat] if a.wat else order:
        O, W = o / 'lessen' / k, w / 'lessen' / k; so, sw = ([p.name for p in sorted((x / 'slides').glob('*.html'))] for x in (O, W)); F, L = [], []
        if so != sw: F.append(f'andere slides. Weg: {sorted(set(so) - set(sw))}, nieuw: {sorted(set(sw) - set(so))}')
        gelijk = []
        for n in sorted(set(so) & set(sw)):
            x, y = lees(O / 'slides' / n), lees(W / 'slides' / n)
            if x == y: 'tussentitel' in n or 'einde' in n or 'begin' in n or gelijk.append(n[3:-5]); continue
            for naam, p in (('een andere slide-id', r'<section class="scene[^>]*?id="[\w-]+"'), ('een ander aantal vragen', r'class="vraag" data-goed')):
                q, z = re.findall(p, x), re.findall(p, y)
                if naam.endswith('id') and [re.search(r'id="([\w-]+)"', m)[1] for m in q] != [re.search(r'id="([\w-]+)"', m)[1] for m in z] or not naam.endswith('id') and len(q) != len(z): F.append(f'{n}: {naam}')
            for e in ('section', 'div', 'table', 'details', 'button', 'ul', 'ol'):
                if y.count(f'<{e}') != y.count(f'</{e}>') and x.count(f'<{e}') == x.count(f'</{e}>'): F.append(f'{n}: <{e}> niet goed gesloten')
            if 'class="lees"' in x and len(platte_tekst(y)) < .7 * len(platte_tekst(x)): L.append(f'{n}: veel korter dan het origineel ({len(platte_tekst(y))} tegen {len(platte_tekst(x))} tekens)')
            for g in re.finditer(r'<div class="vraag" data-goed="(\d+)".*?</ul>', y, re.S):
                if int(g[1]) >= g[0].count('<li>'): F.append(f'{n}: data-goed={g[1]} bestaat niet')
        alles = ''.join(lees(p) for p in W.rglob('*.html')) + lees(W / 'script.js')
        for p in sorted((W / 'data').glob('*.json')) if (W / 'data').exists() else []:
            try: json.loads(lees(p))
            except ValueError as e: F.append(f'data/{p.name}: geen geldige json ({e})')
        ids = lambda d: set(re.findall(r'id="([\w-]+)"', ''.join(lees(p) for p in (d / 'slides').glob('*.html'))))
        weg = {i for i in ids(O) - ids(W) if re.search(rf'[\'"`#]{re.escape(i)}[\'"`]', lees(W / 'script.js'))}
        if weg: F.append(f'het script zoekt onderdelen die weg zijn: {sorted(weg)}')
        n = node(W / 'script.js')
        if n: F.append(f'script.js: {n}')
        if vingerafdruk(O) == vingerafdruk(W): print(f'      {k}  nog volledig origineel'); continue
        rest = [f'{nm} {len(m)}x' for nm, p in OUD.items() if (m := re.findall(p, platte_tekst(alles), re.I))]
        print(f'{"FOUT " if F else "ok   "} {k}  {len(sw)} stukken, {len(gelijk)} slides letterlijk gelijk aan het origineel')
        for x in F: print('        FOUT', x)
        for x in L: print('        kijk na:', x)
        if gelijk: print('        gelijk in het slidebestand (hun zinnen staan vaak in script.js, kijk daar ook):', ', '.join(gelijk))
        if rest: print('        nog te zien uit het origineel (mag, als het zo in je plan staat):', ', '.join(rest))
        fout += len(F)
    print('\n' + ('Alles in orde wat ik kan nakijken.' if not fout else f'{fout} fouten. Los ze op voor je inpakt.') + ('' if shutil.which('node') else ' (node niet gevonden: het javascript is niet nagekeken. Activeer syntra-ds.)')); return fout


def vorm_van(x, d=0):
    if isinstance(x, dict):
        if d > 2: return f'object met {len(x)} velden'
        return '{' + ', '.join(f'{k}: {vorm_van(v, d + 1)}' for k, v in list(x.items())[:14]) + (f', ... ({len(x)} velden)' if len(x) > 14 else '') + '}'
    if isinstance(x, list): return f'[{len(x)} x {vorm_van(x[0], d + 1)}]' if x else '[leeg]'
    if isinstance(x, str): return 'tekst "' + x[:22] + ('..."' if len(x) > 22 else '"')
    return 'leeg' if x is None else f'{type(x).__name__} {x}'


def browser():
    v = os.environ
    kan = [Path(v.get(m, 'C:/')) / p for m in ('PROGRAMFILES(X86)', 'PROGRAMFILES', 'LOCALAPPDATA') for p in ('Microsoft/Edge/Application/msedge.exe', 'Google/Chrome/Application/chrome.exe')]
    kan += [Path('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'), Path('/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge')]
    r = next((str(k) for k in kan if k.exists()), None) or next((shutil.which(n) for n in ('google-chrome', 'chromium', 'chromium-browser', 'chrome', 'msedge', 'microsoft-edge') if shutil.which(n)), None)
    return r or stop('geen Edge of Chrome gevonden. Open het bestand zelf in je browser.')


def bekijk(a):
    bron = Path(a.uit) if Path(a.uit).exists() else vind_cursus(a); uit = Path(a.werk).parent / 'fotos' / (a.wat.replace('/', '_') + '.png'); uit.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        p = Path(t) / 'x.html'; sid = a.wat.partition('/')[2]
        solo = f'setTimeout(()=>{{const s=document.getElementById("{sid}");if(!s)return console.error("DOE slide {sid} niet gevonden");[...s.parentElement.children].forEach(x=>{{if(x!==s&&x.tagName!=="STYLE"&&x.tagName!=="SCRIPT")x.style.display="none"}});scrollTo(0,0);console.log("HOOGTE "+Math.ceil(document.documentElement.scrollHeight))}},2500);' if sid else ''
        doe = f'<script>setTimeout(()=>{{try{{{a.doe}}}catch(e){{console.error("DOE "+e)}}}},1500);{solo}</script>'
        mond = '<script>addEventListener("error",e=>console.error("PAGINAFOUT "+e.message+" regel "+e.lineno))</script>'
        s = lees(bron); i = s.find('<head>') + 6 if '<head>' in s else 0; j = s.rfind('</body>'); j = j if j > 0 else len(s); p.write_text(s[:i] + ('' if i else '') + (mond if i else '') + s[i:j] + doe + s[j:], encoding='utf-8')
        c = [browser(), '--headless=new', '--disable-gpu', '--no-first-run', '--hide-scrollbars', f'--user-data-dir={t}/profiel', f'--window-size=1366,{a.hoog}', '--virtual-time-budget=6000', '--enable-logging=stderr', f'--screenshot={uit.resolve()}', p.resolve().as_uri() + '#' + a.wat]
        if hasattr(os, 'geteuid') and os.geteuid() == 0: c.insert(1, '--no-sandbox')
        r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
    f = sorted(set(re.findall(r'"((?:Uncaught|PAGINAFOUT|DOE|Error)[^\n]*?)", source', r.stderr)))
    f = [x for x in f if '<path> attribute' not in x and '<svg> attribute' not in x]   # tekent even zonder maat, ook in het origineel
    print('foto:', uit if uit.exists() else 'niet gelukt'); print('fouten in de pagina:', '\n   '.join(f) if f else 'geen')


LOOP = """setTimeout(()=>{const U=[],T=s=>(s.querySelector('.stage')?.innerText||'').replace(/\\s+/g,' '),zie=(s,w)=>U.push(s.id+' ['+w+'] '+T(s)),ev=(e,n)=>e.dispatchEvent(new Event(n,{bubbles:true}));
for(const s of document.querySelectorAll('section.scene')){if(!s.querySelector('.stage'))continue;zie(s,'begin');try{
for(const r of s.querySelectorAll('.stage input[type=range]')){const o=r.value,a=+r.min,b=+r.max,p=Math.max(+r.step||1,(b-a)/60);for(let v=a;v<=b+1e-9;v+=p){r.value=v;ev(r,'input');zie(s,'schuif '+r.value)}r.value=o;ev(r,'input')}
for(const q of s.querySelectorAll('.stage select'))for(const o of [...q.options]){q.value=o.value;ev(q,'change');zie(s,'keuze '+o.text)}
for(let k=0;k<Math.min(60,s.querySelectorAll('.stage button').length);k++){const b=s.querySelectorAll('.stage button')[k];if(!b||b.disabled||b.classList.contains('zoom')||b.dataset.kopieer||/Voer uit/.test(b.textContent))continue;const n=b.textContent.trim().slice(0,40);b.click();zie(s,'knop '+n)}
}catch(e){U.push(s.id+' [FOUT] '+e)}}
const d=document.createElement('pre');d.id='doorloop-uit';d.textContent=U.join('\\n');document.body.innerHTML='';document.body.append(d)},2500)"""


def doorloop(a):
    """klikt en schuift alles in één les, en bewaart elke tekst die dan verschijnt"""
    bron = Path(a.uit) if Path(a.uit).exists() else vind_cursus(a); uit = Path(a.werk).parent / 'fotos' / f'doorloop {a.wat}.txt'; uit.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        p = Path(t) / 'x.html'; s = lees(bron); j = s.rfind('</body>'); j = j if j > 0 else len(s)
        p.write_text(s[:j] + f'<script>{LOOP}</script>' + s[j:], encoding='utf-8')
        c = [browser(), '--headless=new', '--disable-gpu', '--no-first-run', f'--user-data-dir={t}/profiel', '--window-size=1366,1400', '--virtual-time-budget=9000', '--dump-dom', p.resolve().as_uri() + '#' + a.wat]
        if hasattr(os, 'geteuid') and os.geteuid() == 0: c.insert(1, '--no-sandbox')
        r = subprocess.run(c, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240)
    i = r.stdout.find('<pre id="doorloop-uit">')
    if i < 0: stop('de les startte niet. Draai eerst bekijk en los de fouten op.')
    L = list(dict.fromkeys(html.unescape(r.stdout[i + 23:r.stdout.find('</pre>', i)]).split('\n'))); schrijf(uit, '\n'.join(L))
    fout = [x for x in L if re.search(r'undefined|\bNaN\b|Infinity|\[object|\[FOUT\]', x)]
    print(f'{len(L)} toestanden bewaard in {uit}. Lees ze na: klopt elke zin met het getal ernaast?'); print('verdacht:', '\n   '.join(x[:220] for x in fout) if fout else 'niets')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('actie', choices=['lees', 'zoek', 'uitpakken', 'vorm', 'inpakken', 'controle', 'bekijk', 'doorloop', 'stand']); p.add_argument('wat', nargs='?', default='')
    p.add_argument('--cursus'); p.add_argument('--werk', default='werk'); p.add_argument('--uit', default='mijn cursus.html'); p.add_argument('--doe', default=''); p.add_argument('--hoog', type=int, default=1400); p.add_argument('--opnieuw', action='store_true'); a = p.parse_args(); w = Path(a.werk)
    if a.actie in ('lees', 'zoek'):
        B = blokken(lees(vind_cursus(a))); I = json.loads(B['b-info'])
        if a.actie == 'zoek':
            q = a.wat.lower(); r = [(l['k'], s) for l in I for s in l['s'] if q in ' '.join(s[1:]).lower()]
            print('\n'.join(f'{k}/{s[0]}  {s[2]}' for k, s in r[:40]) or 'Niets gevonden. Probeer een korter woord.'); return
        k, _, sid = a.wat.partition('/')
        if 'l-' + k not in B: print('\n'.join(f"{l['k']}  {l['t']}" for l in I)); return
        h = json.loads(B['l-' + k])['h']; m = h[h.index('<main>'):h.index('</main>')]; L = [s for s in re.findall(r'<section class="scene[ "].*?</section>', m, re.S)]
        if sid: L = [s for s in L if f'id="{sid}"' in s[:200]] or stop(f'geen slide {sid} in les {k}')
        for s in L: print(f"\n=== {k}/{re.search(r'id=.([a-zA-Z0-9_-]+)', s)[1]}\n{platte_tekst(s)}")
    elif a.actie == 'uitpakken':
        if (w / 'volgorde.json').exists() and not a.opnieuw: stop(f'{w} bestaat al. Je aanpassingen zouden verdwijnen. Zeker? Voeg --opnieuw toe.')
        print(f'{len(pak_uit(vind_cursus(a), w))} lessen uitgepakt in {w}/lessen'); origineel(a)
    elif a.actie == 'vorm':
        d = w / 'lessen' / a.wat; L = sorted((d / 'data').glob('*.json')) if (d / 'data').exists() else []
        for q in L: print(f'data/{q.name}  ({q.stat().st_size / 1024:.0f} kB)\n   {vorm_van(json.loads(lees(q)))[:1500]}')
        if not L: print('Geen aparte databestanden: de cijfers staan in de slides of in script.js.')
        for q in sorted((d / 'beelden').glob('*')) if (d / 'beelden').exists() else []: print('beelden/' + q.name)
        print('script.js:', len(lees(d / 'script.js')) // 1024, 'kB')
    elif a.actie == 'inpakken':
        t = pak_in(w, a.uit); print(f'{a.uit}: {len(t.encode()) / 1e6:.1f} MB. Draai nu: controle, en bekijk op de slides die je aanpaste.')
    elif a.actie == 'controle': sys.exit(1 if controle(a) else 0)
    elif a.actie == 'bekijk': bekijk(a)
    elif a.actie == 'doorloop': doorloop(a)
    elif a.actie == 'stand':
        o = origineel(a)
        for k in json.loads(lees(w / 'volgorde.json')):
            x, y = vingerafdruk(o / 'lessen' / k / 'slides'), vingerafdruk(w / 'lessen' / k / 'slides'); n = sum(x.get(i) != y.get(i) for i in y)
            print(f"{k:5} {json.loads(lees(w / 'lessen' / k / 'les.json'))['titel']:42} {f'{n} van {len(y)} aangepast' if n else '-'}")


if __name__ == '__main__': main()
