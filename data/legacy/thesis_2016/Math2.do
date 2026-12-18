clear
*SmallMBP
*use "/Users/Cdaigle/Dropbox/Education/BSU/2015 2016/Spring/Hon 491/ISAT/Districts/STATA/MATHEMATICSISATDistrictMaster03262016.dta"
*iMac
use "/Users/daiglechris/Dropbox/Education/BSU/2015 2016/Spring/Hon 491/ISAT/Districts/STATA/MATHEMATICSISATDistrictMaster03262016.dta"
*BigLaptop
*use "/Users/ChrisBig/Dropbox/Education/BSU/2015 2016/Spring/Hon 491/ISAT/Districts/STATA/MATHEMATICSISATDistrictMaster03262016.dta"

set more off

/*-------------------------------------*/
* Generate cohort numbers, starting at 1 in each district
sort dist year grade
gen int cohort = (grade-year) + 2005
replace cohort = 11-cohort if cohort < 1

* Cohorts distinctive numbering
by dist, sort: gen n_dist = 1 if _n == 1
replace n_dist = sum(n_dist)
quietly summ cohort
quietly replace cohort = cohort + (n_dist-1)*r(max)
quietly list, noobs clean

/*-------------------------------------*/
* Rename
rename dist Dist
rename year Yr
rename grade Grade
rename annualexpenditure AnnExp
rename taxes Tax
rename otherlocalsources OthLcl
rename statesources State
rename federalsources Fed
rename othersources Oth
rename membership Mem
rename totalperpupilexpenditure TotPPE
rename dayweeks Day
rename frlnumber FRL
rename estimatedtotalpopulationofthesch PopEstDist
rename estimatedpopulation517childrenin Pop517EstDist
rename povestimatednumberofrelevantchil PovPop517Dist
rename fyinflationindex InfInd13
rename annualexpenditureadjustedforinfl AnnInfExp
rename totalppeadjustedforinflation InfPPE
rename PovPop517Dist Pov

