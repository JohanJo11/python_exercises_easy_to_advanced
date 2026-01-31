paragrafi = "DTI ArmAndo është institucioni i parë i akredituar plotësisht për trajnim profesional që operon 100% online në Shqipëri. Misioni ynë është të përballemi me sfidat që paraqet arsimi në vend dhe të ndihmojmë individët dhe organizatat që duan të avancojnë në realitetin dixhital të sotëm. Drejtimet e studimit janë krijuar nga profesionistë të jashtëzakonshëm që punojnë në kompanitë më të njohura të vendit, duke ju mundësuar të ndërtoni një karrierë të sigurt në fushat e IT, Software Development, Design apo Business. Vlerat tona synojnë zhvillimin e njohurive praktike, fleksibilitetin dhe inovacionin, duke arritur të krijojmë profesionistë të përgatitur për tregun e punës, si në vend ashtu edhe në arenën ndërkombëtare. Mbani mend: profesioni është një pasaportë e përhershme që nuk njeh kufij. Kemi besim në potencialin tuaj ndaj bashkohuni me ne për të filluar një karrierë te sigurt në profesionet e së ardhmes."

i=0                                   #i eshte iteratori kryesor i paragrafit
j=0                                   #j eshte iteratori i cdo fjale    
fjala= ""                             #fjala ===> mbledh shkronjat dhe formon fjale
fjalet=[]                             #fjalet ===> lista ku do ruhen fjalet                             
while i<len(paragrafi):               # bredhim paragrafin 
    if ("a"<= paragrafi[i] <="z") or ("A"<= paragrafi[i] <="Z") or paragrafi[i] in ["ë","Ë","ç"]: #kontrollon nese shkronjat te paragrafi jane lowercase,uppercase ose special character
        fjala+=paragrafi[i]                                                                       #nese po i thote shtoje shkronjen te fjala=""
    else:                                                                                         
        if fjala !="":                                                                            #kontrollon nese fjala nuk eshte bosh
            fjalet+=[fjala]                                                                       #shton fjalen tek lista fjalet
            fjala=""                                                                              #reseton stringun fjale ne empty per te krijuar fjalen tjeter
    i+=1                                                                                          #levizim tek shkronja tjeter ne paragraf.Vazhdon loopi
while j<len(fjalet):                                                                              #bredh listen me fjale                                                           
    fjala=fjalet[j]                                                                               #selekton fjalen me index j ne lista [fjalet]
    shuma=0                                                                                       #counteri i rasteve ku do gjejme fjalet me shkronjen "i"
    i=0                                                                                           #reset iteratori ne menyre qe te nise loopi nga shkronja e pare e fjales se gjetur
    while i<len(fjala):                                                                           #bredhim fjalen per te gjetur nr e shkronjave "i"
        if fjala[i]=="i":                                                                         #nese po
            shuma+=1                                                                              #rrisim counterin e "i" me 1          
        i+=1                                                                                      #kalojme tek karakteri tjeter
    if shuma>=2:                                                                                  #nese shuma eshte me e madhe sesa 2 pra nese kemi me shume se 2 "i"
        print(fjala)                                                                              #printo fjalen
    j+=1                                                                                          #ec te fjala tjeter

        
            





    