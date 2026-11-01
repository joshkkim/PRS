import sys, os; sys.path.insert(0, os.path.expanduser("~/mnt/Anki/_ClaudeProject/scripts")); import figrun
N = "Neligan_V4_chV4-13_fig13."
J = [
 ("neligan5_4",495,N+"1",(63,435,269,707)),("neligan5_4",500,N+"3",(343,379,550,651)),
 ("neligan5_4",501,N+"6",(308,297,568,497)),("neligan5_4",501,N+"7",(308,500,568,707)),
 ("neligan5_4",502,N+"8",(44,56,304,296)),("neligan5_4",502,N+"9",(343,56,549,328)),
 ("neligan5_4",503,N+"10",(63,47,269,320)),("neligan5_4",503,N+"11",(36,343,296,518)),
 ("neligan5_4",503,N+"14",(295,261,580,492)),("neligan5_4",504,N+"16",(44,481,304,718)),
 ("neligan5_4",505,N+"17",(58,56,546,302)),("neligan5_4",507,N+"20",(63,349,269,621)),
 ("neligan5_4",507,N+"21",(335,56,541,328)),("neligan5_4",508,N+"24",(44,353,304,580)),
 ("neligan5_4",508,N+"25",(316,49,576,307)),("neligan5_4",508,N+"26",(316,314,576,536)),
 ("neligan5_4",508,N+"27",(316,540,576,728)),("neligan5_4",509,N+"29",(335,364,541,636)),
 ("neligan5_4",510,N+"30",(57,49,291,311)),("neligan5_4",510,N+"31",(71,318,277,578)),
 ("neligan5_4",510,N+"32",(343,56,550,328)),("neligan5_4",510,N+"33",(316,392,576,568)),
 ("neligan5_4",511,N+"34",(36,56,296,232)),("neligan5_4",511,N+"35",(63,273,269,545)),
 ("optech3",3771,"OpTech_chP5-07_figT1",(98,66,546,392)),("optech3",3776,"OpTech_chP5-07_figT2",(98,66,546,459)),
 ("optech3",3778,"OpTech_chP5-07_figT3",(98,66,546,510)),("optech3",3789,"OpTech_chP5-08_figT1",(127,66,480,431)),
 ("optech3",3791,"OpTech_chP5-08_figT2",(98,66,538,553)),("optech3",3793,"OpTech_chP5-08_figT3",(98,209,546,619)),
 ("optech3",3796,"OpTech_chP5-08_figT4",(98,65,546,276)),("optech3",3808,"OpTech_chP5-09_fig1",(80,62,425,724)),
 ("optech3",3809,"OpTech_chP5-09_fig2",(120,315,492,688)),("optech3",3810,"OpTech_chP5-09_fig3",(192,351,420,577)),
 ("optech3",3815,"OpTech_chP5-09_figT2",(98,66,546,370)),("optech3",3816,"OpTech_chP5-09_figT3",(98,451,546,598)),
 ("optech3",3818,"OpTech_chP5-09_figT4",(70,95,546,515)),("optech3",3827,"OpTech_chP5-10_fig1",(80,66,468,724)),
 ("optech3",3830,"OpTech_chP5-10_figT1",(127,347,481,520)),("optech3",3832,"OpTech_chP5-10_figT2",(98,66,535,347)),
 ("optech3",3834,"OpTech_chP5-10_figT3",(98,120,546,410)),("optech3",3835,"OpTech_chP5-10_figT4",(98,66,546,464)),
 ("optech3",3842,"OpTech_chP5-11_fig1",(94,65,546,529)),("optech3",3845,"OpTech_chP5-11_fig2",(148,66,463,528)),
 ("optech3",3847,"OpTech_chP5-11_fig3",(119,189,492,471)),("optech3",3848,"OpTech_chP5-11_fig4",(120,102,492,312)),
 ("optech3",3852,"OpTech_chP5-11_figT4",(98,66,540,433)),("optech3",3855,"OpTech_chP5-11_figT5",(98,66,546,543)),
 ("optech3",3857,"OpTech_chP5-11_figT6",(98,66,546,712)),("optech3",7165,"OpTech_chP8-66_fig2",(80,262,545,700)),
 ("optech3",7167,"OpTech_chP8-66_fig3",(94,406,546,558)),("optech3",7169,"OpTech_chP8-66_fig4",(94,491,546,659)),
 ("optech3",7173,"OpTech_chP8-66_figT1",(127,137,481,466)),("optech3",7174,"OpTech_chP8-66_figT2",(98,292,546,422)),
 ("optech3",7176,"OpTech_chP8-66_figT3",(104,138,505,311)),
 ("flaps2",328,"Flaps_ch018_fig18.1",(49,280,550,688)),("flaps2",329,"Flaps_ch018_fig18.2",(61,78,451,562)),
 ("michigan2",571,"Michigan_ch049_fig49.3",(25,35,350,352)),("michigan2",573,"Michigan_ch049_fig49.4",(25,240,350,528)),
]
only = set(sys.argv[1:])
for b,p,n,bx in J:
    if only and n not in only: continue
    figrun.crop(b,p,n,[bx])
