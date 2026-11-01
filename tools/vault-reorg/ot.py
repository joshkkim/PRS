import sys,re
sys.path.insert(0,'/tmp/claude-0/-home-user-prs/8b6fa70c-d6db-58f3-a86f-a6df25b92864/scratchpad')
from cand import body
book,ch=sys.argv[1],sys.argv[2]; start=sys.argv[3] if len(sys.argv)>3 else 'SURGICAL MANAGEMENT'; n=int(sys.argv[4]) if len(sys.argv)>4 else 9000
t=body(book,ch)
t=re.sub(r'\(c\) 20\d\d Wolters Kluwer\.?|All Rights Reserved\.?|TECH FIG \d+[A-Z]?\s*•?','',t)
i=t.find(start); i=0 if i<0 else i
print(t[i:i+n])
