"""All the icons drawn for the conversation pictures so far, in one place: from art_kit import *  (N navy, T teal, A amber, C coral,
P paper; path, rect, circle, group(body, x, y, scale), wrap(body) = the finished 512x512 card). `icons()` lists them with their source."""
import importlib, inspect, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_home_weekend_context_cues import *  # noqa: F401,F403
from build_home_weekend_context_cues import N, T, A, C, P  # noqa: F401
_from = {}
for _m in ['build_home_weekend_context_cues'] + [p.stem for p in sorted(Path(__file__).resolve().parents[1].glob('build_cv*_art.py'))] + [f'build_es_b{k}_art' for k in (1, 2, 3, 4, 5)]:
    try: _mod = importlib.import_module(_m)
    except Exception: continue
    for _n, _f in inspect.getmembers(_mod, inspect.isfunction):
        if _n in ('main', 'render', 'assets', 'sync_playwright', 'bind') or _n.startswith('_') or _f.__module__ != _m: continue
        globals()[_n] = _f; _from[_n] = (_m, str(inspect.signature(_f)))
def icons(): return dict(sorted(_from.items()))
if __name__ == '__main__':
    for k, (m, s) in icons().items(): print(k + s, ' ', m)
