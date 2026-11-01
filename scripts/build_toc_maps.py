#!/usr/bin/env python3
"""Rebuild every *_toc.json chapter map from the PDFs' own bookmarks.

Each map stays a flat {chapter_key: {...}} dict (backward compatible: `part`
and `title` keep their old meaning) and now also carries
    book   – slug in scripts/books.json → Texts/_work/<book>.txt
    start  – first PDF page of the chapter (pdftotext -f / <<p.N>> marker)
    end    – last PDF page (page before the next chapter/part/back matter)
Chapter numbers come from the book's own bookmarks — never guessed. Where an
old map had a title for a key, the old title is kept unless it was blank or
visibly broken; differences are printed for review.

  python3 build_toc_maps.py            # all books
  python3 build_toc_maps.py greens8    # one book
Then run verify_toc_maps.py (checks every start page against the text cache).
"""
import json, os, re, sys
import pypdf
HERE = os.path.dirname(os.path.abspath(__file__)); PROJ = os.path.dirname(HERE)
TEXTS = os.path.expanduser('~/mnt/Texts')
REG = json.load(open(os.path.join(HERE, 'books.json')))
ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII']
# Chapters the PDF bookmarks omit, located by hand in the text cache (2026-09-28)
OVERRIDES = {
 'optech3': {'P2-73': ('II', 'Surgical Correction of Panfacial Fractures', 2325),
             'P6-24': ('VI', 'Rheumatoid Arthritis of the Hand and Wrist', 4649)},
 'primus':  {'7': ('', 'Appendix I: Muscle Origins and Insertions', 126),
             '8': ('', 'Appendix II: Compartments of the Upper Extremity', 131),
             '9': ('', 'Appendix III: Palmar Spaces of the Hand and Wrist', 134)},
}
# Full titles where the bookmark text is truncated (checked against the chapter opener page)
TITLES = {
 'flaps2': {'7': 'Percutaneous Aponeurotomy and Lipofilling (PALF): A Regenerative Alternative to the Flap',
            '8': 'Lymphedema: Microsurgical Reconstruction'},
 'janis3': {'20': 'Basal Cell Carcinoma, Squamous Cell Carcinoma, and Melanoma',
            '38': 'Principles of Head and Neck Cancer: Staging and Management',
            '122': 'Body Contouring in the Massive-Weight-Loss Patient'},
 'optech3': {'P1-64': 'Treating the Short Nose',
             'P4-24': 'Recipient Vessel Exposure—Internal Mammary and Thoracodorsal'},
}
# PDF pages that are failed web captures ("This service can't be reached") — content missing from the PDF itself
BROKEN_PAGES = {'optech3': [120, 898, 5107, 7609]}
BACK = re.compile(r'^(Index|Confidence is ClinicalKey|Inside Back Cover|Back Cover)\b', re.I)

def outline(slug):
    r = pypdf.PdfReader(os.path.join(TEXTS, REG[slug]['pdf'])); rows = []
    def walk(o, d=0):
        for x in o:
            if isinstance(x, list): walk(x, d + 1)
            else:
                try: p = r.get_destination_page_number(x) + 1
                except Exception: p = None
                rows.append((d, re.sub(r'\s+', ' ', str(x.title).replace('�', ' ')).strip(), p))
    walk(r.outline); return rows, len(r.pages)

def clean(t):
    t = __import__('unicodedata').normalize('NFKC', t)
    t = re.sub(r'\s+', ' ', t).strip(' ,-–')
    t = t.replace('Surger y', 'Surgery').replace('Affi rm', 'Affirm').replace('- ', '-') if 'Toe- to' in t else t.replace('Surger y', 'Surgery').replace('Affi rm', 'Affirm')
    return t

def finish(entries, bounds, npages):
    """entries: list of (key, dict with start). bounds: extra boundary pages (parts, back matter)."""
    starts = sorted(set([e['start'] for _, e in entries] + [b for b in bounds if b]))
    for k, e in entries:
        nxt = [s for s in starts if s > e['start']]
        e['end'] = (nxt[0] - 1) if nxt else npages
    return dict(entries)

