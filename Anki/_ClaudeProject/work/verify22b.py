import sys, re, os, html, json, difflib
sys.path.insert(0, os.path.expanduser('~/mnt/Anki/_ClaudeProject/scripts'))
import upd
S = os.path.expanduser('~/mnt/Anki/_ClaudeProject/work/src22/')
def norm(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)); s = s.replace('ﬁ','fi').replace('ﬂ','fl').replace('ﬃ','ffi').replace('ﬀ','ff')
    return ' '.join(re.findall(r'[a-z0-9]+', s.lower()))
corp = {}
for k, f in dict(grabb22='grabb_22.txt', grabb23='grabb_23.txt', janis29='janis_29.txt', janis30='janis_30.txt', janis31='janis_31.txt', mich25='michigan_25.txt', mich26='michigan_26.txt', rev7='review_prs_7.txt', ess10='prs_essentials_10.txt', ise='ise_raw.txt', hoppe='hoppe.txt').items():
    corp[k] = norm(open(S + f).read())
TOK = {'Grabb Ch. 22': 'grabb22', 'Grabb Ch. 23': 'grabb23', 'Janis Ch. 29': 'janis29', 'Janis Ch. 30': 'janis30', 'Janis Ch. 31': 'janis31', 'Michigan Ch. 25': 'mich25', 'Michigan Ch. 26': 'mich26',
       'Review of PRS Ch. 7': 'rev7', 'PRS Essentials Ch. 10': 'ess10', 'ASPS in-service rationale': 'ise', 'Hoppe in-service review': 'hoppe'}
plan = upd.load_plan(22)
gm = json.load(open(os.path.expanduser('~/mnt/Anki/_ClaudeProject/chapters/plans/ch022_guids.json')))
oct4 = set(gm.keys())
items = []
for c in plan.NEW:
    if upd.norm(c['t']) in oct4: continue
    items += [(c['t'][:50], c.get(k, '')) for k in 'mgjna']
for g, d in plan.UPD.items():
    items += [(g, v) for v in d.get('add', {}).values()]
bad = 0; n = 0
for who, f in items:
    for m in re.finditer(r'((?:(?!<br>).)*?)\s*\[(' + '|'.join(map(re.escape, TOK)) + r')\]', f):
        st = m.group(1); st = re.sub(r'^.*?(?:</table>|<img[^>]*>)', '', st)  # drop anything before the statement
        if 'Figure 30.3 caption' in st: st = st.split(':', 1)[1]
        s = norm(st); c = corp[TOK[m.group(2)]]; n += 1
        if s and s not in c:
            sm = difflib.SequenceMatcher(None, s, c, autojunk=False); mm = sm.find_longest_match(0, len(s), 0, len(c))
            w = s.split(); sh = [' '.join(w[i:i+5]) for i in range(max(1, len(w)-4))]
            miss = [x for x in sh if x not in c]
            if len(miss) > 0.1 * len(sh):
                bad += 1; print('MISS', m.group(2), '|', who, '|', round(1-len(miss)/len(sh),2), '| missing:', ' || '.join(miss[:6]))
print('checked', n, 'statements,', bad, 'not found verbatim')