* Labels
label variable Dist "District number"
label variable Yr "Year of observation (2007-2013)"
label variable Grade "Grade of tested students in a district (3-12)"
label variable AnnExp "Total annual expenditure in a district for a particular year"
label variable Tax "Total amount of tax revenue in a district for a particular year"
label variable OthLcl "Total amount of revenue from local sources not contained in other revenue streams"
label variable State "Total amount of revenue from state sources"
label variable Fed "Total amount of revenue from federal sources"
label variable Oth "Total amount of revenue from sources not contained in any other revenue stream"
label variable Mem "Total number of students in a district on a particular day"
label variable TotPPE "Total per-pupil-expenditure by district"
label variable Day "Binary variable indicating if a school district has 4-day school weeks"
label variable FRL "Total number of students in a district receiving free or reduced lunch"
label variable PopEstDist "Estimate from US Census of the population in a district"
label variable Pop517EstDist "Estimate from US Census of the population aged 5 to 17 years in a district"
label variable Pov "Estimate from US Census of the population aged 5 to 17 years living in poverty in a district"
label variable InfInd13 "Index for Inflation in a fiscal year with fiscal year 2013 as the base year (Jul-Jun)"
label variable AnnInfExp "Annual expenditure Inflated to 2013 dollars"
label variable InfPPE "Per-pupil-expenditure Inflated to 2013 dollars"
label variable allss "Average scaled score for all tested"
label variable allbb "Percent of below basic for all tested"
label variable allb "Percent of basic for all tested"
label variable allp "Percent of proficient for all tested"
label variable alla "Percent of advanced for all tested"
label variable maless "Average scaled score for all Males tested"
label variable maletested "Number of Males tested"
label variable malebb "Percent of below basic for Males tested"
label variable maleb "Percent of basic for Males tested"
label variable malep "Percent of proficient for Males tested"
label variable malea "Percent of advanced for Males tested"
label variable femaless "Average scaled score for all Females tested"
label variable femaletested "Number of Females tested"
label variable femalebb "Percent of below basic for Females tested"
label variable femaleb "Percent of basic for Females tested"
label variable femalep "Percent of proficient for Females tested"
label variable femalea "Percent of advanced for Females tested"
label variable aianss "Average scaled score for all American Indian or Alaskan Native tested"
label variable aiantested "Number of American Indian or Alaskan Native tested"
label variable aianbb "Percent of below basic for American Indian or Alaskan Native tested"
label variable aianb "Percent of basic for American Indian or Alaskan Native tested"
label variable aianp "Percent of proficient for American Indian or Alaskan Native tested"
label variable aiana "Percent of advanced for American Indian or Alaskan Native tested"
label variable asianss "Average scaled score for all Asian or Pacific Islander tested"
label variable asiantested "Number of Asian or Pacific Islander tested"
label variable asianbb "Percent of below basic for Asian or Pacific Islander tested"
label variable asianb "Percent of basic for Asian or Pacific Islander tested"
label variable asianp "Percent of proficient for Asian or Pacific Islander tested"
label variable asiana "Percent of advanced for Asian or Pacific Islander tested"
label variable bafamss "Average scaled score for all Black / African American tested"
label variable bafamtested "Number of Black / African American tested"
label variable bafambb "Percent of below basic for Black / African American tested"
label variable bafamb "Percent of basic for Black / African American tested"
label variable bafamp "Percent of proficient for Black / African American tested"
label variable bafama "Percent of advanced for Black / African American tested"
label variable nhopiss "Average scaled score for all Native Hawaiian / Other Pacific Islander tested"
label variable nhopitested "Number of Native Hawaiian / Other Pacific Islander tested"
label variable nhopibb "Percent of below basic for Native Hawaiian / Other Pacific Islander tested"
label variable nhopib "Percent of basic for Native Hawaiian / Other Pacific Islander tested"
label variable nhopip "Percent of proficient for Native Hawaiian / Other Pacific Islander tested"
label variable nhopia "Percent of advanced for Native Hawaiian / Other Pacific Islander tested"
label variable whitess "Average scaled score for all White tested"
label variable whitetested "Number of White tested"
label variable whitebb "Percent of below basic for White tested"
label variable whiteb "Percent of basic for White tested"
label variable whitep "Percent of proficient for White tested"
label variable whitea "Percent of advanced for White tested"
label variable hisplatss "Average scaled score for all Hispanic or Latino tested"
label variable hisplattested "Number of Hispanic or Latino tested"
label variable hisplatbb "Percent of below basic for Hispanic or Latino tested"
label variable hisplatb "Percent of basic for Hispanic or Latino tested"
label variable hisplatp "Percent of proficient for Hispanic or Latino tested"
label variable hisplata "Percent of advanced for Hispanic or Latino tested"
label variable tworacesss "Average scaled score for all Other/Unknown tested"
label variable tworacestested "Number of Other/Unknown tested"
label variable tworacesbb "Percent of below basic for Other/Unknown tested"
label variable tworacesb "Percent of basic for Other/Unknown tested"
label variable tworacesp "Percent of proficient for Other/Unknown tested"
label variable tworacesa "Percent of advanced for Other/Unknown tested"
label variable frlss "Average scaled score for all Free or Reduced Lunch tested"
label variable frltested "Number of Free or Reduced Lunch tested"
label variable frlbb "Percent of below basic for Free or Reduced Lunch tested"
label variable frlb "Percent of basic for Free or Reduced Lunch tested"
label variable frlp "Percent of proficient for Free or Reduced Lunch tested"
label variable frla "Percent of advanced for Free or Reduced Lunch tested"
label variable lepss "Average scaled score for all Limited English Proficient tested"
label variable leptested "Number of Limited English Proficient tested"
label variable lepbb "Percent of below basic for Limited English Proficient tested"
label variable lepb "Percent of basic for Limited English Proficient tested"
label variable lepp "Percent of proficient for Limited English Proficient tested"
label variable lepa "Percent of advanced for Limited English Proficient tested"
label variable migss "Average scaled score for all Migrant tested"
label variable migtested "Number of Migrant tested"
label variable migbb "Percent of below basic for Migrant tested"
label variable migb "Percent of basic for Migrant tested"
label variable migp "Percent of proficient for Migrant tested"
label variable miga "Percent of advanced for Migrant tested"
label variable spess "Average scaled score for all Special Education tested"
label variable spetested "Number of Special Education tested"
label variable spebb "Percent of below basic for Special Education tested"
label variable speb "Percent of basic for Special Education tested"
label variable spep "Percent of proficient for Special Education tested"
label variable spea "Percent of advanced for Special Education tested"
label variable tiass "Average scaled score for all Title 1 A tested"
label variable tiatested "Number of Title 1 A tested"
label variable tiabb "Percent of below basic for Title 1 A tested"
label variable tiab "Percent of basic for Title 1 A tested"
label variable tiap "Percent of proficient for Title 1 A tested"
label variable tiaa "Percent of advanced for Title 1 A tested"

/*----------------------------*/
* Set Panel Data
xtset cohort Yr

/*---------------------------*/
* Variable Creation
/*---------------------------*/
*Year Binary
gen Yr07 = 0
replace Yr07 = 1 if Yr == 2007
gen Yr08 = 0
replace Yr08 = 1 if Yr == 2008
gen Yr09 = 0
replace Yr09 = 1 if Yr == 2009
gen Yr10 = 0
replace Yr10 = 1 if Yr == 2010
gen Yr11 = 0
replace Yr11 = 1 if Yr == 2011
gen Yr12 = 0
replace Yr12 = 1 if Yr == 2012
gen Yr13 = 0
replace Yr13 = 1 if Yr == 2013

