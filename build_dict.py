#!/usr/bin/env python3
"""Extract the cs->en dictionary from the apkcube APK into data/cs-en.tsv and data/en-cs.tsv.
APK line format: czech%english{ipa}alt-ipa%english2}alt-ipa%...  (only cs->en is stored)."""
import re, sys, zipfile
from collections import defaultdict
from pathlib import Path

apk = sys.argv[1] if len(sys.argv) > 1 else next(Path(__file__).parent.glob('*.apk'))
fwd, rev = defaultdict(list), defaultdict(list)
with zipfile.ZipFile(apk) as z:
    for name in z.namelist():
        if not re.fullmatch(r'res/[^/]+\.txt', name):
            continue
        for line in z.read(name).decode('utf-8').splitlines():
            cs, *ens = line.split('%')
            cs = cs.strip()
            for en in ens:
                en = re.split(r'[{}]', en, maxsplit=1)[0].strip()  # drop pronunciation
                if cs and en:
                    fwd[cs].append(en)
                    rev[en].append(cs)

def dump(d, path):
    with open(path, 'w', encoding='utf-8') as f:
        for k in sorted(d, key=str.casefold):
            f.write(k + '\t' + '|'.join(dict.fromkeys(d[k])) + '\n')  # dedupe, keep order

out = Path(__file__).parent / 'data'
out.mkdir(exist_ok=True)
dump(fwd, out / 'cs-en.tsv')
dump(rev, out / 'en-cs.tsv')
print(f'cs-en: {len(fwd)} entries, en-cs: {len(rev)} entries')
assert 'účet' in rev['account'] and 'account' in fwd['účet'], 'parse self-check failed'
