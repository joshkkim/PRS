import sys,json,warnings;warnings.filterwarnings("ignore");sys.path.insert(0,'scripts');import figrun;f=figrun._fitz()
import contextlib,io
book=sys.argv[1]; d=f.open(figrun._pdf(book))
for spec in sys.argv[2:]:
    pg,i=map(int,spec.split(':'))
    with contextlib.redirect_stdout(io.StringIO()): tabs=d[pg-1].find_tables()
    t=tabs.tables[i]; print(f"## p{pg} #{i} bbox={tuple(round(x) for x in t.bbox)}")
    for r in t.extract(): print(" | ".join((c or '').replace('\n',' ⏎ ') for c in r))
