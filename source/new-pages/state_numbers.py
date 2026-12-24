"""Published numbers for every state, checked Dec 24, 2026. Used by zzmore_states.py and specs_b21.py.

USE:  USGS Circular 1441, domestic water use 2015: own-supply population (thousands), share %, gallons per person a day (all homes)
SEP:  U.S. Census Bureau, 1990 sewage disposal: homes on septic tank or cesspool, share %
ASN:  Ayotte and others 2017 (USGS, CDC), Table 3: share % and people on domestic wells likely above 10 µg/L arsenic
AQ:   USGS National Ground-Water Monitoring Network, well density table 2027: mapped principal aquifers, square miles
LAW:  sale rule, office, rule citation - compiled by Septic Fixes, Septic Laws by State (2026)"""

def _csv(s, f): return {p[0]: f(p[1:]) for p in (l.split('|') for l in s.strip().split('\n'))}

USE = _csv('''alabama|539|11|73
alaska|189|26|99
arizona|218|3|145
arkansas|144|5|89
california|1440|4|86
colorado|286|5|123
connecticut|861|24|35
delaware|182|19|80
district-of-columbia|0|0|67
florida|2460|12|83
georgia|1510|15|75
hawaii|56.3|4|144
idaho|396|24|184
illinois|1150|9|80
indiana|1680|25|76
iowa|494|16|65
kansas|149|5|66
kentucky|441|10|68
louisiana|492|11|115
maine|660|50|51
maryland|1420|24|72
massachusetts|616|9|56
michigan|2600|26|67
minnesota|1180|21|58
mississippi|435|15|100
missouri|821|14|89
montana|305|29|106
nebraska|171|9|78
nevada|193|7|126
new-hampshire|497|37|60
new-jersey|966|11|80
new-mexico|292|14|81
new-york|2500|13|71
north-carolina|2410|24|70
north-dakota|46.4|6|80
ohio|1860|16|63
oklahoma|357|9|71
oregon|632|16|107
pennsylvania|3470|27|57
rhode-island|113|11|59
south-carolina|1180|24|100
south-dakota|129|15|56
tennessee|594|9|80
texas|1320|5|82
utah|61.4|2|169
vermont|244|39|44
virginia|1560|19|80
washington|1020|14|103
west-virginia|392|21|80
wisconsin|1600|28|55
wyoming|119|20|156''', lambda p: (float(p[0]), int(p[1]), int(p[2])))

SEP = _csv('''alabama|728690|43.6
alaska|59886|25.7
arizona|282897|17.0
arkansas|382467|38.2
california|1092174|9.8
colorado|183817|12.4
connecticut|378382|28.6
delaware|74541|25.7
district-of-columbia|575|0.2
florida|1559113|25.6
georgia|970686|36.8
hawaii|72940|18.7
idaho|142879|34.6
illinois|598125|13.3
indiana|703032|31.3
iowa|264889|23.2
kansas|187398|17.9
kentucky|600182|39.8
louisiana|442758|25.8
maine|301373|51.3
maryland|342523|18.1
massachusetts|659120|26.7
michigan|1090481|28.3
minnesota|467936|25.3
mississippi|387406|38.3
missouri|532844|24.2
montana|135371|37.5
nebraska|117460|17.8
nevada|60508|11.7
new-hampshire|246692|49.0
new-jersey|357890|11.6
new-mexico|161068|25.5
new-york|1460873|20.2
north-carolina|1365632|48.5
north-dakota|66479|24.1
ohio|940943|21.5
oklahoma|367197|26.1
oregon|349122|29.3
pennsylvania|1210054|24.5
rhode-island|118410|28.6
south-carolina|578129|40.6
south-dakota|78435|26.8
tennessee|781616|38.6
texas|1266713|18.1
utah|65403|10.9
vermont|149125|55.0
virginia|707409|28.3
washington|630646|31.0
west-virginia|318697|40.8
wisconsin|580836|28.3
wyoming|49055|24.1''', lambda p: (int(p[0]), float(p[1])))

