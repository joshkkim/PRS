# Remediation plan — Grabb ch026 Craniosynostosis: 1 July-6 note + 22 fontanelle/craniometric notes added 2026-07-22.
# The 22 later notes carry NO source text in any resource field, so they cannot be checked against Grabb ch26 or
# Janis ch26; per the ground rule they are tagged Needs.Review rather than rewritten from memory. Only mechanical
# fixes (ranges, tildes, en dashes, Extra narration) are applied to them.
NR='!!PSU::Needs.Review'
NF='!!PSU::Needs.Figure::Craniofacial'
R='no source text in any field; unverifiable against Grabb/Janis ch26'
def U(reason='',**kw):
    d=dict(action='edit',reason=(reason+'; ' if reason else '')+'F1 '+R,tags_add=[NR]+kw.pop('nf',[])); d.update(kw); return d
E={
'j6/V67WYEn':dict(action='edit',reason='B4 second cloze guessable; Extra image kept',text='{{c1::Hypertelorism}} is an abnormally increased distance between two organs or bodily parts, usually the eyes.'),
'4LD0E9hsHa':U('C2 "Common trap" narration in Extra',extra='gaps between sutures, not future sutures<br>bregma, lambda, pterion, asterion',nf=[NF]),
'gzqpfakwXC':U(nf=[NF]),'kCA2u03v0q':U(nf=[NF]),'rEh2daTU8h':U('C1 Extra',extra='paired',nf=[NF]),'aM9gbIRvwd':U('C1 Extra',extra='paired',nf=[NF]),
'JEC/OYZZ1q':U(nf=[NF]),'tl//71j+sj':U(nf=[NF]),
'oDr0csZkXe':U('C2 narration in Extra',extra='greater wing of sphenoid makes it a confluence',nf=[NF]),
'oQft9gPx3L':U(nf=[NF]),
'pF1NH/1VoE':U('E1 en dash; A4 parenthetical to Extra',text='The anterior fontanelle closes at {{c1::9 to 18 months}}.',extra='up to 24 months<br>latest and largest to close'),
'6z6eB9pJuT':U('E1 en dash',text='The posterior fontanelle closes at {{c1::1 to 3 months}}.',extra='earliest to close'),
'T8NLCmHoUM':U('A5 tilde',text='The sphenoidal fontanelle closes at about {{c1::6 months}}.'),
'bQCHXZTpsW':U('E1 en dash',text='The mastoid fontanelle closes at {{c1::6 to 18 months}}.'),
'w2T5NC4eI/':U(),
'TSc+Pd6GFJ':U('E1 en dashes; A5 tilde',text='The metopic suture physiologically fuses at {{c1::3 to 9 months}}, radiographically complete by {{c2::8 months to 2 years}}.'),
'e+dVsEtJcp':U('A5 tilde; C2 narration in Extra',text='Metopic suture persistence into adulthood, metopism, is a normal variant in about {{c1::10%}}.',extra=''),
'9SHrD330wT':U(),
'189dj1HdyY':U(nf=[NF]),
'O162m47JLW':U('C1 Extra',extra='epidural hematoma after temporal trauma',nf=[NF]),
'Ql06TBVFrf':U('E1 en dash',text='The {{c1::asterion}} overlies the transverse-sigmoid sinus junction.',nf=[NF]),
'dNpn+jqAOc':U('C1 Extra',extra='overlies the transverse-sigmoid junction'),
'9pM68aUpjY':U('C2 narration in Extra',extra='useful ICP and volume sign while the fontanelle is patent'),
}
# --- fixes after first build ---
E['j6/V67WYEn']['text']='{{c1::Hypertelorism}} is an abnormally increased distance between two organs or bodily parts, usually the {{c2::eyes}}.'
E['j6/V67WYEn']['reason']='B4 second cloze guessable, re-clozed on the usual site; Extra image kept'
E['9pM68aUpjY']['text']='A {{c1::bulging::bulging/sunken}} anterior fontanelle signals raised intracranial pressure, a {{c2::sunken::bulging/sunken}} one volume depletion.'
E['9pM68aUpjY']['reason']+='; B1 trim'
