import re,sys,pathlib
FN=re.compile(r'\[\^[^\]]+\]')
for p in sys.argv[1:]:
    p=pathlib.Path(p); lines=p.read_text().split('\n'); out=[]; i=0; changed=False
    while i<len(lines):
        if lines[i].startswith('>'):
            blk=[]
            while i<len(lines) and lines[i].startswith('>'):
                blk.append(lines[i]); i+=1
            refs=[]
            for l in blk:
                for r in FN.findall(l):
                    if r not in refs: refs.append(r)
            if refs:
                changed=True
                blk=[re.sub(r'\s*\[\^[^\]]+\]','',l) for l in blk]
                out+=blk+['','*Sources:* '+' '.join(refs)]
                if i<len(lines) and lines[i].strip()!='': out.append('')
            else: out+=blk
        else:
            out.append(lines[i]); i+=1
    if changed: p.write_text('\n'.join(out)); print('fixed',p.name)
