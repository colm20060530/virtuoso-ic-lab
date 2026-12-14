"""Portable Cadence lab helpers. Python 3.6+, standard library only."""
import argparse
import csv
import json
import math
import re
import shutil
from pathlib import Path

KITS = ('st02','m1815_g2','gpdk045','smic13mmrf_1233','smic18mmrf','tsmc18rf','tsmcN65')


def probe(root):
    """Inspect direct DEFINE entries. Never read models, decks or credentials."""
    result = {}
    for lib in sorted(Path(root).expanduser().glob('project_*/cds.lib')):
        for line in lib.read_text(errors='replace').splitlines():
            parts = line.split(None, 2)
            if len(parts) == 3 and parts[0].upper() == 'DEFINE' and parts[1] in KITS:
                folder = lib.parent / parts[2].strip('"')
                result.setdefault(parts[1], []).append(dict(project=str(lib.parent),
                    directory_exists=folder.is_dir(),
                    cells=sorted(p.parent.name for p in folder.glob('*/symbol'))))
    return dict(kits=result, missing=sorted(set(KITS)-set(result)),
                tools={t:shutil.which(t) for t in ('virtuoso','spectre','ocean','calibre','qrc','assura')})


def ident(value):
    if not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_-]*', value):
        raise ValueError('Use a simple cell, net or library name')
    return value


def inspect_il(lib, cell, view):
    return '''let((cv)
  cv=dbOpenCellViewByType("%s" "%s" "%s" "" "r")
  unless(cv error("Cannot open cellview"))
  foreach(term cv~>terminals printf("PORT %%s %%s\\n" term~>name term~>direction))
  foreach(inst cv~>instances
    printf("INST %%s %%s/%%s %%L\\n" inst~>name inst~>libName inst~>cellName inst~>xy)
    foreach(pin inst~>instTerms
      printf("  %%s -> %%L\\n" pin~>name pin~>net~>name)))
  dbClose(cv)
)''' % tuple(map(ident,(lib,cell,view)))


def ocean(path, pos, neg=None, vin=None):
    if not re.fullmatch(r'/[A-Za-z0-9_. /#()-]+', path):
        raise ValueError('Use a simple absolute PSF directory')
    def data(name):
        return 'getData("{}")'.format(ident(name))
    expr = data(pos)
    if neg:
        expr = '(' + expr + ' - ' + data(neg) + ')'
    if vin:
        expr += ' / ' + data(vin)
    return '''openResults("%s")
selectResult('ac)
g=db20(%s)
lo=drGetElem(drGetWaveformXVec(g) 0)
printf("LOW_DB=%%L BW_HZ=%%L UNITY_HZ=%%L\\n" value(g lo) cross(g value(g lo)-3 1 "falling") cross(g 0 1 "falling"))
exit()''' % (path,expr)


def metrics(rows):
    pts=[(float(r['hz']),float(r['db'])) for r in rows]
    if len(pts)<2 or any(not math.isfinite(f) or f<=0 or not math.isfinite(y) for f,y in pts):
        raise ValueError('Need finite gain and positive frequency samples')
    if any(a[0]>=b[0] for a,b in zip(pts,pts[1:])):
        raise ValueError('Frequencies must strictly increase')
    def crossing(target):
        for (f,y),(g,z) in zip(pts,pts[1:]):
            if y>target>=z:
                return math.exp(math.log(f)+(y-target)/(y-z)*(math.log(g)-math.log(f)))
        return None
    low=pts[0][1]
    return dict(first_db=low,bw_hz=crossing(low-3),unity_hz=crossing(0))


def compare(paths):
    cases=[]
    for path in paths:
        with open(path,encoding='utf-8-sig',newline='') as src:
            cases.append(metrics(csv.DictReader(src)))
    a,b=cases
    return dict(pre=a,post=b,delta_db=b['first_db']-a['first_db'],
                **{k+'_change_pct':100*(b[k]/a[k]-1) if a[k] and b[k] else None
                   for k in ('bw_hz','unity_hz')})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest='cmd')
    p=sub.add_parser('probe')
    p.add_argument('root',nargs='?',default='~')
    p=sub.add_parser('inspect')
    p.add_argument('lib')
    p.add_argument('cell')
    p.add_argument('--view',default='schematic',choices=['schematic','layout','symbol'])
    p=sub.add_parser('ac')
    p.add_argument('psf')
    p.add_argument('out')
    p.add_argument('--minus')
    p.add_argument('--vin')
    sub.add_parser('compare').add_argument('csv',nargs=2)
    a=parser.parse_args()
    if a.cmd=='inspect':
        print(inspect_il(a.lib,a.cell,a.view))
    elif a.cmd=='ac':
        print(ocean(a.psf,a.out,a.minus,a.vin))
    elif a.cmd:
        print(json.dumps(probe(a.root) if a.cmd=='probe' else compare(a.csv),indent=2,allow_nan=False))
    else:
        parser.print_help()


if __name__=='__main__':
    main()
