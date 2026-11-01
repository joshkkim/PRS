c(){ id=$1; p=$2; shift 2; n=$(python3 scripts/figidx.py name $id); python3 scripts/figrun.py crop neligan5_3 $p ${n%.png} "$@" >/dev/null 2>&1 && echo "ok $n" || echo "FAIL $id"; }
c neligan5_3:V3-1:1.6 57 35,272,383,532
c neligan5_3:V3-1:1.7 58 208,382,579,740
c neligan5_3:V3-1:1.10 61 53,49,580,341
c neligan5_3:V3-1:1.11 61 358,410,520,632
c neligan5_3:V3-1:1.19 68 210,54,600,462 white=210,345,236,462
c neligan5_3:V3-1:1.21 70 202,38,580,284
c neligan5_3:V3-1:1.22 71 35,57,400,298
c neligan5_3:V3-1:1.23 71 85,316,520,639
c neligan5_3:V3-1:1.25 74 206,57,577,302
c neligan5_3:V3-1:1.35 84 212,446,578,740
c neligan5_3:V3-1:1.38 89 34,40,570,474
c neligan5_3:V3-22:22.4 884 60,522,540,735
c neligan5_3:V3-22:22.5 885 55,260,309,700
c neligan5_3:V3-22:22.18 891 46,481,302,734
c neligan5_3:V3-22:22.19 891 318,473,574,740
c neligan5_3:V3-22:22.24 896 40,500,291,707
c neligan5_3:V3-22:22.26 898 44,420,288,628
