#!/usr/bin/env python3
"""Phase 2: move/rename notes, rewrite links, normalize frontmatter. Run from vault root."""
import os, re, json, subprocess, sys, shutil
import yaml

V = os.getcwd()
S = os.path.dirname(os.path.abspath(__file__))
CM = json.load(open(os.path.join(S, 'clinical_map.json')))
DRY = '--dry' in sys.argv
GS = 'Notes/(3) Textbooks/Grabb and Smith/'
REG_SLUG = {'Hand': 'hand', 'Craniofacial': 'craniofacial', 'General': 'general', 'Head & Neck': 'head-neck',
            'Skin': 'skin', 'Trunk': 'trunk', 'Breast': 'breast', 'Lower Extremity': 'lower-extremity',
            'Aesthetic': 'aesthetic'}
CH_TAG = {1: 'periop', 2: 'wound', 3: 'scar', 5: 'microsurgery', 6: 'graft', 8: 'nerve', 10: 'expansion',
          11: 'anesthesia', 13: 'bedside', 17: 'skin/lesion', 18: 'burn', 22: 'cmf/cleft', 24: 'skin/lesion',
          25: 'skin/vascular-anomaly', 26: 'cmf/cranio', 31: 'ear', 32: 'cmf/cleft', 35: 'cmf/trauma',
          37: 'head-neck/scalp', 41: 'head-neck/facial-paralysis', 42: 'head-neck/recon', 43: 'head-neck/recon',
          49: 'aesthetic/fat', 51: 'aesthetic/eyelid', 55: 'aesthetic/nose', 62: 'breast/aesthetic',
          63: 'breast/aesthetic', 65: 'breast/recon', 66: 'breast/recon', 68: 'breast/recon', 75: 'body',
          79: 'hand/fracture', 80: 'hand/infection', 81: 'hand/soft-tissue', 82: 'hand/nerve', 86: 'hand/fracture',
          88: 'hand/fracture', 90: 'hand/tendon', 91: 'hand/tendon', 94: 'hand/wrist', 98: 'hand/dupuytren',
          100: 'hand/vascular', 102: 'hand/trauma', 105: 'hand/arthritis', 106: 'hand/arthritis', 107: 'hand/bone',
          108: 'trunk/chest', 109: 'trunk/abdomen', 110: 'lower-extremity', 111: 'trunk/perineum', 113: 'wound/pressure'}
SORT_CH = {'Cleft Lip': 22, 'Cleft Lip Repair': 22, 'Dermoid Cyst': 24, 'Dermoid Cyst Excision': 24}
ATTENDINGS = {'Hoppe': 'Hoppe', 'Humphries': 'Humphries', 'Mc': 'McIntyre', 'McIntyre': 'McIntyre', 'Davis': 'Davis',
              'Lewis': 'Lewis', 'Lentskevich': 'Lentskevich', 'Arnold': 'Arnold', 'Walker': 'Walker'}
RESEARCH_FIELDS = ['Title', 'Authors', 'Month', 'Year', 'Publisher', 'Event', 'Location', 'Type', 'Status', 'Group',
                   'DOI', 'PMID', 'PMCID', 'Volume', 'Issue', 'Issue Number', 'Pages', 'Project', 'Date Created',
                   'Date Modified', 'Created', 'page_type', 'setting']

moves = []      # (old, new)
renames = {}    # old basename -> new basename (notes only)


def add(old, new):
    moves.append((old, new))
    if old.endswith('.md'):
        ob, nb = os.path.basename(old)[:-3], os.path.basename(new)[:-3]
        if ob != nb:
            renames[ob] = nb


