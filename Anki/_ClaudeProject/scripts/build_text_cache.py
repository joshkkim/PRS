#!/usr/bin/env python3
"""Build/refresh the page-marked plain-text cache of every textbook PDF.

Output: Texts/_work/<slug>.txt  — pdftotext -layout, each page preceded by a
marker line  <<p.N>>  where N is the 1-based PDF page (what pdftotext -f/-l and
Preview/Acrobat's page box use; NOT the printed folio).

Resumable and time-boxed (device shell calls cap at ~180 s): extracts in
chunks into Texts/_work/.parts/<slug>/, assembles when all chunks exist, and
skips books whose .txt is newer than the PDF. Rerun until it prints ALL DONE.

  python3 build_text_cache.py [--budget 150] [--only slug,slug] [--force slug]
"""
import json, os, subprocess, sys, time, glob, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
TEXTS = os.path.expanduser('~/mnt/Texts')
WORK = os.path.join(TEXTS, '_work')
REG = json.load(open(os.path.join(HERE, 'books.json')))
CHUNK = 250

MAN = os.path.join(WORK, 'cache_manifest.json')
def load_man():
    return json.load(open(MAN)) if os.path.exists(MAN) else {}
def sig(pdf):
    st = os.stat(pdf); return {'pdf_size': st.st_size, 'pdf_mtime': int(st.st_mtime)}
def fresh(slug, b):
    # PDF unchanged since the cache was built (size+mtime signature; clock-skew safe)
    m = load_man().get(slug); out = os.path.join(WORK, slug + '.txt')
    return bool(m) and os.path.exists(out) and all(m.get(k) == v for k, v in sig(os.path.join(TEXTS, b['pdf'])).items())

def pages(pdf):
    out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
    return int([l for l in out.splitlines() if l.startswith('Pages:')][0].split()[1])

def main():
    a = sys.argv[1:]
    budget = float(a[a.index('--budget') + 1]) if '--budget' in a else 150
    only = a[a.index('--only') + 1].split(',') if '--only' in a else None
    force = a[a.index('--force') + 1].split(',') if '--force' in a else []
    t0 = time.time(); pending = []
    for slug, b in REG.items():
        if only and slug not in only: continue
        pdf = os.path.join(TEXTS, b['pdf']); out = os.path.join(WORK, slug + '.txt')
        if slug in force:
            force.remove(slug); shutil.rmtree(os.path.join(WORK, '.parts', slug), ignore_errors=True)
            if os.path.exists(out): os.remove(out)
        if fresh(slug, b):
            continue
        n = pages(pdf); pdir = os.path.join(WORK, '.parts', slug); os.makedirs(pdir, exist_ok=True)
        for s in range(1, n + 1, CHUNK):
            e = min(n, s + CHUNK - 1); part = os.path.join(pdir, f'{s:05d}.txt')
            if os.path.exists(part): continue
            if time.time() - t0 > budget:
                pending.append(slug); break
            tmp = part + '.tmp'
            subprocess.run(['pdftotext', '-layout', '-f', str(s), '-l', str(e), pdf, tmp], check=True, capture_output=True)
            os.replace(tmp, part)
        else:
            # assemble
            with open(out + '.tmp', 'w') as fo:
                p = 0
                for part in sorted(glob.glob(os.path.join(pdir, '*.txt'))):
                    s = int(os.path.basename(part)[:5])
                    chunks = open(part, errors='replace').read().split('\f')
                    if chunks and chunks[-1].strip() == '': chunks = chunks[:-1]
                    for i, c in enumerate(chunks):
                        fo.write(f'<<p.{s + i}>>\n{c.rstrip()}\n')
                    p = s + len(chunks) - 1
            if p != n:
                print(f'WARN {slug}: assembled {p} pages, PDF has {n}')
            os.replace(out + '.tmp', out); shutil.rmtree(pdir)
            man = load_man(); man[slug] = {**sig(pdf), 'pages': n, 'built': time.strftime('%Y-%m-%d')}
            json.dump(man, open(MAN, 'w'), indent=1)
            print(f'built {slug}: {n} pages, {os.path.getsize(out)/1e6:.1f} MB')
            continue
        if time.time() - t0 > budget: break
    left = [s for s, b in REG.items() if (not only or s in only) and not fresh(s, b)]
    print('ALL DONE' if not left else 'PENDING: ' + ', '.join(left), f'({time.time()-t0:.0f}s)')

if __name__ == '__main__': main()
