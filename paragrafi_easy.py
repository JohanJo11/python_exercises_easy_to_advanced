paragrafi = "DTI ArmAndo është institucioni i parë i akredituar plotësisht për trajnim profesional që operon 100% online në Shqipëri. Misioni ynë është të përballemi me sfidat që paraqet arsimi në vend dhe të ndihmojmë individët dhe organizatat që duan të avancojnë në realitetin dixhital të sotëm. Drejtimet e studimit janë krijuar nga profesionistë të jashtëzakonshëm që punojnë në kompanitë më të njohura të vendit, duke ju mundësuar të ndërtoni një karrierë të sigurt në fushat e IT, Software Development, Design apo Business. Vlerat tona synojnë zhvillimin e njohurive praktike, fleksibilitetin dhe inovacionin, duke arritur të krijojmë profesionistë të përgatitur për tregun e punës, si në vend ashtu edhe në arenën ndërkombëtare. Mbani mend: profesioni është një pasaportë e përhershme që nuk njeh kufij. Kemi besim në potencialin tuaj ndaj bashkohuni me ne për të filluar një karrierë te sigurt në profesionet e së ardhmes."
def find_words_with_two_i(paragraph):
    words = paragraph.split()
    for word in words:
        # Normalize to lowercase and count 'i'
        if word.lower().count('i') == 2:
            print(word)
find_words_with_two_i(paragrafi)