ARCH = 'Notes/_Archive/'
for dp, dn, fn in os.walk('Notes'):
    dn[:] = [d for d in dn if not d.startswith('.')]
    for f in fn:
        p = os.path.join(dp, f)
        if f == '.DS_Store':
            continue
        name = f[:-3] if f.endswith('.md') else None
        if f.endswith('.md') and name in CM:
            m = CM[name]
            if m is None:
                add(p, ARCH + 'Duplicates/' + f)
            else:
                add(p, f"Notes/10 Clinical/{m['region']}/{m['title']} ({m['suffix']}).md")
            continue
        if '/space/' in p + '/' and os.path.basename(dp) == 'space' or os.path.basename(dp) == 'space':
            add(p, ARCH + 'Make.md Spaces/' + p[len('Notes/'):])
            continue
        if p.startswith('Notes/(0) Sort/'):
            if f == 'CuTS Therapy M1.md':
                add(p, 'Notes/20 Research/Projects/Hammert/' + f)
            elif f.endswith('.pdf'):
                add(p, 'Notes/90 System/Attachments/' + f)
            else:
                add(p, ARCH + 'Folder Notes/' + f)
        elif p == 'Notes/(1) Research/!Database.base':
            add(p, 'Notes/80 Dashboards/Research Products.base')
        elif p.startswith('Notes/(2) Repository/Notes/Attachments/'):
            add(p, 'Notes/90 System/Attachments/' + f)
        elif p.startswith('Notes/(2) Repository/Notes/Career/'):
            add(p, 'Notes/40 Career/' + f)
        elif p.startswith('Notes/(2) Repository/Notes/Miscellaneous/'):
            add(p, 'Notes/30 Admin/' + f)
        elif p.startswith('Notes/(2) Repository/Notes/Templates/'):
            add(p, 'Notes/90 System/Templates/' + f)
        elif p.startswith('Notes/(2) Repository/Notes/Research/_Inbox/'):
            if f == 'Washington University Administrative.md':
                add(p, 'Notes/30 Admin/' + f)
            elif f in ('(1) Textbooks.md', 'Notion.md', 'Notes Based Data Pull.md'):
                add(p, ARCH + 'Empty Notes/' + f)
            else:
                add(p, 'Notes/20 Research/Projects/_Inbox/' + f)
        elif p.startswith('Notes/(2) Repository/Notes/Research/'):
            add(p, 'Notes/20 Research/Projects/' + p[len('Notes/(2) Repository/Notes/Research/'):])
        elif p.startswith('Notes/(4) Administrative/'):
            add(p, 'Notes/30 Admin/' + f)
        elif f.endswith('.md'):   # folder notes: Notes.md, (1) Research.md, (2) Repository.md, (3) Textbooks.md, ...
            add(p, ARCH + 'Folder Notes/' + p[len('Notes/'):].replace('/', ' » '))
        else:
            add(p, ARCH + 'Misc/' + p[len('Notes/'):])
add('Tags/Tags.md', ARCH + 'Folder Notes/Tags.md')

# ---------- sanity ----------
news = [n for _, n in moves]
dupes = {n for n in news if news.count(n) > 1}
assert not dupes, dupes
if DRY:
    for o, n in moves:
        if 'Research/Projects' not in n and 'Attachments' not in n:
            print(f'{o}  ->  {n}')
    print(len(moves), 'moves;', len(renames), 'renames')
    sys.exit()

# ---------- frontmatter helpers ----------
def split_fm(t):
    m = re.match(r'^---\n(.*?)\n---\n?', t, re.S)
    if not m:
        return {}, t
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        fm = None
    return fm, t[m.end():]


def empty(v):
    return v is None or (isinstance(v, str) and v.strip() in ('', '\n')) or v == []


def dstr(v):
    if empty(v):
        return None
    s = str(v).strip().strip('"')
    m = re.match(r'(\d{4}-\d{2}-\d{2})', s)
    return m.group(1) if m else None


def dump_fm(d):
    class D(yaml.SafeDumper):
        pass
    D.add_representer(str, lambda dm, s: dm.represent_scalar('tag:yaml.org,2002:str', s))
    return '---\n' + yaml.dump(d, Dumper=D, sort_keys=False, allow_unicode=True, width=1000) + '---\n'


def section(body, name):
    m = re.search(r'^## ' + re.escape(name) + r'\s*$', body, re.M)
    if not m:
        return ''
    n = re.search(r'^## ', body[m.end():], re.M)
    return body[m.end(): m.end() + n.start() if n else len(body)]


created_log = {}


def clinical_fm(old_name, old_path, fm, body):
    m = CM[old_name]
    ch = SORT_CH.get(old_name)
    mm = re.search(r'\((\d{3})\)', old_path)
    if mm:
        ch = int(mm.group(1))
    aliases = [a for a in (fm.get('aliases') or []) if a]
    for a in (old_name, m['title']):
        if a not in aliases:
            aliases.insert(0, a)
    ad = section(body, 'Attending Deviations') + section(body, 'OR Setup') + section(body, 'Bedside Setup')
    atts = sorted({ATTENDINGS[x] for x in re.findall(r'Dr\.? ?(Mc(?:Intyre)?|[A-Z][a-z]+)', ad) if x in ATTENDINGS})
    setting = {'operative': 'or', 'bedside': 'bedside', 'both': 'both'}.get(str(fm.get('setting', '')).strip(), None)
    new = {'type': m['type'], 'region': REG_SLUG[m['region']], 'status': 'draft'}
    if m['type'] in ('procedure', 'consult') and setting:
        new['setting'] = setting
    if m['type'] == 'procedure' and old_name in ('Central Venous Catheter', 'Line Removal', 'Corticosteroid Injection',
                                                   'Nerve Blocks and Local Anesthesia', 'Splinting', 'Wound Vacuum',
                                                   'Nasal Fracture Fixation'):
        new['setting'] = 'bedside'
    new['created'] = dstr(fm.get('Date Created')) or dstr(fm.get('Created'))
    new['updated'] = dstr(fm.get('Date Modified')) or new['created']
    new['aliases'] = list(dict.fromkeys(aliases))
    new['source'] = [f'Grabb {ch}'] if ch else []
    new['attendings'] = atts
    tags = [CH_TAG[ch]] if ch in CH_TAG else []
    for t in fm.get('tags') or []:
        t = str(t)
        if t.startswith('Clinical/Subspecialty/'):
            continue
        if not t.startswith('Clinical'):
            tags.append(t)
    new['tags'] = tags
    return new