*Inflation
gen CPIBase = (231.893+233.001+234.083+234.966+233.206+232.029+232.759+234.595+235.511+235.488+235.979+236.227)/12
gen Seven = (206.7+207.5+207.8+207.1+206.3+206.2+207.79+208.995+210.778+212.036+213.063+212.68)/12
gen Eight = (212.542+212.406+212.92+213.917+214.904+214.733+215.739+216.339+218.533+219.437+221.009+223.04)/12
gen Nine = (223.867+222.823+222.132+221.034+217.113+214.685+215.923+217.095+217.357+217.91+218.567+219.865)/12
gen Ten = (219.484+219.884+220.294+220.447+219.728+219.307+219.989+220.179+220.809+221.202+221.417+221.147)/12
gen Eleven = (221.331+221.523+221.384+221.708+221.671+222.081+223.149+224.431+226.558+227.837+228.516+228.075)/12
gen Twelve = (227.805+228.222+229.147+229.195+228.771+228.117+228.98+229.995+232.039+232.561+233.053+232.701)/12
gen Thirt = (231.893+233.001+234.083+234.966+233.206+232.029+232.759+234.595+235.511+235.488+235.979+236.227)/12
gen CPI07 = CPIBase / Seven
gen CPI08 = CPIBase / Eight
gen CPI09 = CPIBase / Nine
gen CPI10 = CPIBase / Ten
gen CPI11 = CPIBase / Eleven
gen CPI12 = CPIBase / Twelve
gen CPI13 = CPIBase / Thirt
replace InfInd13 = CPI07 if Yr == 2007
replace InfInd13 = CPI08 if Yr == 2008
replace InfInd13 = CPI09 if Yr == 2009
replace InfInd13 = CPI10 if Yr == 2010
replace InfInd13 = CPI11 if Yr == 2011
replace InfInd13 = CPI12 if Yr == 2012
replace InfInd13 = CPI13 if Yr == 2013
gen InfExp = AnnExp*InfInd13
gen LInfExp = log(InfExp)
gen InfTax = Tax*InfInd13
gen LInfTax = log(InfTax)
gen InfOthLcl = OthLcl*InfInd13
gen LInfOthLcl = log(InfOthLcl)
gen InfState = State*InfInd13
gen LInfState = log(InfState)
gen InfFed = Fed*InfInd13
gen LInfFed = log(InfFed)
gen InfOth = Oth*InfInd13
gen LInfOth = log(InfOth)

*IQR
bys Yr: sum Mem, detail

*Mem
gen LMem = log(Mem)

*MemIQR1
gen MemIQR1 = 0
replace MemIQR1 = 1 if Mem <= 282.81 & Yr07 == 1
replace MemIQR1 = 1 if Mem <=284.69 & Yr08 == 1
replace MemIQR1 = 1 if Mem <=285.4 & Yr09 == 1
replace MemIQR1 = 1 if Mem <=270.37 & Yr10 == 1
replace MemIQR1 = 1 if Mem <=251.56 & Yr11 == 1
replace MemIQR1 = 1 if Mem <=251.56 & Yr12 == 1
replace MemIQR1 = 1 if Mem <=253.44 & Yr13 == 1
replace MemIQR1 = . if MemIQR1 == 0

gen IntMemIQR1 = 1 if MemIQR1 == 1
replace IntMemIQR1 = . if MemIQR1 == 0

gen BMemIQR1 = MemIQR1
replace BMemIQR1 = 0 if missing(BMemIQR1)

gen LMemIQR1 = log(MemIQR1)

*MemIQR2
gen MemIQR2 = 0
replace MemIQR2 = 1 if Mem > 282.81 & Mem <= 750.97 & Yr07 == 1
replace MemIQR2 = 1 if Mem > 284.69 & Mem <= 732 & Yr08 == 1
replace MemIQR2 = 1 if Mem > 270.37 & Mem <= 708.52 & Yr09 == 1
replace MemIQR2 = 1 if Mem > 270.37 & Mem <= 619.86 & Yr10 == 1
replace MemIQR2 = 1 if Mem > 251.56 & Mem <= 593.01 & Yr11 == 1
replace MemIQR2 = 1 if Mem > 251.56 & Mem <= 590.61 & Yr12 == 1
replace MemIQR2 = 1 if Mem > 253.44 & Mem <= 590.41 & Yr13 == 1
replace MemIQR2 = . if MemIQR2 == 0

gen IntMemIQR2 = 1 if MemIQR2 == 1
replace IntMemIQR2 = . if MemIQR2 == 0

gen BMemIQR2 = MemIQR2
replace BMemIQR2 = 0 if missing(BMemIQR2)

gen LMemIQR2 = log(MemIQR2)

*MemIQR3
gen MemIQR3 = 0
replace MemIQR3 = 1 if Mem > 750.97 & Mem <= 1704.23 & Yr07 == 1
replace MemIQR3 = 1 if Mem > 732 & Mem <= 2011.2 & Yr08 == 1
replace MemIQR3 = 1 if Mem > 708.52 & Mem <= 2039.4 & Yr09 == 1
replace MemIQR3 = 1 if Mem > 619.86 & Mem <= 1727.82 & Yr10 == 1
replace MemIQR3 = 1 if Mem > 593.01 & Mem <= 1588.01 & Yr11 == 1
replace MemIQR3 = 1 if Mem > 590.61 & Mem <= 1516.98 & Yr12 == 1
replace MemIQR3 = 1 if Mem > 590.41 & Mem <= 1597.14 & Yr13 == 1
replace MemIQR3 = . if MemIQR3 == 0

gen IntMemIQR3 = 1 if MemIQR3 == 1
replace IntMemIQR3 = . if MemIQR3 == 0

gen BMemIQR3 = MemIQR3
replace BMemIQR3 = 0 if missing(BMemIQR3)