ASN = _csv('''alabama|0.5|2592
arizona|7.8|16979
arkansas|0.8|1147
california|4.7|115823
colorado|4.6|14339
connecticut|6.0|52105
delaware|5.4|9925
florida|2.7|50924
georgia|2.3|34969
idaho|11|47041
illinois|5.9|67709
indiana|9.1|150858
iowa|6.0|35650
kansas|4.1|6168
kentucky|1.0|6707
louisiana|1.1|6464
maine|18|102452
maryland|3.9|41276
massachusetts|5.7|30549
michigan|7.2|192747
minnesota|7.1|80353
mississippi|0.6|2804
missouri|1.2|10242
montana|8.2|23269
nebraska|5.0|17399
nevada|14|21533
new-hampshire|14|60962
new-jersey|4.2|40563
new-mexico|10|30990
new-york|3.2|66265
north-carolina|3.6|119633
north-dakota|4.1|2014
ohio|10|189191
oklahoma|1.4|4337
oregon|4.3|26051
pennsylvania|2.4|80729
rhode-island|1.3|1509
south-carolina|2.4|28131
south-dakota|1.6|1182
tennessee|1.0|5245
texas|3.9|95455
utah|4.2|2131
vermont|5.3|9716
virginia|3.2|52800
washington|5.2|52249
west-virginia|2.9|11589
wisconsin|4.4|72670
wyoming|5.4|6215''', lambda p: (float(p[0]), int(p[1])))

# short aquifer keys: see AQ_TEXT in zzmore_states.py
AQ = {k: [(x.split(':')[0], int(x.split(':')[1])) for x in v.split()] for k, v in _csv('''alabama|secp:57852 embay:8953 miss:8596 flor:7823 penn:6680 valley:5331 pied:4973
alaska|alaska:68849
arizona|brfill:37539 cplat:27752 brcarb:550
arkansas|embay:26516 ozark:18729 mrva:15777 edtr:1916
california|brfill:26328 cenval:20251 calco:10056 pnvol:6561 pnfill:3895 brcarb:856
colorado|cplat:27583 hip:14942 denver:6789 riog:3169
connecticut|necry:3734 glac:1079 meso:943 necarb:210
delaware|nacp:1889 pied:122
district-of-columbia|nacp:47 pied:18
florida|flor:55387 surf:29829 inter:13000 bisc:3484 coast:3028
georgia|secp:85990 flor:28635 surf:20184 pied:20058 valley:3015
hawaii|hawaii:5741
idaho|snbas:14225 pnvol:13928 nrm:6370 pnfill:5576 snfill:4737 colbas:3218
illinois|penn:36769 camb:35023 glac:18133 sildev:11799 miss:7707
indiana|sildev:15192 glac:9926 penn:6886 camb:2924 miss:2639
iowa|camb:55607 sildev:46931 miss:30607 glac:9935 lcret:8324
kansas|hip:31989 lcret:3774 glac:1751 ozark:96
kentucky|miss:16627 penn:14051 embay:2263 ordo:1674 sildev:901
louisiana|embay:30766 coast:29804 mrva:4481
maine|necry:31065 glac:2859 necarb:744
maryland|nacp:4981 pied:2506 valley:718 miss:662 penn:401 meso:257
massachusetts|necry:6408 glac:3113 meso:443 necarb:393
michigan|glac:24708 marsh:22229 penn:8170 camb:7949 sildev:5094 jacob:4231
minnesota|glac:21030 camb:17485 lcret:8413 upcarb:3442
mississippi|secp:108572 embay:45080 coast:16521 mrva:7397 flor:2837
missouri|ozark:37109 camb:22658 miss:21809 glac:5051 mrva:3661 embay:3651
montana|ltert:31983 nrm:8644 ucret:8259 glac:4009 paleo:3276 lcret:2721
nebraska|hip:65144 glac:6781 lcret:3064
nevada|brfill:55711 brcarb:9792 pnvol:2520 snvol:1952
new-hampshire|necry:9246 glac:1813
new-jersey|nacp:4347 meso:1556 pied:827 valley:418 glac:404
new-mexico|cplat:24632 riog:21505 hip:9551 roswell:2513 brfill:1168
new-york|necry:10166 glac:9926 necarb:5653 nysand:3277 nacp:1309
north-carolina|pied:26643 nacp:21593 castle:8760 surf:3463 meso:238
north-dakota|ltert:31067 glac:12123 ucret:9529 lcret:749
ohio|miss:19952 sildev:14358 penn:11768 glac:4117
oklahoma|hip:6654 edtr:4174 ozark:3625 cenok:2818 ada:2461 rush:1386
oregon|pnvol:42013 colbas:11541 pnfill:9914 willam:3392 colfill:3258
pennsylvania|miss:17992 valley:12787 penn:12298 pied:2414 meso:2113 glac:2012
rhode-island|necry:982 glac:397
south-carolina|secp:45393 surf:12521 pied:11450 flor:4745
south-dakota|glac:12357 ucret:10062 hip:5655 lcret:1863 paleo:1235
tennessee|valley:9390 embay:9106 miss:8496 penn:4379 ordo:3591 pied:1281
texas|edtr:75366 txup:64611 coast:42147 hip:35306 pecos:5083 riog:4486
utah|cplat:42873 brfill:24399 brcarb:3961
vermont|necry:7418 glac:1355 necarb:932
virginia|pied:17093 valley:10884 nacp:8262 miss:1649 meso:1610 penn:1534
washington|colbas:14235 colfill:11135 pnfill:5619 puget:5411 pnvol:1511
west-virginia|miss:19375 penn:16536 valley:3172
wisconsin|camb:35184 glac:21653 sildev:4658
wyoming|ltert:22416 cplat:18633 hip:7211 lcret:4918 ucret:4817 paleo:4279''', lambda p: p[0]).items()}

