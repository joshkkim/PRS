import sys, re, json, sqlite3, zipfile, collections, shutil, os
sys.path.insert(0, 'scripts'); import upd
W = sqlite3.connect('file:work/collection.anki2?mode=ro', uri=True)
shutil.copy(os.path.expanduser('~/mnt/Anki/joshkikm/collection.anki2'), '/tmp/u9.anki2'); shutil.copy(os.path.expanduser('~/mnt/Anki/joshkikm/collection.anki2-wal'), '/tmp/u9.anki2-wal')
U = sqlite3.connect('/tmp/u9.anki2')
st = json.load(open('work/state_ch009.json'))
notes = upd.chapter_notes(W, 9)
noimg = []; dup = []; txt = []; notappend = []; tagrm = []
imgs_all = set()
for g, f, t in notes:
    F = f.split('\x1f'); ims = re.findall(r'<img[^>]*src="([^"]+)"', f); imgs_all |= set(ims)
    if not ims: noimg.append(g)
    c = collections.Counter(ims); d = [k for k, v in c.items() if v > 1]
    if d: dup.append((g, d))
    r = U.execute('select flds, tags from notes where guid=?', (g,)).fetchone()
    if r:
        UF = r[0].split('\x1f')
        if UF[0] != F[0] or UF[1] != F[1] or UF[10] != F[10]: txt.append(g)
        if set(r[1].split()) - set(t.split()): tagrm.append(g)
    if g in st:
        SF = st[g][0].split('\x1f')
        for i in range(2, 10):
            if not F[i].startswith(SF[i]): notappend.append((g, i))
print('chapter notes', len(notes), '| no image', noimg, '| image twice', dup)
print('Text/Extra/ankihub changed vs user copy', txt)
print('tags removed vs user copy', tagrm)
print('resource fields not append-only vs pre-chapter state', notappend[:10], len(notappend))
pkg = zipfile.ZipFile(os.path.expanduser('~/mnt/Anki/Cards/packages/ch009_Management_of_Neuroma_Pain_update.apkg'))
mm = json.loads(pkg.read('media')); inpkg = set(mm.values())
mu = set(os.listdir(os.path.expanduser('~/mnt/Anki/Cards/media_updates')))
new_files = {i for i in imgs_all if i in mu}
print('package media', len(inpkg), '| media_updates files referenced by ch9 notes', len(new_files), '| missing from package', sorted(new_files - inpkg))
print('referenced by name, not in package', sorted(i for i in imgs_all if i not in inpkg))