gen LMemIQR3 = log(MemIQR3)

*MemIQR4
gen MemIQR4 = 0
replace MemIQR4 = 1 if Mem > 1704.23 & Yr07 == 1
replace MemIQR4 = 1 if Mem > 2011.2 & Yr08 == 1
replace MemIQR4 = 1 if Mem > 2039.4 & Yr09 == 1
replace MemIQR4 = 1 if Mem > 1727.82 & Yr10 == 1
replace MemIQR4 = 1 if Mem > 1588.01 & Yr11 == 1
replace MemIQR4 = 1 if Mem > 1516.98 & Yr12 == 1
replace MemIQR4 = 1 if Mem > 1597.14 & Yr13 == 1
replace MemIQR4 = . if MemIQR4 == 0

gen IntMemIQR4 = 1 if MemIQR4 == 1
replace IntMemIQR4 = . if MemIQR4 == 0

gen BMemIQR4 = MemIQR4
replace BMemIQR4 = 0 if missing(BMemIQR4)

gen LMemIQR4 = log(MemIQR4)

*Membership of Dists in IQR1
gen MemIQR107 = Mem if MemIQR1 == 1 & Yr07 == 1
gen MemIQR108 = Mem if MemIQR1 == 1 & Yr08 == 1
gen MemIQR109 = Mem if MemIQR1 == 1 & Yr09 == 1
gen MemIQR110 = Mem if MemIQR1 == 1 & Yr10 == 1
gen MemIQR111 = Mem if MemIQR1 == 1 & Yr11 == 1
gen MemIQR112 = Mem if MemIQR1 == 1 & Yr12 == 1
gen MemIQR113 = Mem if MemIQR1 == 1 & Yr13 == 1

*Membership of Dists in IQR2
gen MemIQR207 = Mem if MemIQR2 == 1 & Yr07 == 1
gen MemIQR208 = Mem if MemIQR2 == 1 & Yr08 == 1
gen MemIQR209 = Mem if MemIQR2 == 1 & Yr09 == 1
gen MemIQR210 = Mem if MemIQR2 == 1 & Yr10 == 1
gen MemIQR211 = Mem if MemIQR2 == 1 & Yr11 == 1
gen MemIQR212 = Mem if MemIQR2 == 1 & Yr12 == 1
gen MemIQR213 = Mem if MemIQR2 == 1 & Yr13 == 1

*Membership of Dists in IQR3
gen MemIQR307 = Mem if MemIQR3 == 1 & Yr07 == 1
gen MemIQR308 = Mem if MemIQR3 == 1 & Yr08 == 1
gen MemIQR309 = Mem if MemIQR3 == 1 & Yr09 == 1
gen MemIQR310 = Mem if MemIQR3 == 1 & Yr10 == 1
gen MemIQR311 = Mem if MemIQR3 == 1 & Yr11 == 1
gen MemIQR312 = Mem if MemIQR3 == 1 & Yr12 == 1
gen MemIQR313 = Mem if MemIQR3 == 1 & Yr13 == 1

*Membership of Dists in IQR4
gen MemIQR407 = Mem if MemIQR4 == 1 & Yr07 == 1
gen MemIQR408 = Mem if MemIQR4 == 1 & Yr08 == 1
gen MemIQR409 = Mem if MemIQR4 == 1 & Yr09 == 1
gen MemIQR410 = Mem if MemIQR4 == 1 & Yr10 == 1
gen MemIQR411 = Mem if MemIQR4 == 1 & Yr11 == 1
gen MemIQR412 = Mem if MemIQR4 == 1 & Yr12 == 1
gen MemIQR413 = Mem if MemIQR4 == 1 & Yr13 == 1

*LInfState by IQR
gen IQR1LInfStatePPE = LInfState if MemIQR1 == 1
gen IQR2LInfStatePPE = LInfState if MemIQR2 == 1
gen IQR3LInfStatePPE = LInfState if MemIQR3 == 1
gen IQR4LInfStatePPE = LInfState if MemIQR4 == 1

*Sums
gen NonLclExp = Fed + State
gen InfNonLclExp = InfFed + InfState

*PPE
replace TotPPE = AnnExp / Mem
gen LTotPPE = log(TotPPE)
gen InfTotPPE = InfExp / Mem
gen LInfTotPPE = log(InfTotPPE)
gen TaxPPE = Tax / Mem
gen InfTaxPPE = InfTax /Mem
gen LInfTaxPPE = log(InfTaxPPE)
gen OthLclPPE = OthLcl / Mem
gen InfOthLclPPE = InfOthLcl / Mem
gen LInfOthLclPPE = log(InfOthLclPPE)
gen StatePPE = State / Mem
gen InfStatePPE = InfState / Mem
gen LInfStatePPE = log(InfStatePPE)
gen FedPPE = Fed / Mem
gen InfFedPPE = InfFed / Mem
gen LInfFedPPE = log(InfFedPPE)
gen OtherPPE = Oth / Mem
gen InfOthPPE = InfOth / Mem
gen LInfOthPPE = log(InfOthPPE)
gen NonLclPPE = NonLclExp / Mem
gen InfNonLclPPE = InfNonLclExp / Mem
gen LInfNonLclPPE = log(InfNonLclPPE)

