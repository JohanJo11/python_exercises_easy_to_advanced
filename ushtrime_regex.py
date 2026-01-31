import re

fjali = "Sot po mesojme regex. Do te na duhet per te ardhmen. Behet nepermjet modulit re."
numra = "0677287199 0687287199 0697287199 0627287199 0637287199 0647287199"
fjale = "te"
u_gjet1 = re.findall(fjale, fjali)
celes = "r...x"
u_gjet2 = re.findall(celes,fjali)
celes2 = "06[79]7287199"              #kllapat katrore kerkojne numrat 7 dhe 9 tek variabla numra
u_gjet3 = re.findall(celes2,numra)
celes3 = "06.7287199"
u_gjet4 = re.findall(celes3,numra)    #pika kerkon me patjeter vetem 1 dhe vetem 1 karakter qe e zevendeson

numra2 = "456 4556 46 453 356"
celes4 = "45*6"                       #ylli kap karakterin para tij dhe kerkon te perseritet 0 ose me shume here
u_gjet6 = re.findall(celes4,numra2)
celes5 = "45?6"                       #pikepyetja kap karakterin para tij dhe kerkon te perseritet 0 max 1 here
u_gjet7 = re.findall(celes5,numra2)
celes6 = "45+6"                       #plusi kap karakterin para tij dhe kerkon te perseritet 1 ose me shume here
u_gjet8 = re.findall(celes6,numra2)
celes7 = "45{2}6"                       #{} kap karakterin para tij dhe kerkon te perseritet sa here e percaktojme ne
u_gjet9 = re.findall(celes7,numra2)

#a-z 0-9 A-Z_. * @ 3++a-z  . 2+a-z
email = "someone@gmail.com someone?@gmail.com someone.m@gmail.com so_meone?@gmail.com"
celes_email = r"[a-z0-9A-Z\._]+@[a-zA-Z\.-]+\.[a-zA-Z]{2,}"
u_gjet_emaili = re.findall(celes_email,email)

passwords = ["Franci!3", "armando2", "rei", "JOHAN", "prove123!BBBBBBBBBB"]



#print(u_gjet)
#print(u_gjet2)
#print(u_gjet3)
#print(u_gjet4)
#print(u_gjet5)
#print(u_gjet6)
#print(u_gjet7)
#print(u_gjet8)
#print(u_gjet9)
#print(u_gjet_emaili)