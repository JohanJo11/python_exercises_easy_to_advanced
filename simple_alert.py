emri = input('Emri:')
mbiemri = input('Mbiemri:')
mosha = int(input('Mosha:'))
gjatesia = int(input('Gjatesia:'))
emri_i_kafshes = input('Emri i kafshes:')

if(emri[0].lower() == mbiemri[0].lower() and mosha >=20 <=35) and gjatesia>=190 and "g" in emri_i_kafshes or "G" in emri_i_kafshes:
    print("Te presim tek square 21")
else:
    print("Pershendetje, jemi jashte sherbimit!")