*Spending
gen Lcl = AnnExp - (State + Fed)
gen InfLcl = Lcl * InfInd13
gen InfLclPPE = InfLcl / Mem
gen LInfLclPPE = log(InfLclPPE)

*Proporional Poverty
/*By proportion of estimated population in poverty (5-17 years old) in a district
or by membership, corr of membership and pop517 very high, similar*/
gen Pov517Prop = Pov / Mem

*Proportional FRL
gen FRLProp = FRL / Mem

*4Day
bys Dist Yr: gen DCount = 1 if Day == 1 & _n == 1
/*sorts data by district number then by year and assigns the value 1 to DCount
if it's the first observation (_n == 1) of a district in a year having a 4day
(Day == 1) schedule.*/
bys Yr: sum DCount
bys Dist Yr: gen RegCount = 1 if Day == 0 & _n == 1

*Membership by 4Day
gen MemDay = DCount * Mem
bys Yr: sum MemDay
*Membership by 4day and InfStatePPE
gen MemDayPPE = DCount * InfStatePPE
bys Yr: sum MemDayPPE

bys Dist Yr: gen DCount07 = 1 if Day == 1 & Yr07 == 1 & _n == 1
bys Dist Yr: gen DCount08 = 1 if Day == 1 & Yr08 == 1 & _n == 1
bys Dist Yr: gen DCount09 = 1 if Day == 1 & Yr09 == 1 & _n == 1
bys Dist Yr: gen DCount10 = 1 if Day == 1 & Yr10 == 1 & _n == 1
bys Dist Yr: gen DCount11 = 1 if Day == 1 & Yr11 == 1 & _n == 1
bys Dist Yr: gen DCount12 = 1 if Day == 1 & Yr12 == 1 & _n == 1
bys Dist Yr: gen DCount13 = 1 if Day == 1 & Yr13 == 1 & _n == 1

*Mem 4Day by IQR
gen MemDayIQR1 = Mem if DCount == 1 & MemIQR1 == 1
/*gen Day13IQR1 = Mem * DCount13 if MemIQR1 == 1*/
bys Yr: sum MemDayIQR1
gen MemDayIQR2 = Mem if DCount == 1 & MemIQR2 == 1
gen MemDayIQR3 = Mem if DCount == 1 & MemIQR3 == 1
gen MemDayIQR4 = Mem if DCount == 1 & MemIQR4 == 1

*Membership by 4day and IQR1
bys Yr: sum MemDayIQR1
bys Yr: sum MemDayIQR1 if missing(DCount)
*Membership by 4day and IQR2
bys Yr: sum MemDayIQR2
bys Yr: sum MemDayIQR2 if missing(DCount)
*Membership by 4day and IQR3
bys Yr: sum MemDayIQR3
bys Yr: sum MemDayIQR3 if missing(DCount)
*Membership by 4day and IQR3
bys Yr: sum MemDayIQR3
bys Yr: sum MemDayIQR3 if missing(DCount)

*AllPass
gen Pass = alla + allp
*AllFail
gen Fail = allb + allbb

*Ratios
gen FedRatioExp = Fed / AnnExp
gen InfFedRatioExp = InfFed / InfExp
gen StateRatioExp = State / AnnExp
gen InfStateRatioExp = InfState / InfExp
gen NonLclRatioExp = NonLclExp / AnnExp
gen InfNonLclRatioExp = InfNonLclExp / InfExp

*Other Variables
*Interacted Binaries
gen InfState2007 = InfStatePP*Yr07
gen InfState2008 = InfStatePP*Yr08
gen InfState2009 = InfStatePP*Yr09
gen InfState2010 = InfStatePP*Yr10
gen InfState2011 = InfStatePP*Yr11
gen InfState2012 = InfStatePP*Yr12
gen InfState2013 = InfStatePP*Yr13
gen Interact = Pov * FRL

/*---------------------------*/
* Summaries
/*---------------------------*/
univar alltested
univar Mem
univar allp
univar InfTotPPE
univar InfFedPPE
univar InfStatePPE
univar InfTaxPPE
xtsum allp LInfStatePPE Pov FRL Day

bys Yr: sum Mem, detail
bys Yr: sum InfStatePPE, detail

*Distinct
*bys Yr: distinct Dist

*Membership
bys Yr: sum Mem
bys Yr: sum Mem if DCount == 1

*Mem by IQR1
bys Yr: sum Mem if MemIQR1 == 1
bys Yr: sum Mem if MemIQR1 == 1 & DCount == 1
bys Yr: sum Mem if MemIQR1 == 1 & RegCount == 1
*Mem by IQR2
bys Yr: sum Mem if MemIQR2 == 1
bys Yr: sum Mem if MemIQR2 == 1 & DCount == 1
bys Yr: sum Mem if MemIQR2 == 1 & RegCount == 1
*Mem by IQR3
bys Yr: sum Mem if MemIQR3 == 1
bys Yr: sum Mem if MemIQR3 == 1 & DCount == 1
bys Yr: sum Mem if MemIQR3 == 1 & RegCount == 1
*Mem by IQR4
bys Yr: sum Mem if MemIQR4 == 1
bys Yr: sum Mem if MemIQR4 == 1 & DCount == 1
bys Yr: sum Mem if MemIQR4 == 1 & RegCount == 1