# kind: R required, S seller must disclose, L some counties/towns, N no state rule found, C cesspools, F future, X state bars it
LAW = _csv('''alabama|N|No state septic inspection rule for sales, and no disclosure form that every seller must fill in.|County health department, environmental health|Ala. Admin. Code ch. 420-3-1
alaska|S|Sellers disclose what they know. In Anchorage an engineer’s certificate is needed before the transfer.|Alaska DEC; in Anchorage the On-Site Water and Wastewater Section|AS 34.70; 18 AAC 72
arizona|R|Yes. A qualified inspector must check the system within six months before the transfer. The buyer then files a Notice of Transfer within 15 days.|County environmental services or health department|A.A.C. R18-9-A316
arkansas|N|No state septic inspection rule for sales, and no seller disclosure law.|County health unit, environmental health specialist|ADH onsite wastewater rules
california|S|Sellers disclose what they know. Some counties ask for an inspection.|County environmental health department|Cal. Civ. Code 1102.6; State Water Board OWTS Policy
colorado|L|Depends on the county. State Regulation 43 lets counties ask for an inspection at the sale.|County or district public health agency|5 CCR 1002-43
connecticut|S|Sellers fill in the Residential Condition Report. The state does not order an inspection.|Town or district health department|Conn. Gen. Stat. § 20-327b
delaware|R|Yes. The tank must be pumped by a Class F hauler and the system checked by a Class H inspector before closing.|DNREC, Dover|7 Del. Admin. Code 7101
florida|N|No state septic inspection rule for sales.|County health department; DEP in the Panhandle and Marion County|Ch. 62-6 F.A.C.
georgia|N|No state septic inspection rule for sales. The buyer has to ask.|County health department, environmental health|Ga. Rules 511-3-1
hawaii|S|Sellers disclose what they know, cesspools included. No inspection is ordered.|DOH Wastewater Branch or the island office|HRS § 508D
idaho|S|Sellers disclose what they know. The state does not order an inspection.|Regional public health district|IDAPA 58.01.03; Idaho Code § 55-2508
illinois|S|Sellers disclose what they know. The state does not order an inspection.|County or local health department|765 ILCS 77
indiana|X|No. State law keeps counties from ordering a septic inspection at the sale, with one exception for an aquifer area in St. Joseph County.|County health department|IC 32-21-5.2
iowa|R|Yes. A certified inspector must check the system before the transfer. Some transfers are exempt.|County environmental health office|Iowa Code § 455B.172(11)
kansas|L|We found no state rule. Some county sanitary codes ask for an inspection at resale.|County sanitarian or planning office|K.A.R. 28-5-7
kentucky|S|Sellers fill in a disclosure form when a licensed agent helps with the sale. The state does not order an inspection.|County or district health department|KRS 324.360; 902 KAR 10:085
louisiana|S|Sellers disclose a private sewage system. The state does not order an inspection.|Parish health unit, sanitarian|La. R.S. 9:3198
maine|L|Only for property in the shoreland zone.|Town Local Plumbing Inspector|30-A M.R.S. § 4216
maryland|S|Sellers disclose what they know about water and sewer. The state does not order an inspection for every sale.|County health department, environmental health|Md. Real Prop. § 10-702
massachusetts|R|Yes. Title 5 asks for an inspection at the sale or within two years before it, or three years with yearly pumping records.|City or town board of health|310 CMR 15.301
michigan|L|No statewide rule. Some counties and districts order an inspection at the sale.|County or district health department|Local sanitary codes
minnesota|S|Sellers disclose the system. Some counties and cities ask for a compliance inspection.|County SSTS program, or the city|Minn. Stat. § 115.55
mississippi|S|Sellers disclose what they know when a broker helps with the sale. No inspection is ordered.|State Department of Health staff for your county|Miss. Code §§ 89-1-501 to 527
missouri|N|We found no state rule. Lenders and buyers may ask for one.|County health department or building office|19 CSR 20-3.060
montana|S|Sellers must tell about septic problems they know of. No inspection is ordered.|County or city-county health department|MCA 70-20-502
nebraska|S|Sellers disclose what they know. The state does not order an inspection.|Department of Water, Energy, and Environment, or the county|Neb. Rev. Stat. § 76-2,120
nevada|S|The seller’s form asks about the tank and the leach field. No inspection is ordered.|Southern Nevada Health District, Northern Nevada Public Health or the state|NRS 113.130
new-hampshire|L|For waterfront property within 250 feet of the shoreline.|NHDES Subsurface Systems Bureau|RSA 485-A:39
new-jersey|L|No statewide rule for septic systems. Some towns have an ordinance.|Municipal or county board of health|N.J.A.C. 7:9A
new-mexico|R|Yes. The system must be evaluated before the transfer, and the report goes to the buyer and to NMED.|Local NMED Environmental Health Bureau office|20.7.3.902 NMAC
new-york|L|No statewide rule. Some counties and towns have a local code.|County health department|10 NYCRR Part 75
north-carolina|S|Sellers disclose what they know. The state does not order an inspection.|County or district health department|N.C.G.S. 47E-4
north-dakota|S|Sellers disclose what they know when an agent is involved. No inspection is ordered.|Local public health unit|N.D.C.C. § 47-10-02.1
ohio|L|No statewide inspection. Local health districts may run their own transfer program.|County or city health district|Ohio Adm. Code 3701-29
oklahoma|S|Sellers of homes with one or two units disclose what they know. No inspection is ordered.|Local DEQ office|60 O.S. §§ 831 to 839
oregon|S|Sellers disclose what they know about the septic system. An evaluation of the system is done on request.|County onsite program or DEQ regional office|ORS 105.464; OAR 340-071
pennsylvania|L|We found no statewide rule. Some townships check systems through their sewage program.|Municipal Sewage Enforcement Officer|25 Pa. Code § 71.71
rhode-island|C|Cesspools only: they have to be replaced within 12 months of the sale. If nobody knows the type of system, it must be inspected.|RI DEM, onsite wastewater program|R.I. Gen. Laws § 23-19.15
south-carolina|S|Sellers disclose what they know. The state does not order an inspection.|SCDES regional office|S.C. Code § 27-50-40
south-dakota|S|Sellers disclose what they know. The state does not order an inspection.|County or city zoning office, or DANR|SDCL 43-4-38
tennessee|S|Sellers of homes with one to four units disclose what they know. No inspection is ordered.|TDEC field office or contract county|Tenn. Code § 66-5-202
texas|S|The seller’s notice covers the septic system. No inspection is ordered by the state.|County or city authorized agent, or the TCEQ regional office|Tex. Prop. Code § 5.008; 30 TAC 285
utah|N|We found no state rule for sales.|Local health department|Utah Admin. Code R317-4
vermont|N|No state septic inspection rule for sales.|DEC regional office or delegated town|Vermont Wastewater System and Potable Water Supply Rules
virginia|N|No state septic inspection rule for sales. The buyer has to ask.|Local VDH health district|Va. Code § 55.1-703
washington|F|From February 1, 2027: an inspection by a third party when the property changes hands.|Local health jurisdiction, on-site sewage program|WAC 246-272A-0270
west-virginia|N|We found no state inspection rule for sales. Owners of home aeration units have to tell DEP within ten days of a sale.|County health department, sanitarian|W. Va. Code R. 64-47
wisconsin|L|Depends on the county or town. The seller’s condition report asks about the septic system.|County sanitary or zoning department|Wis. Admin. Code SPS 383
wyoming|N|We found no state rule for sales. Some counties set their own.|County permitting office or DEQ Water Quality Division|Wyo. Water Quality Rules ch. 25''', lambda p: tuple(p))
SCHEDULE = {'illinois', 'minnesota', 'delaware', 'massachusetts', 'washington', 'wisconsin'}
