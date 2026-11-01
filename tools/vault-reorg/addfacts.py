# usage: addfacts.py spec.json ; spec: [{"page":..., "section":"Pearls", "lines":[...], "fn":"greens56", "fntext":"..."}]
import json,sys,re,pathlib
ROOT=pathlib.Path('/home/user/prs/Vault/Medicine/Notes/10 Clinical')
for e in json.load(open(sys.argv[1])):
    p=ROOT/e['page']; s=p.read_text(); L=s.split('\n')
    sec='## '+e['section']
    if sec not in L:
        # create before Related/Attending Preferences
        for anchor in ['## Attending Preferences','## Related']:
            if anchor in L: i=L.index(anchor); L[i:i]=[sec]+[''];break
    i=L.index(sec)+1
    j=i
    while j<len(L) and not L[j].startswith('## '): j+=1
    k=j
    while k>i and L[k-1].strip()=='': k-=1
    L[k:k]=e['lines']
    s='\n'.join(L)
    fl=f"[^{e['fn']}]: {e['fntext']}"
    if f"[^{e['fn']}]:" not in s:
        m=list(re.finditer(r'^\[\^[^\]]+\]:.*$',s,re.M))
        if m: pos=m[-1].end(); s=s[:pos]+'\n'+fl+s[pos:]
        else:
            s=s.rstrip('\n')+'\n\n'+fl+'\n'
    p.write_text(s); print('ok',e['page'],len(e['lines']))