*InfState
bys Yr: sum InfState
*InfState by IQR1
bys Yr: sum InfState if MemIQR1 == 1
bys Yr: sum InfState if MemIQR1 == 1 & DCount == 1
bys Yr: sum InfState if MemIQR1 == 1 & RegCount == 1
*InfState by IQR2
bys Yr: sum InfState if MemIQR2 == 1
bys Yr: sum InfState if MemIQR2 == 1 & DCount == 1
bys Yr: sum InfState if MemIQR2 == 1 & RegCount == 1
*InfState by IQR3
bys Yr: sum InfState if MemIQR3 == 1
bys Yr: sum InfState if MemIQR3 == 1 & DCount == 1
bys Yr: sum InfState if MemIQR3 == 1 & RegCount == 1
*InfState by IQR4
bys Yr: sum InfState if MemIQR4 == 1
bys Yr: sum InfState if MemIQR4 == 1 & DCount == 1
bys Yr: sum InfState if MemIQR4 == 1 & RegCount == 1

*InfStatePPE
bys Yr: sum InfStatePPE
bys Yr: sum InfStatePPE if MemIQR1 == 1 & DCount == 1
bys Yr: sum InfStatePPE if MemIQR1 == 1 & RegCount == 1
*InfStatePPE by IQR1
bys Yr: sum InfStatePPE if MemIQR1 == 1
bys Yr: sum InfStatePPE if MemIQR1 == 1 & DCount == 1
bys Yr: sum InfStatePPE if MemIQR1 == 1 & RegCount == 1
*InfStatePPE by IQR2
bys Yr: sum InfStatePPE if MemIQR2 == 1
bys Yr: sum InfStatePPE if MemIQR2 == 1 & DCount == 1
bys Yr: sum InfStatePPE if MemIQR2 == 1 & RegCount == 1
*InfStatePPE by IQR3
bys Yr: sum InfStatePPE if MemIQR3 == 1
bys Yr: sum InfStatePPE if MemIQR3 == 1 & DCount == 1
bys Yr: sum InfStatePPE if MemIQR3 == 1 & RegCount == 1
*InfStatePPE by IQR4
bys Yr: sum InfState if MemIQR4 == 1
bys Yr: sum InfStatePPE if MemIQR4 == 1 & DCount == 1
bys Yr: sum InfStatePPE if MemIQR4 == 1 & RegCount == 1

*AllP
bys Yr: sum allp
bys Yr: sum allp if DCount == 1
bys Yr: sum allp if RegCount == 1
*AllP by IQR1
bys Yr: sum allp if MemIQR1 == 1
bys Yr: sum allp if MemIQR1 == 1 & DCount == 1
bys Yr: sum allp if MemIQR1 == 1 & RegCount == 1
*AllP by IQR2
bys Yr: sum allp if MemIQR2 == 1
bys Yr: sum allp if MemIQR2 == 1 & DCount == 1
bys Yr: sum allp if MemIQR2 == 1 & RegCount == 1
*AllP by IQR3
bys Yr: sum allp if MemIQR3 == 1
bys Yr: sum allp if MemIQR3 == 1 & DCount == 1
bys Yr: sum allp if MemIQR3 == 1 & RegCount == 1
*AllP by IQR4
bys Yr: sum allp if MemIQR4 == 1
bys Yr: sum allp if MemIQR4 == 1 & DCount == 1
bys Yr: sum allp if MemIQR4 == 1 & RegCount == 1

*Pass
bys Yr: sum Pass
bys Yr: sum Pass if DCount == 1
bys Yr: sum Pass if RegCount == 1
*AllP by IQR1
bys Yr: sum Pass if MemIQR1 == 1
bys Yr: sum Pass if MemIQR1 == 1 & DCount == 1
bys Yr: sum Pass if MemIQR1 == 1 & RegCount == 1
*AllP by IQR2
bys Yr: sum Pass if MemIQR2 == 1
bys Yr: sum Pass if MemIQR2 == 1 & DCount == 1
bys Yr: sum Pass if MemIQR2 == 1 & RegCount == 1
*AllP by IQR3
bys Yr: sum Pass if MemIQR3 == 1
bys Yr: sum Pass if MemIQR3 == 1 & DCount == 1
bys Yr: sum Pass if MemIQR3 == 1 & RegCount == 1
*AllP by IQR4
bys Yr: sum Pass if MemIQR4 == 1
bys Yr: sum Pass if MemIQR4 == 1 & DCount == 1
bys Yr: sum Pass if MemIQR4 == 1 & RegCount == 1

/*---------------------------*/
*Results
/*---------------------------*/
* Correlations
pwcorr Pass allp InfTotPPE InfStatePPE InfLclPPE Pov Pov517Prop FRL FRLProp Mem malep femalep aianp asianp bafamp nhopip whitep hisplatp, obs
corr InfExp allp malep femalep aianp asianp bafamp nhopip whitep hisplatp Pov517Prop FRLProp

* Set Panel
xtset cohort Yr

