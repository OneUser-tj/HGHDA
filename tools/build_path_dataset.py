# -*- coding: utf-8 -*-
"""Build a pure path-inference herb-disease dataset (paper TCM-suite style).

H-D positives are derived exclusively by composing
herb-component (H_C) + component-protein (C_P) + protein-disease (P_D)
relations:  (h,d) is positive iff exists c,p with h-c, c-p, p-d.

The source relations and pre-trained embeddings are copied unchanged;
only H_D.txt and negativehdlist.txt are regenerated.

Usage:
    python tools/build_path_dataset.py [source_dir] [target_dir]

Defaults: source_dir=src/dataset  target_dir=src/dataset-path
"""
import os
import sys
import shutil
from collections import defaultdict

AUX_FILES = ['H_C.txt', 'C_P.txt', 'P_D.txt',
             'compound_embedding-64.txt', 'protein_low.txt',
             'all_protein_sequences.txt']


def load_pairs(path):
    pairs = set()
    with open(path, encoding='utf-8') as f:
        for line in f:
            cols = line.strip().split('\t')
            if len(cols) >= 2:
                pairs.add((cols[0], cols[1]))
    return pairs


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'src', 'dataset')
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(root, 'src', 'dataset-path')

    hc = load_pairs(os.path.join(src, 'H_C.txt'))
    cp = load_pairs(os.path.join(src, 'C_P.txt'))
    pd = load_pairs(os.path.join(src, 'P_D.txt'))
    print('source: H_C=%d, C_P=%d, P_D=%d' % (len(hc), len(cp), len(pd)))

    c2p = defaultdict(set)
    p2d = defaultdict(set)
    for c, p in cp:
        c2p[c].add(p)
    for p, d in pd:
        p2d[p].add(d)

    # path closure: h -> c -> p -> d
    closure = set()
    for h, c in hc:
        for p in c2p.get(c, ()):
            for d in p2d.get(p, ()):
                closure.add((h, d))

    herbs = sorted({h for h, _ in hc})
    diseases = sorted({d for _, d in pd})
    universe = len(herbs) * len(diseases)
    print('closure H-D pairs: %d (herbs in closure: %d/%d, diseases: %d/%d)'
          % (len(closure),
             len({h for h, _ in closure}), len(herbs),
             len({d for _, d in closure}), len(diseases)))
    print('universe herbs x diseases: %d, density: %.1f%%'
          % (universe, 100.0 * len(closure) / universe))

    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst)

    with open(os.path.join(dst, 'H_D.txt'), 'w', encoding='utf-8') as f:
        for h, d in sorted(closure):
            f.write('%s\t%s\t1\n' % (h, d))

    for name in AUX_FILES:
        path = os.path.join(src, name)
        if os.path.exists(path):
            shutil.copy2(path, os.path.join(dst, name))

    with open(os.path.join(dst, 'negativehdlist.txt'), 'w', encoding='utf-8') as f:
        for h in herbs:
            for d in diseases:
                if (h, d) not in closure:
                    f.write('%s\t%s\t0\n' % (h, d))

    print('written to %s' % dst)
    print('negative pool: %d' % (universe - len(closure)))


if __name__ == '__main__':
    main()
