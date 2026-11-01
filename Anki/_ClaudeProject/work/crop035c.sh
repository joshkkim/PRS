c(){ id=$1; b=$2; p=$3; shift 3; n=$(python3 scripts/figidx.py name $id); python3 scripts/figrun.py crop $b $p ${n%.png} "$@" >/dev/null 2>&1 && echo "ok $n" || echo "FAIL $id"; }
c janis3:35:35.2 janis 484 28,109,370,338
c janis3:35:35.3 janis 484 28,374,250,588
c janis3:35:35.4 janis 485 210,146,397,339
c janis3:35:35.5 janis 487 26,101,370,508
c janis3:35:35.7 janis 488 150,148,390,332 white=150,148,170,262;150,292,190,332
c janis3:35:35.10 janis 493 28,56,374,286
c janis3:35:35.12 janis 494 58,413,322,542
c janis3:35:35.14 janis 498 13,40,390,294
c janis3:36:36.1 janis 505 0,234,360,392
c janis3:36:36.2 janis 509 240,450,397,600
c janis3:36:36.5 janis 511 20,279,360,396
c michigan2:28:28.1 michigan 295 28,38,345,230
c michigan2:28:28.2 michigan 297 4,36,379,179
c michigan2:28:28.3 michigan 302 24,34,379,196
c review_prs:5:5.1 review 54 108,48,498,325
c review_prs:5:5.3 review 55 312,598,570,702
c review_prs:5:5.4 review 57 46,73,302,185
c review_prs:5:5.6 review 59 42,40,306,250