* Base Model
xtreg Pass LInfStatePPE Pov517Prop FRLProp Day,fe
xtreg Fail LInfStatePPE Pov FRL Day,fe
xtreg allp LInfStatePPE Pov FRL Day,fe
xtreg allp LInfStatePPE Pov FRL Day i.Yr i.Grade,fe
xtreg allp LInfStatePPE Pov FRL Day L1.LInfStatePPE L2.LInfStatePPE L3.LInfStatePPE L4.LInfStatePPE L5.LInfStatePPE, fe
xtreg allp LInfStatePPE Pov FRL Day L1.LInfStatePPE, fe
xtreg allp LInfStatePPE Interact Day,fe
xtreg allp LInfStatePPE Pov FRL Interact Day,fe
xtreg allp LInfStatePPE Pov517Prop Day,fe
xtreg allp LInfStatePPE FRLProp Day,fe

*Base Test For Pov or FRL
quietly xtreg allp LInfStatePPE Pov517Prop FRLProp Day,fe
estimates store Base, title(Model 1)
quietly xtreg allp LInfStatePPE Pov517Prop Day,fe
estimates store Pov, title(Model 2)
quietly xtreg allp LInfStatePPE FRLProp Day,fe
estimates store FRL, title(Model 3)
estout Base Pov FRL, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))
*Choose FRL based on P value, F stat, and distribution


*Regressions
/* NOTE: Utilizing 'alltested' instead of 'Mem' for averaging spending by pupil
leads to results showing money moves students to scoring lower. Using 'Mem' for
averaging spending by pupil leads to results showing money moves students to
scoring higher. WHY!? */
reg allp LInfStatePPE Pov FRL Day
hettest LInfStatePPE Pov FRL Day
*Null hypothesis of homoskedasticity is rejected (the data is heteroskedastic)
reg Pass LInfStatePPE Pov FRL Day
hettest LInfStatePPE Pov FRL Day
*Null hypothesis of homoskedasticity is rejected (the data is heteroskedastic)

quietly xtreg allp LInfStatePPE Pov FRL Day,fe
estimates store Proficient, title(Model 1)
quietly xtreg Pass LInfStatePPE Pov FRL Day,fe
estimates store Pass, title(Model 2)
quietly xtreg Fail LInfStatePPE Pov FRL Day,fe
estimates store Fail, title(Model 3)
quietly xtreg Pass LInfStatePPE Pov FRL Day L1.LInfStatePPE L2.LInfStatePPE L3.LInfStatePPE L4.LInfStatePPE,fe
estimates store Lag, title(Model 4)
estout Proficient Pass Fail Lag, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))

quietly xtreg allp LInfTotPPE, fe
estimates store m1, title(Model 1)
quietly xtreg allp LInfStatePPE, fe
estimates store m2, title(Model 2)
quietly xtreg allp LInfFedPPE, fe
estimates store m3, title(Model 3)
quietly xtreg allp LInfStatePPE Pov, fe
estimates store m4, title(Model 4)
quietly xtreg allp LInfFedPPE Pov, fe
estimates store m5, title(Model 5)
estout m1 m2 m3 m4 m5, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))

quietly xtreg allbb InfTotPPE, fe
estimates store m1, title(Model 1)
quietly xtreg allbb InfStatePPE, fe
estimates store m2, title(Model 2)
quietly xtreg allbb InfFedPPE, fe
estimates store m3, title(Model 3)
quietly xtreg allbb InfStatePPE Pov, fe
estimates store m4, title(Model 4)
quietly xtreg allbb InfFedPPE Pov, fe
estimates store m5, title(Model 5)
estout m1 m2 m3 m4 m5, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))
	
quietly xtreg alla InfTotPPE, fe
estimates store alla, title(Model 1)
quietly xtreg allp InfTotPPE, fe
estimates store allp, title(Model 2)
quietly xtreg allb InfTotPPE, fe
estimates store allb, title(Model 3)
quietly xtreg allbb InfTotPPE, fe
estimates store allbb, title(Model 4)
estout alla allp allb allbb, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))

quietly xtreg alla InfStatePPE, fe
estimates store alla, title(Model 1)
quietly xtreg allp InfStatePPE, fe
estimates store allp, title(Model 2)
quietly xtreg allb InfStatePPE, fe
estimates store allb, title(Model 3)
quietly xtreg allbb InfStatePPE, fe
estimates store allbb, title(Model 4)
estout alla allp allb allbb, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))
	
quietly xtreg alla InfFedPPE, fe
estimates store alla, title(Model 1)
quietly xtreg allp InfFedPPE, fe
estimates store allp, title(Model 2)
quietly xtreg allb InfFedPPE, fe
estimates store allb, title(Model 3)
quietly xtreg allbb InfFedPPE, fe
estimates store allbb, title(Model 4)
estout alla allp allb allbb, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))

quietly xtreg allp InfTotPPE FRL Day Pov, fe
estimates store Model_1, title(Model 1)
quietly xtreg allp InfStatePPE FRL Day Pov, fe
estimates store Model_2, title(Model 2)
quietly xtreg allp InfFedPPE FRL Day Pov, fe
estimates store Model_3, title(Model 3)
estout Model_1 Model_2 Model_3, cells(b(star fmt(6)) se(par fmt(2)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))
	
