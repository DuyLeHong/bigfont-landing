# -*- coding: utf-8 -*-
gl('cs',
'''
T: Velikost písma a velikost zobrazení v Androidu: jaký je rozdíl a co změnit?
D: Velikost písma, velikost zobrazení, tučný text a zvětšení usnadňují čtení na telefonu s Androidem, ale každé funguje jinak. Tento průvodce vysvětluje, co každé nastavení mění, kdy ho použít a jak překonat vestavěný limit.
A: Velikost písma mění jen text. Velikost zobrazení zvětší všechno: text, ikony, tlačítka i obrázky. Zvětšení na chvíli přiblíží část obrazovky. Pokud se slova špatně čtou, zvyšte nejdřív velikost písma. Pokud se špatně trefujete i do tlačítek, zvyšte také velikost zobrazení. Pokud je i největší písmo stále malé, bezplatná aplikace Big Font ho zvětší až na 1000 %.
H: Co mění velikost písma
P: Velikost písma je nastavení, které potřebuje většina lidí. Zvětší písmena ve zprávách, kontaktech, e-mailu, nastavení a ve všech aplikacích, které respektují systémové nastavení, zatímco ikony a obrázky zůstanou stejné. Protože roste jen text, rozvržení aplikací se nemění, jen se pohodlněji čte.
P: Najdete ji v Nastavení v části Displej, obvykle pod názvem Velikost písma nebo Velikost a styl písma. Posuvník se zastaví na maximu, které určuje Android: 200 % v Androidu 14 a novějším a přibližně 130 % ve starších verzích. Někteří výrobci přidávají jeden nebo dva stupně, ale pro mnoho slabozrakých je strop stále nízko.
H: Co mění velikost zobrazení
P: Velikost zobrazení, na telefonech Samsung nazývaná Přiblížení obrazovky, mění měřítko celého rozhraní. Zvětší se text, ale také ikony, tlačítka, klávesnice a obrázky. Pomáhá, když jsou problémem malé dotykové plochy, například když často trefíte špatnou klávesu.
P: Cenou je místo. Při velké velikosti zobrazení se na obrazovku vejde méně obsahu, takže víc posouváte, a některé aplikace přejdou na stísněné rozvržení. Většina telefonů nabízí jen tři nebo čtyři stupně, takže skutečně větší písmo nenahradí.
H: Co dělá tučný text a vysoký kontrast
P: Tučný text zesílí každé písmeno a text s vysokým kontrastem přidá kolem slov obrys nebo výraznější barvu. Ani jedno text nezvětší, ale tenká šedá písmena jsou mnohem zřetelnější, zvlášť venku. Nezabírají místo na obrazovce, takže se je vyplatí zapnout spolu s větším písmem.
H: Co dělá zvětšení
P: Zvětšení je dočasné přiblížení. Po zapnutí v Nastavení v části Přístupnost klepnete na zkratku nebo třikrát na obrazovku a telefon obraz přiblíží jako lupa. Poté se posouváte tažením dvěma prsty. Hodí se pro občasný drobný detail, třeba popisek fotky nebo název ulice na mapě.
P: Pro každodenní čtení je únavné, protože zvětšený výřez musíte posouvat sem a tam, abyste sledovali každý řádek. Pokud zvětšení potřebujete každý den, máte příliš malé písmo.
H: Které nastavení změnit?
L: Text je příliš malý, ale tlačítka jsou v pořádku: zvyšte velikost písma.
L: Text i tlačítka jsou příliš malé: zvyšte velikost písma i velikost zobrazení.
L: Písmena vypadají tenká nebo bledá: zapněte tučný text a text s vysokým kontrastem.
L: Potřebujete jen vidět drobný detail: použijte zvětšení.
L: Maximální velikost písma nestačí: použijte Big Font a limit překonejte.
H: Jak překonat maximální velikost písma
P: Big Font je bezplatná aplikace pro Android, která nastaví systémovou velikost písma na libovolnou hodnotu od 100 % do 1000 %. Funguje ve všech aplikacích, nevyžaduje root a před použitím ukáže náhled. Obsahuje také třicetisekundový test zraku, který navrhne pohodlnou velikost.
S: Nainstalujte Big Font :: Stáhněte si ji zdarma z Google Play a otevřete ji.
S: Povolte změnu nastavení systému :: Android se na to zeptá jen jednou. Zapněte přepínač a vraťte se do aplikace.
S: Vyberte velikost :: Udělejte si test zraku, vyberte stupeň ze seznamu nebo zadejte vlastní procento a podívejte se na náhled.
S: Klepněte na Použít :: Nová velikost se okamžitě projeví ve všech aplikacích, které respektují systémovou velikost písma.
P: Začněte s mírnou hodnotou, například 150 % nebo 200 %, a používejte ji jeden den. Velmi velké velikosti mohou v některých aplikacích text oříznout, proto zvyšujte postupně a menší velikost nastavte jen pro tyto aplikace.
H: Časté dotazy
Q: Je velikost písma totéž co velikost zobrazení? :: Ne. Velikost písma mění jen text. Velikost zobrazení mění celé rozhraní včetně ikon a tlačítek.
Q: Proč některé aplikace moji velikost písma ignorují? :: Některé aplikace, hlavně hry a aplikace s vlastním vzhledem, používají pevné velikosti textu a neřídí se systémovým nastavením. Velikost zobrazení nebo zvětšení v nich přesto funguje.
Q: Zpomalí větší písmo telefon nebo spotřebuje víc baterie? :: Ne. Velikost písma je jen nastavení zobrazení. Na rychlost ani výdrž baterie nemá vliv.
Q: Mohu změnu vrátit zpět? :: Ano. Posuňte posuvník v Nastavení zpět, nebo v Big Fontu klepněte na reset a okamžitě se vrátíte na 100 %.
''',
'''
T: Jak v Androidu nastavit jinou velikost písma pro každou aplikaci
D: Android má jen jednu velikost písma pro celý telefon. Tento průvodce ukazuje, jak dát každé aplikaci vlastní velikost, například velký text v aplikaci pro zprávy a běžný text v mapách, pomocí bezplatné aplikace Big Font.
A: Android sám neumí nastavit velikost písma pro jednotlivé aplikace: systémová velikost písma platí pro celý telefon. Chcete-li používat různé velikosti, nainstalujte si bezplatnou aplikaci Big Font, zapněte funkci velikosti podle aplikace a pro každou požadovanou aplikaci zvolte procento. Big Font pak velikost automaticky přepne pokaždé, když některou z těchto aplikací otevřete.
H: Proč jedna velikost nevyhovuje všem aplikacím
P: Aplikace jsou navržené velmi rozdílně. Aplikace pro zprávy je téměř samý text, takže velké písmo čtení zpříjemní. Bankovní, mapová nebo nákupní aplikace vměstná na jednu obrazovku spoustu čísel a tlačítek a stejné velké písmo může text vytlačit za okraj nebo zakrýt tlačítka.
P: Proto lidé, kteří potřebují velký text, často skončí u kompromisu: u písma, které je na čtení zpráv příliš malé, protože větší rozbije jednu nebo dvě aplikace. Vlastní velikost pro každou aplikaci tento kompromis odstraní.
H: Co nabízí samotný Android
P: V Nastavení můžete změnit velikost písma a velikost zobrazení, ale obojí platí všude. Novější verze Androidu umožňují zvolit jazyk pro jednotlivou aplikaci, ale obdobná možnost pro velikost textu chybí. Některé aplikace mají vlastní nastavení, třeba velikost písma ve WhatsAppu nebo přiblížení textu v Chromu, ale každé funguje jen uvnitř dané aplikace a je třeba je nastavit jedno po druhém.
H: Jak nastavit velikost podle aplikace pomocí Big Fontu
S: Nainstalujte Big Font :: Stáhněte si ji zdarma z Google Play. Funguje v Androidu 7.0 a novějším a nevyžaduje root.
S: Zvolte obecnou velikost :: Vyberte velikost písma, kterou chcete pro celý telefon, a klepněte na Použít. Až se Android zeptá, povolte aplikaci měnit nastavení systému.
S: Zapněte velikost podle aplikace :: Otevřete funkci podle aplikace a na výzvu povolte službu přístupnosti Big Fontu. Aplikace ji používá jen k tomu, aby věděla, která aplikace je otevřená.
S: Vyberte aplikaci a velikost :: Vyberte aplikaci ze seznamu a nastavte jí vlastní procento. Zopakujte to pro každou aplikaci, která potřebuje jinou velikost.
S: Používejte telefon jako obvykle :: Když některou z těchto aplikací otevřete, text se přepne na její velikost. Když ji opustíte, vrátí se obecná velikost.
H: Velikosti, které se v praxi osvědčují
P: Dokonalé číslo neexistuje, protože zrak i displeje se liší, ale tyto výchozí hodnoty pomohou. Po dni používání je dolaďte.
L: Chatovací aplikace a aplikace pro zprávy: velká velikost, například 160 % až 200 %, protože jde téměř jen o text.
L: E-mailové a čtecí aplikace: střední až velká velikost, například 140 % až 160 %.
L: Prohlížeče: střední velikost, například 120 % až 140 %, protože webové stránky mají i vlastní přiblížení.
L: Bankovní, mapové a nákupní aplikace: menší velikost, například 100 % až 120 %, aby se tabulky a tlačítka stále vešly.
H: Proč Big Font potřebuje službu přístupnosti
P: Aby mohl Big Font přepnout velikost ve správný okamžik, musí vědět, která aplikace je v popředí. V Androidu je spolehlivým způsobem, jak to zjistit, služba přístupnosti. Big Font ji používá pouze pro tuto volitelnou funkci. Neshromažďuje ani nesdílí to, co vidíte nebo píšete, a službu můžete kdykoli vypnout v Nastavení v části Přístupnost. Všechny ostatní funkce aplikace fungují i bez ní.
H: Tipy a řešení potíží
L: Pokud se velikost po otevření aplikace nezmění, zkontrolujte, zda je služba přístupnosti stále zapnutá. Některé telefony ji po aktualizaci nebo restartu vypnou.
L: Na telefonech s agresivním spořičem baterie povolte Big Fontu běh na pozadí, aby přepnutí zůstalo okamžité.
L: Pokud některá obrazovka aplikace vypadá rozbitě, snižte velikost jen pro tuto aplikaci a ostatní ponechte beze změny.
L: Chcete-li se vrátit k jedné velikosti, funkci podle aplikace vypněte. Obecná velikost zůstane zachována.
H: Časté dotazy
Q: Umí Android nastavit velikost písma podle aplikace bez další aplikace? :: Ne. Systémová velikost písma platí pro všechny aplikace. Vlastní nastavení textu mají jen některé.
Q: Je funkce velikosti podle aplikace zdarma? :: Ano. Je součástí Big Fontu, který je ke stažení zdarma a zobrazuje reklamy.
Q: Funguje na telefonech Samsung, Xiaomi, OPPO a dalších značek? :: Ano. Funguje na telefonech a tabletech s Androidem od hlavních značek, včetně skládacích, s Androidem 7.0 nebo novějším.
Q: Je bezpečné službu přístupnosti povolit? :: Big Font používá službu jen ke zjištění otevřené aplikace pro tuto funkci a obsah obrazovky neshromažďuje ani nesdílí. Můžete ji kdykoli vypnout.
''',
'''
T: Je text v telefonu příliš malý? 9 způsobů, jak usnadnit čtení na telefonu s Androidem
D: Kompletní průvodce, jak udělat telefon s Androidem šetrnější k očím: větší a tučnější text, větší tlačítka, lepší kontrast, tmavý motiv, přiblížení, čtení nahlas a lupa na drobné tištěné písmo.
A: Chcete-li si na telefonu s Androidem usnadnit čtení, nejdřív zvyšte velikost písma, pak zapněte tučný text a vysoký kontrast, zvyšte velikost zobrazení, pokud se špatně trefujete do tlačítek, a používejte tmavý motiv s příjemným jasem, abyste omezili oslnění. Pokud je i největší vestavěné písmo stále malé, bezplatná aplikace Big Font ho zvětší až na 1000 % a přidá lupu s fotoaparátem, která čte tištěný text nahlas.
H: 1. Zvyšte velikost písma
P: Tato změna pomůže nejvíc. Otevřete Nastavení, přejděte do části Displej a posuňte posuvník Velikost písma doprava. Text ve zprávách, kontaktech, e-mailu a většině aplikací se okamžitě zvětší. Android se zastaví na 200 % ve verzi 14 a novější a přibližně na 130 % ve starších verzích.
H: 2. Překonejte vestavěné maximum
P: Pokud poslední stupeň posuvníku nestačí, nainstalujte si Big Font z Google Play. Nastaví velikost písma na libovolnou hodnotu od 100 % do 1000 % ve všech aplikacích, bez rootu, a třicetisekundový test zraku navrhne velikost, která vyhovuje vašim očím. Mnoha seniorům a slabozrakým připadá vestavěné maximum malé a tohle je nejjednodušší způsob, jak ho překonat.
H: 3. Zapněte tučný text a vysoký kontrast
P: Ve stejné nabídce Displej nebo Přístupnost zapněte Tučný text a Text s vysokým kontrastem. Písmena budou silnější a tmavší, což hodně pomáhá u tenkého šedého textu na bílém pozadí. Tyto možnosti nezabírají na obrazovce žádné místo navíc.
H: 4. Zvyšte velikost zobrazení
P: Velikost zobrazení, u Samsungu Přiblížení obrazovky, zvětší spolu s textem ikony, tlačítka a klávesnici. Použijte ji, když často minete klávesu nebo tlačítko, na které jste mířili. Zvyšujte po jednom stupni, protože na každé obrazovce bude vidět méně obsahu.
H: 5. Omezte oslnění tmavým motivem a jasem
P: Jasná bílá obrazovka unavuje oči, zvlášť večer. Tmavý motiv zobrazuje světlý text na tmavém pozadí a mnoha lidem s citlivýma očima připadá šetrnější. Nechte zapnutý adaptivní jas, aby se displej přizpůsoboval světlu v místnosti, a po setmění vyzkoušejte noční osvětlení nebo režim pohodlí očí.
H: 6. Dejte každé aplikaci vlastní velikost
P: Velikost, která je dokonalá v aplikaci pro zprávy, může být pro mapy nebo banku příliš velká. Díky funkci velikosti podle aplikace v Big Fontu můžete číst zprávy při 180 % a vše ostatní nechat na 120 %. Aplikace se přepne sama, když kteroukoli z nich otevřete.
H: 7. Přibližte si, když se potřebujete podívat zblízka
P: Zapněte Zvětšení v Nastavení v části Přístupnost. Zkratka nebo trojité klepnutí přiblíží libovolnou část obrazovky, což se hodí u fotek, map nebo aplikací, které velikost písma ignorují. V prohlížeči můžete také přiblížit roztažením prstů nebo zvýšit přiblížení textu v jeho nastavení.
H: 8. Nechte telefon, ať vám čte
P: Když jsou oči unavené, poslouchat je snazší než číst. Poslech vybraného textu v části Přístupnost přečte nahlas vše, na co na obrazovce klepnete. TalkBack jde dál a popisuje všechno, což pomáhá lidem, kteří obrazovku téměř nevidí.
H: 9. Použijte fotoaparát jako lupu na papír
P: Drobné písmo není jen v telefonu. Lupa v Big Fontu pomocí fotoaparátu zvětší štítky léků, účty a jídelní lístky až osmkrát, má svítilnu, tlačítko pro zmrazení obrazu a vysoký kontrast a umí číst tištěný text nahlas.
H: Rychlé nastavení za dvě minuty
S: Zvyšte velikost písma :: V Nastavení v části Displej posuňte posuvník velikosti písma nahoru, nebo použijte Big Font, pokud potřebujete víc než maximum.
S: Zapněte tučný text :: Ve stejné nabídce zapněte tučný text a text s vysokým kontrastem.
S: Zvolte tmavý motiv :: Zapněte tmavý motiv a adaptivní jas.
S: Přidejte zkratku :: Umístěte widget nebo dlaždici Rychlého nastavení Big Fontu na dosah, abyste velikost měnili jedním klepnutím.
H: Časté dotazy
Q: Jak v Androidu nejrychleji zvětšit text? :: Otevřete Nastavení, přejděte do části Displej a zvyšte velikost písma. Chcete-li víc než maximum, nainstalujte si Big Font a zvolte velikost až 1000 %.
Q: Jaká velikost písma je nejlepší pro seniory? :: Záleží na zraku a velikosti displeje. Začněte testem zraku v Big Fontu a přidejte jeden stupeň, pokud čtení stále vyžaduje úsilí.
Q: Je tmavý motiv opravdu lepší pro oči? :: Omezuje oslnění ve špatně osvětlených místnostech a mnoha lidem je příjemnější. Za denního světla se může tmavý text na světlém pozadí číst snáz, proto používejte to, co je vám nejpříjemnější.
Q: Fungují tato nastavení na každém telefonu s Androidem? :: Ano, i když se názvy nabídek u jednotlivých značek trochu liší. Když v aplikaci Nastavení vyhledáte velikost písma, dostanete se na správné místo.
''')
