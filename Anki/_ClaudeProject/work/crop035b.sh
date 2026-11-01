c(){ id=$1; b=$2; p=$3; shift 3; n=$(python3 scripts/figidx.py name $id); python3 scripts/figrun.py crop $b $p ${n%.png} "$@" >/dev/null 2>&1 && echo "ok $n" || echo "FAIL $id"; }
c janis3:34:34.1 janis 466 213,378,372,530
c janis3:34:34.2 janis 467 4,46,209,180
c janis3:34:34.3 janis 469 144,182,271,324
c janis3:34:34.5 janis 471 202,363,384,485
c janis3:35:35.1 janis 482 28,272,284,434
c janis3:35:35.2 janis 484 28,103,370,338
c janis3:35:35.3 janis 484 28,374,250,558
c janis3:35:35.4 janis 485 210,138,397,339
c janis3:35:35.5 janis 487 26,95,370,508
c janis3:35:35.6 janis 488 0,40,188,292 white=150,40,188,112
c janis3:35:35.7 janis 488 150,148,390,332 white=150,292,190,332
c janis3:35:35.9 janis 490 29,80,374,350
c janis3:35:35.10 janis 493 50,70,372,286
c janis3:35:35.11 janis 494 26,38,312,184
c janis3:35:35.12 janis 494 58,413,322,546
c janis3:35:35.13 janis 495 20,262,370,396
c janis3:35:35.14 janis 498 13,40,390,284
c janis3:36:36.1 janis 505 0,243,360,392
c janis3:36:36.2 janis 509 243,460,370,558
c janis3:36:36.3 janis 510 20,220,198,326
c janis3:36:36.5 janis 511 20,272,360,396
c michigan2:28:28.1 michigan 295 28,38,306,230
c michigan2:28:28.2 michigan 297 4,36,379,184
c michigan2:28:28.3 michigan 302 24,34,379,202
c michigan2:28:28.4 michigan 302 28,226,352,398
c review_prs:5:5.1 review 54 108,48,498,332
c review_prs:5:5.2 review 55 84,40,266,600
c review_prs:5:5.3 review 55 330,598,570,702
c review_prs:5:5.4 review 57 46,73,302,192
c review_prs:5:5.6 review 59 42,40,332,250
c review_prs:5:5.7 review 59 38,578,602,719