/*
sort newid year
xtreg sumnl num_uadded, fe
estimates store m1, title(Model 1)
xtreg sumnl L1.sumnl num_uadded, fe
estimates store m2, title(Model 2)
xtreg sumnl L2.sumnl num_uadded, fe
estimates store m3, title(Model 3)
xtreg sumnl L3.sumnl num_uadded, fe
estimates store m4, title(Model 4)
xtreg sumnl L1.sumnl L2.sumnl L3.sumnl num_uadded, fe
estimates store m5, title(Model 5)
estout m1 m2 m3 m4 m5, cells(b(star fmt(5)) se(par fmt(2)))   ///
    legend label varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC)) */

/*---------------------------*/
* Figures
/*---------------------------*/
*gladder InfStatePPE, normal
gen OSQInfStatePPE = 1 / (InfStatePPE)^2
ladder InfStatePPE
xtreg allp OSQInfStatePPE 
* How do I interpret this 1/((x)^2) ?
kdensity OSQInfStatePPE, normal
kdensity LInfState, normal
kdensity InfStatePPE, normal
kdensity LInfStatePPE, normal
kdensity allp, normal
kdensity Pov517Prop, normal
kdensity FRLProp, normal

scatter LInfStatePPE Yr
scatter LInfStatePPE Yr if MemIQR1 == 1
scatter LInfStatePPE Yr if MemIQR2 == 1
scatter LInfStatePPE Yr if MemIQR3 == 1
scatter LInfStatePPE Yr if MemIQR4 == 1

twoway (scatter InfStatePPE Yr) ///
(lfit InfStatePPE Yr) ///
(lfit InfStatePPE Yr if MemIQR1 == 1) ///
(lfit InfStatePPE Yr if MemIQR2 == 1) ///
(lfit InfStatePPE Yr if MemIQR3 == 1) ///
(lfit InfStatePPE Yr if MemIQR4 == 1), ///
ytitle("Inflated 2013 Dollars") ///
xtitle("Year") ///
legend(lab(2 "Average InfStatePPE") ///
lab(3 "Average InfStatePPE IQR1") ///
lab(4 "Average InfStatePPE IQR2") ///
lab(5 "Average InfStatePPE IQR3") ///
lab(6 "Average InfStatePPE IQR4"))

gen DenMem1 = Mem * MemIQR1 if !missing(MemIQR1)
gen DenMem2 = Mem * MemIQR2 if !missing(MemIQR2)
gen DenMem3 = Mem * MemIQR3 if !missing(MemIQR3)
gen DenMem4 = Mem * MemIQR4 if !missing(MemIQR4)
kdensity DenMem1, normal
kdensity DenMem2, normal
kdensity DenMem3, normal
kdensity DenMem4, normal
	
/* Loucks Work
xtreg allp InfTotPPE, fe
xtreg allp State, fe
xtreg allp Fed, fe
xtreg allp NonLclExp, fe
xtreg allp InfStatePPE, fe
xtreg alla InfStatePPE, fe
xtreg allbb InfStatePPE, fe*/

/* Hausman Tests
http://dss.princeton.edu/online_help/stats_packages/stata/panel.htm
xtreg allp InfTotPPE FRL Day Pov, fe
estimates store fixed
xtreg allp InfTotPPE FRL Day Pov, re
estimates store random
hausman fixed ., sigmamore*/

/* Mundlak Tests
http://blog.stata.com/2015/10/29/fixed-effects-or-random-effects-the-mundlak-approach/ */

*Final Models
xtreg allp LInfStatePPE FRLProp Day,fe
xtreg allp LInfStatePPE LInfLclPPE FRLProp Day, fe
xtreg Pass LInfStatePPE LInfLclPPE FRLProp Day, fe
xtreg Pass LInfStatePPE LInfLclPPE LInfFedPPE FRLProp Day, fe
xtreg Pass LInfStatePPE LInfLclPPE FRLProp Day L1.LInfStatePPE L2.LInfStatePPE L3.LInfStatePPE, fe

quietly xtreg allp LInfStatePPE FRLProp Day, fe
estimates store AllP, title(Model 1)
quietly xtreg allp LInfStatePPE LInfLclPPE FRLProp Day, fe
estimates store AllPLcl, title(Model 2)
quietly xtreg Pass LInfStatePPE LInfLclPPE FRLProp Day, fe
estimates store Pass, title(Model 3)
quietly xtreg Pass LInfStatePPE LInfLclPPE FRLProp Day L1.LInfStatePPE L2.LInfStatePPE L3.LInfStatePPE, fe
estimates store PassLag, title(Model 4)
quietly xtreg Pass LInfStatePPE LInfFedPPE FRLProp Day L1.LInfStatePPE L2.LInfStatePPE L3.LInfStatePPE, fe
estimates store PassFed, title(Model 5)
estout AllP AllPLcl Pass PassLag PassFed, cells(b(star fmt(5)) se(par fmt(3)))   ///
    legend varlabels(_cons constant)               ///
    stats(r2 df_r bic, fmt(3 0 1) label(R-sqr dfres BIC))