def generic_fm(fm, ntype):
    new = {'type': ntype, 'status': 'complete' if ntype in ('admin', 'career') else 'draft',
           'created': dstr(fm.get('Date Created')) or dstr(fm.get('Created')),
           'updated': dstr(fm.get('Date Modified')) or dstr(fm.get('Date Created')) or dstr(fm.get('Created'))}
    for k, v in fm.items():
        if k in RESEARCH_FIELDS or k in new:
            continue
        if k == 'sticker':
            continue
        new[k] = v
    return new


def research_fm(fm):
    new = {}
    c = dstr(fm.get('Created')) or dstr(fm.get('Date Created'))
    for k, v in fm.items():
        if k in ('Created', 'Date Created'):
            continue
        new[k] = v
    new['created'] = c
    return new


# ---------- link rewriting ----------
LINK = re.compile(r'(!?)\[\[([^\]\|#\n]+?)(#[^\]\|\n]*)?(\|[^\]\n]*)?\]\]')
EXTRA = {'Tissue Expander Removal / Exchange': 'Tissue Expander Exchange (Procedure)',
         'Craniomaxillofacial Fracture ORIF': 'Facial Fracture ORIF (Procedure)',
         'ORIF Hand Fractures': 'Metacarpal Fracture Fixation (Procedure)'}


def relink(t):
    def r(m):
        bang, tgt, anc, al = m.group(1), m.group(2), m.group(3) or '', m.group(4)
        base = os.path.basename(tgt.strip())
        if base.endswith('.md'):
            base = base[:-3]
        new = renames.get(base) or EXTRA.get(base)
        if not new:
            return m.group(0)
        if bang:
            return f'![[{new}{anc}{al or ""}]]'
        disp = al if al else '|' + (base if not anc else base)
        return f'[[{new}{anc}{disp}]]'
    return LINK.sub(r, t)


# ---------- execute ----------
rev = {}
for old, new in moves:
    os.makedirs(os.path.dirname(new), exist_ok=True)
    r = subprocess.run(['git', 'mv', '-k', old, new], capture_output=True, text=True)
    if not os.path.exists(new):
        shutil.move(old, new)
    rev[new] = old

with open(os.path.join(S, 'moves.json'), 'w') as fh:
    json.dump(moves, fh, indent=0)

for dp, dn, fn in os.walk('Notes'):
    for f in fn:
        if not f.endswith('.md'):
            continue
        p = os.path.join(dp, f)
        t = open(p, encoding='utf-8').read()
        fm, body = split_fm(t)
        old = rev.get(p, p)
        oldname = os.path.basename(old)[:-3]
        if fm is None:
            print('YAML ERROR, frontmatter untouched:', p)
            nt = relink(t)
        else:
            if p.startswith('Notes/10 Clinical/'):
                nfm = clinical_fm(oldname, old, fm, body)
            elif p.startswith('Notes/20 Research/'):
                nfm = research_fm(fm)
            elif p.startswith('Notes/30 Admin/'):
                nfm = generic_fm(fm, 'admin')
            elif p.startswith('Notes/40 Career/'):
                nfm = generic_fm(fm, 'career')
            elif p.startswith('Notes/90 System/Templates/'):
                nfm = fm   # rewritten in phase 3/5
            else:
                nfm = fm
            created_log[p] = nfm.get('created') if isinstance(nfm, dict) else None
            nt = (dump_fm(nfm) if nfm else '') + relink(body)
        if nt != t:
            open(p, 'w', encoding='utf-8').write(nt)

# outside Notes: nothing else links. Save rename map for the Mac created-date script.
os.makedirs('Notes/90 System', exist_ok=True)
json.dump({'moves': moves, 'renames': renames}, open('Notes/90 System/rename-map.json', 'w'), indent=1, ensure_ascii=False)
missing = [p for p, c in created_log.items() if not c]
print('moves', len(moves), 'renames', len(renames), 'notes missing created', len(missing))
