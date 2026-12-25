"""Reproduce saved analyses into new verification directories without changing historical files."""
import contextlib, io, json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for folder in ('sampling-design','block-intervals'):
    path=root/folder/'analyze.py'
    code=path.read_text()
    if folder=='sampling-design':
        code=code.replace("root/'sampling-design'/('pilot' if args.pilot else 'full')", "root/'verification'/'recomputed_sampling'")
    else:
        code=code.replace("Path(__file__).resolve().parent / ('pilot' if args.pilot else 'full')", "root/'verification'/'recomputed_intervals'")
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code,str(path),'exec'),{'__file__':str(path),'__name__':'__main__'})
    dest='recomputed_sampling' if folder=='sampling-design' else 'recomputed_intervals'
    old=json.loads((root/folder/'full/summary.json').read_text())
    new=json.loads((root/'verification'/dest/'summary.json').read_text())
    def strip(x):
        if isinstance(x,dict): return {k:strip(v) for k,v in x.items() if k not in ('seconds','peak_rss_mib')}
        if isinstance(x,list): return list(map(strip,x))
        return x
    assert strip(old)==strip(new),folder
    print(folder+': all summary fields reproduce exactly (excluding runtime and peak memory).')
