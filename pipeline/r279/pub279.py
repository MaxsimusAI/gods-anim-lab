# pub279.py [--bump] [clip ...]: publish the hero sheets of task 279 on the stand (the by-hand steps of TOOLS.md, Windows).
# Sheets + metrics from the cutting workspace C:/twkl/kl/work (cut279.py) -> assets/sheets + pipeline/work/metrics_pub.json;
# per-clip corrections by eye (release frame, wf) from pipeline/r279/byeye.json; notes for Maxim (Russian) from notes279.json;
# kling_done / status_overrides entries; manifest, status map, size check; --bump raises kling_done.ver and ?v= in index.html.
# Commit and push are done by hand after a look at the stand.
import json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.dirname(os.path.dirname(HERE)); W = os.path.join(LAB, 'pipeline', 'work')
K = 'C:/twkl/kl/work'
args = [a for a in sys.argv[1:] if not a.startswith('--')]; bump = '--bump' in sys.argv
HEROES = list(json.load(open(os.path.join(W, 'heroes_279.json'), encoding='utf-8')))
A = json.load(open(os.path.join(K, 'adapted_all_metrics.json'), encoding='utf-8'))
clips = args or sorted(c for c in A if c.split('_')[0] in HEROES)
BYEYE = {k: v for k, v in json.load(open(os.path.join(HERE, 'byeye.json'), encoding='utf-8')).items() if not k.startswith('_')} if os.path.exists(os.path.join(HERE, 'byeye.json')) else {}
NOTES = json.load(open(os.path.join(HERE, 'notes279.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'notes279.json')) else {}
jl = lambda p: json.load(open(p, encoding='utf-8'))
def jd(o, p, ind=1): open(p, 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, indent=ind) + '\n')
MP = jl(os.path.join(W, 'metrics_pub.json'))
for c in clips:
    m = dict(A[c]); slug = c.replace('_', '-')
    for t in ('mob', 'lite'):
        shutil.copy(f'{K}/sheets/{slug}-{t}.webp', os.path.join(LAB, 'assets', 'sheets', f'{slug}-{t}.webp'))
    e = BYEYE.get(c)
    if e:   # release frame and effect origin read by eye on the sheet (TOOLS.md: never trust the automatic point)
        m['impact'] = int(e['f']); m['rel'] = round(int(e['f']) / 24.0, 3); m['wf'] = [round(e['wf'][0], 3), round(e['wf'][1], 3)]
        fg = m['fig']; h, w = m['mob']['h'], m['mob']['w']; bh = max(24.0, (fg['foot'] - fg['top']) * h)
        m['wpt'] = [round((m['wf'][0] - fg['ax']) * w / bh, 3), round((m['wf'][1] - fg['foot']) * h / bh, 3)]
        m['byEye'] = True
    MP[c] = m
jd(MP, os.path.join(W, 'metrics_pub.json'))
KD = jl(os.path.join(W, 'kling_done.json'))
idx = open(os.path.join(LAB, 'index.html'), encoding='utf-8').read()
cur_v = max(int(x) for x in re.findall(r'\?v=(\d+)', idx))
if bump:
    KD['ver'] = max(KD['ver'], cur_v) + 1
for h in sorted({c.split('_')[0] for c in clips} | {h for h in HEROES if h in KD['gods']}):
    g = KD['gods'].setdefault(h, {})
    g['date'] = '06-07.12.2026 (задача 279, новый герой, только БТ)'
    g['notes'] = {sl: NOTES.get(f'{h}_bt_{sl}', '') for sl in ('idle', 'atk', 'sup', 'hyp')}
    g['todo'] = g.get('todo') or {}
    g['balance'] = 'Умения и баланс героя делает игра (задача 279); на стенде упрощённая копия умений только для боя.'
jd(KD, os.path.join(W, 'kling_done.json'))
SO = jl(os.path.join(W, 'status_overrides.json'))
for c in clips: SO[c] = 'new'
jd(SO, os.path.join(W, 'status_overrides.json'), 0)
env = dict(os.environ, KL_HERE=W, KL_REPO=LAB)
subprocess.run([sys.executable, os.path.join(LAB, 'pipeline', 'tools', 'build_full_manifest.py')], env=env, check=True)
subprocess.run([sys.executable, os.path.join(LAB, 'pipeline', 'tools', 'build_status.py')], env=env, check=True)
src = open(os.path.join(LAB, 'pipeline', 'b3', 'sizecheck.py'), encoding='utf-8').read().replace("'/home/claude/kl/work'", repr(W))
r = subprocess.run([sys.executable, '-c', src, LAB], capture_output=True, text=True, env=dict(os.environ, PYTHONUTF8='1')); print(r.stdout.strip()[-400:])
if r.returncode: sys.exit('sizecheck failed')
if bump:
    nv = KD['ver']; idx = re.sub(r'\?v=\d+', f'?v={nv}', idx); open(os.path.join(LAB, 'index.html'), 'w', encoding='utf-8', newline='').write(idx)
    print('stand version', nv)
print(len(clips), 'clips published locally')