def parse(slug):
    rows, n = outline(slug); ent = []; bounds = [p for d, t, p in rows if BACK.match(t)]
    part = ''
    if slug in ('grabb9', 'grabb8'):
        for d, t, p in rows:
            t = t.replace('\u2028', ' ')
            m = re.match(r'^PART ([IVXL]+)', t, re.I)
            if m: part = m.group(1); bounds.append(p); continue
            m = re.match(r'^Chapter (\d+)\.\s*(.*)', t) or (re.match(r'^(\d+)\.\s+(.*)', t) if d == 1 else None)
            if m: ent.append((m.group(1), {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'greens8':
        for d, t, p in rows:
            m = re.match(r'^([IV]+)\s*-\s*(.*)', t)
            if m:
                part = {'IIII': 'III'}.get(m.group(1), m.group(1)); bounds.append(p); continue
            if t.startswith('Replantation and Transplantation'):
                ent.append(('42', {'part': part, 'title': 'Replantation and Transplantation', 'start': p})); continue
            m = re.match(r'^(\d+)\s*-\s*(.*)', t)
            if m and d <= 1: ent.append((m.group(1), {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'janis3':
        for d, t, p in rows:
            m = re.match(r'^PART ([IVX]+)', t)
            if m: part = m.group(1); bounds.append(p); continue
            m = re.match(r'^(\d+)\.?\s+(.*)', t)
            if m and d == 1: ent.append((m.group(1), {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug.startswith('neligan5_'):
        v = slug[-1]; vols = {'1': 'Principles', '2': 'Aesthetic', '3': 'Craniofacial, Head and Neck Surgery and Pediatric Surgery',
                              '4': 'Lower Extremity, Trunk and Burns', '5': 'Breast', '6': 'Hand and Upper Extremity'}
        seen = {}
        for i, (d, t, p) in enumerate(rows):
            if d > 1: continue
            m = re.match(r'^(\d+)(?:[-.](\d+))?(?:\s+(.*))?$', t)
            if not m: continue
            key = f'V{v}-{m.group(1)}' + (f'.{m.group(2)}' if m.group(2) else '')
            title = (m.group(3) or '').strip()
            if not title and i + 1 < len(rows) and rows[i + 1][0] > d:
                title = re.sub(r'^[\d.\-\s]+', '', rows[i + 1][1])
            if key in seen:
                if title and not seen[key]['title']: seen[key]['title'] = clean(title)
                if p and (seen[key]['start'] is None or p < seen[key]['start']): seen[key]['start'] = p
                continue
            seen[key] = {'part': 'Vol ' + v + ' – ' + vols[v], 'title': clean(title), 'start': p}
            ent.append((key, seen[key]))
        # a chapter split into sub-chapters (8 → 8.1…8.6) keeps its parent row; its end is set by the first sub-chapter
    elif slug == 'flaps2':
        section = ''
        for d, t, p in rows:
            if d == 0:
                m = re.match(r'^(\d)\s+(.*)', t)
                if m: part = m.group(1) + ' ' + m.group(2); bounds.append(p); section = ''
                continue
            m = re.match(r'^([A-G]) (.*)', t)
            if m and d == 1: section = m.group(1) + ' ' + m.group(2); continue
            m = re.match(r'^(\d+)\s+(.*)', t)
            if m and d in (1, 2) and int(m.group(1)) <= 80:
                e = {'part': part, 'title': clean(m.group(2)), 'start': p}
                if section: e['section'] = section
                ent.append((m.group(1), e))
    elif slug == 'optech3':
        pn = 0
        for d, t, p in rows:
            m = re.match(r'^PART (\d+)\s*(.*)', t)
            if m: pn = int(m.group(1)); part = ROMAN[pn]; bounds.append(p); continue
            if t.startswith('Volume '): bounds.append(p); continue
            m = re.match(r'^(\d+)\s+(.*)', t)
            if m and pn: ent.append((f'P{pn}-{int(m.group(1)):02d}', {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'michigan2':
        old = json.load(open(os.path.join(PROJ, REG[slug]['toc'])))
        norm = lambda s: re.sub(r'[^a-z]', '', s.lower())
        byt = {norm(v['title']): k for k, v in old.items()}
        for d, t, p in rows:
            k = byt.get(norm(t))
            if k: ent.append((k, {'part': old[k]['part'], 'title': old[k]['title'], 'start': p}))
    elif slug == 'dallas4':
        for d, t, p in rows:
            m = re.match(r'^Part ([IVX]+)', t)
            if m: part = m.group(1); bounds.append(p); continue
            m = re.match(r'^(\d+)\s+(.*)', t)
            if m and d == 1: ent.append((m.group(1), {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'ellis3':
        sec = 0
        for i, (d, t, p) in enumerate(rows):
            m = re.match(r'^Section (\d+)', t)
            if m and d == 0: sec = int(m.group(1)); bounds.append(p); continue
            m = re.match(r'^Chapter (\d+)', t)
            if m and d == 0:
                title = rows[i + 1][1] if i + 1 < len(rows) and rows[i + 1][0] == 1 else ''
                ent.append((m.group(1), {'part': ROMAN[sec], 'title': clean(title), 'start': p}))
    elif slug == 'primus':
        for d, t, p in rows:
            m = re.match(r'^(\d)\s*([A-Z].*)', t)
            if m and d == 0: ent.append((m.group(1), {'part': '', 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'prs_essentials':
        for d, t, p in rows:
            m = re.match(r'^Chapter (\d+) - (.*)', t)
            if m: ent.append((m.group(1), {'part': '', 'title': clean(m.group(2)), 'start': p}))
    elif slug == 'review_prs':
        for d, t, p in rows:
            m = re.match(r'^SECTION (\d+)', t)
            if m: part = ROMAN[int(m.group(1))]; bounds.append(p); continue
            m = re.match(r'^(\d+)\s+(.*)', t)
            if m and d <= 1: ent.append((m.group(1), {'part': part, 'title': clean(m.group(2)), 'start': p}))
    elif slug in ('netter7', 'netter8'):
        for d, t, p in rows:
            m = re.match(r'^(\d+)\s*-?\s*([A-Za-z].*)', t)
            if m and d == 0: part = m.group(1) + ' ' + m.group(2).title(); bounds.append(p); continue
            m = re.match(r'^Plate (BP )?(\d+)\s+(.*)', t)
            if m: ent.append((('BP' if m.group(1) else '') + m.group(2), {'part': part, 'title': clean(m.group(3)), 'start': p}))
        if not ent:   # 8e bookmarks regions only → map regions
            for d, t, p in rows:
                m = re.match(r'^(\d+)\s*-?\s*([A-Za-z].*)', t)
                if m and d == 0: ent.append(('R' + m.group(1), {'part': m.group(1), 'title': m.group(2).title(), 'start': p}))
            bounds = [p for d, t, p in rows if BACK.match(t)]
    else:
        return None
    # recover chapters the bookmarks skip: match an old-map title against the
    # remaining bookmarks, else search the text cache between the neighbours
    old = json.load(open(os.path.join(PROJ, REG[slug]['toc']))) if os.path.exists(os.path.join(PROJ, REG[slug]['toc'])) else {}
    have = {k for k, _ in ent}; norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    txt = None
    for k, o in old.items():
        if k in have or not o.get('title') or o.get('book', slug) != slug: continue
        nt = norm(o['title'].lstrip('-'))[:25]
        hit = [p for d, t, p in rows if p and norm(t).endswith(nt) or (p and nt and norm(t).find(nt) >= 0)]
        if not hit:
            if txt is None:
                txt = open(os.path.join(TEXTS, '_work', slug + '.txt'), errors='replace').read().split('\n<<p.')
            ks = sorted(have | {k}, key=lambda x: [int(y) if y.isdigit() else y for y in re.split(r'(\d+)', x)])
            i = ks.index(k); lo = dict(ent)[ks[i-1]]['start'] if i else 1; hi = dict(ent)[ks[i+1]]['start'] if i + 1 < len(ks) else n
            for pg in range(lo, hi + 1):
                if pg < len(txt) and nt and nt in norm(txt[pg - 1 if pg > 1 else 0])[:3000]:
                    hit = [pg]; break
        if hit:
            ent.append((k, {'part': o.get('part', ''), 'title': o['title'].lstrip('-'), 'start': hit[0], 'recovered': True}))
            print(f'  {slug} {k}: recovered at p.{hit[0]} ({o["title"][:50]})')
    for k, (pt, ti, pg) in OVERRIDES.get(slug, {}).items():
        ent = [x for x in ent if x[0] != k] + [(k, {'part': pt, 'title': ti, 'start': pg})]
    for k, e in ent:
        e['book'] = slug
        if k in TITLES.get(slug, {}): e['title'] = TITLES[slug][k]
    return finish([(k, e) for k, e in ent if e['start']], bounds, n)

def main():
    only = sys.argv[1:]; outs = {}
    for slug, b in REG.items():
        if not b.get('toc') or (only and slug not in only): continue
        m = parse(slug)
        if m is None: continue
        outs.setdefault(b['toc'], {}).update(m)
    for fn, m in outs.items():
        path = os.path.join(PROJ, fn); old = json.load(open(path)) if os.path.exists(path) else {}
        for k, e in m.items():
            o = old.get(k)
            if o and o.get('title') and not o['title'].startswith('-'):
                if re.sub(r'\W', '', o['title'].lower()) != re.sub(r'\W', '', e['title'].lower()):
                    print(f'  {fn} {k}: title old="{o["title"]}" new="{e["title"]}"')
                if len(o['title']) > len(e['title']) and k not in TITLES.get(e['book'], {}):
                    e['title'] = o['title']
                if o.get('part') and o['part'] != e['part'] and not fn.startswith('neligan'):
                    print(f'  {fn} {k}: part old={o["part"]} new={e["part"]}')
        missing = [k for k in old if k not in m]
        for k in missing: m[k] = {**old[k], 'start': None, 'end': None}   # never drop an old key
        added = [k for k in m if k not in old]
        print(f'{fn}: {len(m)} entries (old {len(old)}); added {len(added)}{" "+",".join(added[:40]) if added and len(added)<=40 else ""}; missing from new {missing}')
        def sk(k):
            return [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', k)]
        for k, e in m.items():
            bp = [p for p in BROKEN_PAGES.get(e.get('book'), []) if e.get('start') and e['start'] <= p <= e['end']]
            if bp: e['missing_pages'] = bp
            else: e.pop('missing_pages', None)
        json.dump({k: m[k] for k in sorted(m, key=sk)}, open(path, 'w'), indent=1, ensure_ascii=False)

if __name__ == '__main__': main()
