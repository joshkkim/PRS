#!/usr/bin/env python3
"""Record a remediation pass in CHAPTER_STATUS.json:  status_remediation.py <key> <chNNN> [title]"""
import json,sys,datetime,os
P='_ClaudeProject/chapters/CHAPTER_STATUS.json'
key,ch=sys.argv[1],sys.argv[2]; title=sys.argv[3] if len(sys.argv)>3 else None
d=json.load(open(P))
log=[json.loads(l) for l in open(f'_ClaudeProject/audit/{ch}_log.jsonl',encoding='utf-8')]
c={a:sum(1 for l in log if l['action']==a) for a in ('edit','normalize','keep','suspend')}
figs=sum(1 for l in log if 'diff' in l and any(k in l['diff'] for k in ('Michigan Manual','Grabbs and Smith','Janis Essentials')) and 'fig' in l['reason'].lower())
entry=d['chapters'].setdefault(key,{'title':title or key,'status':'COMPLETE'})
entry['remediation']={'date':str(datetime.date.today()),'rubric':'_ClaudeProject/audit/01_rubric_proposal.md','notes_audited':len(log),
  'edited':c['edit'],'normalized':c['normalize'],'unchanged':c['keep'],'suspended_proposed_delete':c['suspend'],
  'files':{'plan':f'_ClaudeProject/audit/{ch}_edits.py','tsv':f'_ClaudeProject/audit/{ch}_remediation.tsv','suspend':f'_ClaudeProject/audit/{ch}_suspend.txt','log':f'_ClaudeProject/audit/{ch}_log.jsonl','review':f'_ClaudeProject/audit/{ch}_before_after.md'}}
entry['last_updated']=str(datetime.date.today())
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); print(key,entry['remediation'])
