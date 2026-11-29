"""PC clean-up 29 Nov 2026 (Homie: "get rid of everything obsolete or no longer needed so that we can free up the space",
"I mean on this computer, not on the T9"). D: only, same-drive renames into D:\\SOTR\\_DELETE_ME_2026-11-29\\, one TSV row
per move (D:\\SOTR\\CLEANUP_2026-11-29_moves.tsv). Nothing deleted; Homie empties the bin. Never touches G: (the T9).

Binned: S5 cannon tests superseded by v10 (v10 uses only probe_v4 + 2022_reference + gen, all KEPT), and the S6 fade-in
staging copies, binned only when every .mov is byte-identical to a file in 01_FINAL_FOR_SHOW or superseded/.
Dry run by default; --go to move.
"""
import hashlib, os, sys, time

M = r'D:\SOTR\SOTR_MEDIA'
BIN = r'D:\SOTR\_DELETE_ME_2026-11-29'
TSV = r'D:\SOTR\CLEANUP_2026-11-29_moves.tsv'
CB = r'04_WORKING_FILES\S5_cannonball'
CANNON_TESTS = ['alpha_v1', 'fallback_v1', 'fallback_v2', 'fallback_v3', 'fallback_v4', 'fallback_v5', 'fallback_v5.log',
                'fallback_v6', 'fallback_v7', 'fallback_v8_pc', 'fallback_v8_pc.log', 'fallback_v8_pc.watch', 'glow_v1',
                'mirror_v1', 'mirror_v2', 'mirror_v2.log', 'probe_v1', 'probe_v2', 'probe_v3', 'rethink_v1', 'review_v1',
                'walls_v1']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 24), b''):
            h.update(b)
    return h.hexdigest()


def size(p):
    if os.path.isfile(p):
        return os.path.getsize(p)
    return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(p) for f in fs)


def s6_fadein_is_duplicate():
    src = os.path.join(M, r'04_WORKING_FILES\S6_fadein_v1')
    movs = [os.path.join(r, f) for r, _, fs in os.walk(src) for f in fs if f.endswith('.mov')]
    pool = {}
    for top in (r'01_FINAL_FOR_SHOW', r'04_WORKING_FILES\superseded'):
        for r, _, fs in os.walk(os.path.join(M, top)):
            for f in fs:
                if f.endswith('.mov') and 'S6_' in f:
                    p = os.path.join(r, f)
                    pool.setdefault(os.path.getsize(p), []).append(p)
    for m in movs:
        h = sha(m)
        twins = [p for p in pool.get(os.path.getsize(m), []) if sha(p) == h]
        print('S6 fade-in', os.path.basename(m), '->', twins[0] if twins else 'NO TWIN')
        if not twins:
            return False
    return bool(movs)


def main():
    go = '--go' in sys.argv
    items = [os.path.join(CB, n) for n in CANNON_TESTS]
    if s6_fadein_is_duplicate():
        items.append(r'04_WORKING_FILES\S6_fadein_v1')
    else:
        print('KEPT S6_fadein_v1 (not every file has a twin)')
    total = 0
    new = not os.path.exists(TSV)
    with open(TSV, 'a', encoding='utf-8') as t:
        if new:
            t.write('time\tbytes\tfrom\tto\n')
        for rel in items:
            src = os.path.join(M, rel)
            if not os.path.exists(src):
                print('MISSING (skip)', rel)
                continue
            dst = os.path.join(BIN, 'SOTR_MEDIA', rel)
            n = size(src)
            total += n
            print(f'{n / 1e9:7.2f} GB  {rel}')
            if go:
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                os.rename(src, dst)
                t.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")}\t{n}\t{src}\t{dst}\n')
    print(f'{"MOVED" if go else "WOULD MOVE"} {total / 1e9:.2f} GB')


if __name__ == '__main__':
    main()
