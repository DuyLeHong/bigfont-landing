# -*- coding: utf-8 -*-
gl('hr',
'''
T: Veličina fonta i veličina prikaza na Androidu: u čemu je razlika i što promijeniti?
D: Veličina fonta, veličina prikaza, podebljani tekst i povećanje olakšavaju čitanje na Android telefonu, ali svako radi nešto drugo. Ovaj vodič objašnjava što koja postavka mijenja, kada je koristiti i kako prijeći ugrađeno ograničenje.
A: Veličina fonta mijenja samo tekst. Veličina prikaza povećava sve: tekst, ikone, gumbe i slike. Povećanje nakratko približi dio zaslona. Ako se riječi teško čitaju, najprije povećajte veličinu fonta. Ako je teško pogoditi i gumbe, povećajte i veličinu prikaza. Ako je i najveći font još uvijek premalen, besplatna aplikacija Big Font podiže ga do 1000 %.
H: Što mijenja veličina fonta
P: Veličina fonta postavka je koja treba većini ljudi. Povećava slova u porukama, kontaktima, e-pošti, postavkama i svim aplikacijama koje poštuju postavku sustava, dok ikone i slike ostaju iste. Budući da raste samo tekst, raspored aplikacija ostaje isti, samo je čitanje ugodnije.
P: Naći ćete je u Postavkama, u odjeljku Zaslon, obično pod nazivom Veličina fonta ili Veličina i stil fonta. Klizač staje na maksimumu koji određuje Android: 200 % na Androidu 14 i novijem te oko 130 % na starijim verzijama. Neki proizvođači dodaju jedan ili dva stupnja, ali mnogim slabovidnim osobama strop je i dalje nizak.
H: Što mijenja veličina prikaza
P: Veličina prikaza, koja se na Samsung telefonima zove Zumiranje zaslona, mijenja mjerilo cijelog sučelja. Tekst postaje veći, a s njim i ikone, gumbi, tipkovnica i slike. Pomaže kada su problem mala područja dodira, primjerice ako često pogodite pogrešnu tipku.
P: Cijena je prostor. Uz veliku veličinu prikaza na zaslon stane manje sadržaja pa više pomičete, a neke aplikacije prelaze na skučen raspored. Većina telefona nudi samo tri ili četiri stupnja, pa ne može zamijeniti stvarno veći font.
H: Što rade podebljani tekst i visoki kontrast
P: Podebljani tekst zadeblja svako slovo, a tekst visokog kontrasta dodaje obrub ili jaču boju oko riječi. Nijedno ne povećava tekst, ali tanka siva slova puno se bolje vide, osobito na otvorenom. Ne zauzimaju prostor na zaslonu, pa ih vrijedi uključiti zajedno s većim fontom.
H: Što radi povećanje
P: Povećanje je privremeni zum. Nakon što ga uključite u Postavkama, u odjeljku Pristupačnost, dodirnete prečac ili triput dodirnete zaslon i telefon približi sliku poput povećala. Zatim se pomičete povlačenjem s dva prsta. Idealno je za povremeni sitni detalj, poput opisa fotografije ili naziva ulice na karti.
P: Za svakodnevno čitanje je zamorno jer povećani prikaz morate pomicati lijevo-desno kako biste pratili svaki redak. Ako vam povećanje treba svaki dan, veličina fonta vam je premala.
H: Koju postavku promijeniti?
L: Tekst je premalen, ali gumbi su u redu: povećajte veličinu fonta.
L: I tekst i gumbi su premaleni: povećajte veličinu fonta i veličinu prikaza.
L: Slova izgledaju tanko ili blijedo: uključite podebljani tekst i tekst visokog kontrasta.
L: Trebate vidjeti samo sitan detalj: upotrijebite povećanje.
L: Najveća veličina fonta nije dovoljna: upotrijebite Big Font da prijeđete ograničenje.
H: Kako prijeći najveću veličinu fonta
P: Big Font je besplatna Android aplikacija koja veličinu fonta sustava postavlja na bilo koju vrijednost između 100 % i 1000 %. Radi u svim aplikacijama, ne treba root i prikazuje pregled prije primjene. Sadrži i test vida od 30 sekundi koji predlaže ugodnu veličinu.
S: Instalirajte Big Font :: Preuzmite je besplatno s Google Playa i otvorite.
S: Dopustite izmjenu postavki sustava :: Android to traži samo jednom. Uključite prekidač i vratite se u aplikaciju.
S: Odaberite veličinu :: Napravite test vida, odaberite razinu s popisa ili upišite vlastiti postotak pa pogledajte pregled.
S: Dodirnite Primijeni :: Nova veličina odmah se pojavljuje u svim aplikacijama koje poštuju veličinu fonta sustava.
P: Počnite s umjerenom vrijednošću, poput 150 % ili 200 %, i koristite je jedan dan. Vrlo velike veličine mogu odrezati tekst u nekim aplikacijama, stoga povećavajte postupno i manju veličinu postavite samo za te aplikacije.
H: Česta pitanja
Q: Je li veličina fonta isto što i veličina prikaza? :: Nije. Veličina fonta mijenja samo tekst. Veličina prikaza mijenja cijelo sučelje, uključujući ikone i gumbe.
Q: Zašto neke aplikacije zanemaruju moju veličinu fonta? :: Nekoliko aplikacija, uglavnom igre i aplikacije s vlastitim dizajnom, koristi fiksne veličine teksta i ne slijedi postavku sustava. Veličina prikaza ili povećanje u njima i dalje rade.
Q: Usporava li veći font telefon ili troši više baterije? :: Ne. Veličina fonta samo je postavka prikaza. Ne utječe na brzinu ni na trajanje baterije.
Q: Mogu li poništiti promjenu? :: Da. Vratite klizač u Postavkama ili dodirnite poništavanje u Big Fontu i odmah ćete se vratiti na 100 %.
''',
'''
T: Kako postaviti različitu veličinu fonta za svaku aplikaciju na Androidu
D: Android ima samo jednu veličinu fonta za cijeli telefon. Ovaj vodič pokazuje kako svakoj aplikaciji dati vlastitu veličinu, primjerice velik tekst u aplikaciji za poruke i običan tekst u kartama, uz besplatnu aplikaciju Big Font.
A: Android sam ne može postaviti veličinu fonta po aplikaciji: veličina fonta sustava vrijedi za cijeli telefon. Da biste koristili različite veličine, instalirajte besplatnu aplikaciju Big Font, uključite značajku veličine po aplikaciji i odaberite postotak za svaku aplikaciju koju želite. Nakon toga Big Font automatski mijenja veličinu svaki put kada otvorite neku od tih aplikacija.
H: Zašto jedna veličina ne odgovara svim aplikacijama
P: Aplikacije su dizajnirane vrlo različito. Aplikacija za poruke gotovo je sav tekst, pa velik font čini čitanje ugodnim. Bankarska aplikacija, karte ili aplikacija za kupnju smještaju mnogo brojeva i gumba na jedan zaslon, a isti velik font može izgurati tekst preko ruba ili sakriti gumbe.
P: Zato ljudi kojima treba velik tekst često završe s kompromisom: fontom koji je premalen za čitanje poruka jer veći kvari jednu ili dvije aplikacije. Vlastita veličina za svaku aplikaciju uklanja taj kompromis.
H: Što Android nudi sam
P: U Postavkama možete promijeniti veličinu fonta i veličinu prikaza, ali oboje vrijedi svugdje. Novije verzije Androida omogućuju odabir jezika po aplikaciji, ali ne postoji slična opcija za veličinu teksta. Neke aplikacije imaju vlastitu postavku, poput veličine fonta u WhatsAppu ili zumiranja teksta u Chromeu, ali svaka radi samo unutar te aplikacije i treba ih postaviti jednu po jednu.
H: Kako postaviti veličinu po aplikaciji uz Big Font
S: Instalirajte Big Font :: Preuzmite je besplatno s Google Playa. Radi na Androidu 7.0 i novijem i ne treba root.
S: Odaberite opću veličinu :: Odaberite veličinu fonta koju želite za cijeli telefon i dodirnite Primijeni. Dopustite aplikaciji izmjenu postavki sustava kada Android zatraži.
S: Uključite veličinu po aplikaciji :: Otvorite značajku po aplikaciji i na zahtjev omogućite uslugu pristupačnosti Big Fonta. Aplikacija je koristi samo kako bi znala koja je aplikacija otvorena.
S: Odaberite aplikaciju i veličinu :: Odaberite aplikaciju s popisa i postavite joj vlastiti postotak. Ponovite za svaku aplikaciju kojoj treba drukčija veličina.
S: Koristite telefon kao i obično :: Kada otvorite neku od tih aplikacija, tekst se mijenja na njezinu veličinu. Kada izađete, vraća se opća veličina.
H: Veličine koje dobro funkcioniraju u praksi
P: Nema savršenog broja jer se vid i zasloni razlikuju, ali ove polazne vrijednosti pomažu. Prilagodite ih nakon dana korištenja.
L: Aplikacije za razgovor i poruke: velika veličina, primjerice 160 % do 200 %, jer su gotovo sav tekst.
L: Aplikacije za e-poštu i čitanje: srednja do velika veličina, primjerice 140 % do 160 %.
L: Preglednici: srednja veličina, primjerice 120 % do 140 %, jer web-stranice imaju i vlastiti zum.
L: Bankarske aplikacije, karte i aplikacije za kupnju: manja veličina, primjerice 100 % do 120 %, kako bi tablice i gumbi i dalje stali.
H: Zašto Big Font treba uslugu pristupačnosti
P: Da bi promijenio veličinu u pravom trenutku, Big Font mora znati koja je aplikacija u prvom planu. Na Androidu je pouzdan način da se to sazna usluga pristupačnosti. Big Font koristi uslugu samo za ovu neobaveznu značajku. Ne prikuplja i ne dijeli ono što vidite ili tipkate, a uslugu možete isključiti u bilo kojem trenutku u Postavkama, u odjeljku Pristupačnost. Sve ostale značajke aplikacije rade i bez nje.
H: Savjeti i rješavanje problema
L: Ako se veličina ne mijenja kada otvorite aplikaciju, provjerite je li usluga pristupačnosti još uključena. Neki je telefoni isključe nakon ažuriranja ili ponovnog pokretanja.
L: Na telefonima s agresivnom štednjom baterije dopustite Big Fontu rad u pozadini kako bi promjena ostala trenutačna.
L: Ako neki zaslon u aplikaciji izgleda razbijeno, smanjite veličinu samo za tu aplikaciju, a ostale ostavite kakve jesu.
L: Za povratak na jednu veličinu isključite značajku po aplikaciji. Vaša opća veličina ostaje sačuvana.
H: Česta pitanja
Q: Može li Android postaviti veličinu fonta po aplikaciji bez dodatne aplikacije? :: Ne. Veličina fonta sustava vrijedi za sve aplikacije. Samo neke aplikacije imaju vlastitu postavku teksta.
Q: Je li značajka veličine po aplikaciji besplatna? :: Da. Dio je Big Fonta, koji se besplatno preuzima i prikazuje oglase.
Q: Radi li na Samsungu, Xiaomiju, OPPO-u i drugim markama? :: Da. Radi na Android telefonima i tabletima vodećih marki, uključujući preklopne, s Androidom 7.0 ili novijim.
Q: Je li sigurno omogućiti uslugu pristupačnosti? :: Big Font koristi uslugu samo za prepoznavanje otvorene aplikacije za ovu značajku i ne prikuplja niti dijeli sadržaj zaslona. Možete je isključiti kad god želite.
''',
'''
T: Tekst na telefonu je premalen? 9 načina da Android telefon bude lakši za čitanje
D: Potpun vodič za Android telefon koji je ugodniji za oči: veći i deblji tekst, veći gumbi, bolji kontrast, tamna tema, zum, čitanje naglas i povećalo za sitna tiskana slova.
A: Da bi Android telefon bio lakši za čitanje, najprije povećajte veličinu fonta, zatim uključite podebljani tekst i visoki kontrast, povećajte veličinu prikaza ako je teško pogoditi gumbe te koristite tamnu temu uz ugodnu svjetlinu kako biste smanjili blještanje. Ako je i najveći ugrađeni font još uvijek premalen, besplatna aplikacija Big Font podiže ga do 1000 % i dodaje povećalo s kamerom koje čita tiskani tekst naglas.
H: 1. Povećajte veličinu fonta
P: Ova promjena najviše pomaže. Otvorite Postavke, idite na Zaslon i pomaknite klizač Veličina fonta udesno. Tekst u porukama, kontaktima, e-pošti i većini aplikacija odmah se poveća. Android staje na 200 % u verziji 14 i novijoj te na oko 130 % u starijim verzijama.
H: 2. Prijeđite ugrađeni maksimum
P: Ako posljednji stupanj klizača nije dovoljan, instalirajte Big Font s Google Playa. Postavlja veličinu fonta na bilo koju vrijednost od 100 % do 1000 % u svim aplikacijama, bez roota, a test vida od 30 sekundi predlaže veličinu koja odgovara vašim očima. Mnogim starijim i slabovidnim osobama ugrađeni maksimum je premalen, a ovo je najjednostavniji način da ga prijeđu.
H: 3. Uključite podebljani tekst i visoki kontrast
P: U istom izborniku Zaslon ili Pristupačnost uključite Podebljani tekst i Tekst visokog kontrasta. Slova postaju deblja i tamnija, što puno pomaže kod tankog sivog teksta na bijeloj pozadini. Ove opcije ne zauzimaju dodatan prostor na zaslonu.
H: 4. Povećajte veličinu prikaza
P: Veličina prikaza, ili Zumiranje zaslona na Samsungu, povećava ikone, gumbe i tipkovnicu zajedno s tekstom. Koristite je kada često promašite tipku ili gumb koji ste ciljali. Povećavajte po jedan stupanj jer će svaki zaslon prikazivati manje sadržaja.
H: 5. Smanjite blještanje tamnom temom i svjetlinom
P: Svijetao bijeli zaslon umara oči, osobito navečer. Tamna tema prikazuje svijetao tekst na tamnoj pozadini, a mnogim osobama osjetljivih očiju djeluje blaže. Ostavite prilagodljivu svjetlinu uključenu kako bi se zaslon uskladio sa svjetlom u prostoriji, a nakon mraka isprobajte noćno svjetlo ili način rada za udobnost očiju.
H: 6. Dajte svakoj aplikaciji vlastitu veličinu
P: Veličina koja je savršena u aplikaciji za poruke može biti prevelika za karte ili bankarstvo. Uz značajku veličine po aplikaciji u Big Fontu možete čitati poruke na 180 %, a sve ostalo zadržati na 120 %. Aplikacija se sama prebacuje kada otvorite svaku od njih.
H: 7. Približite kada trebate pogledati izbliza
P: Uključite Povećanje u Postavkama, u odjeljku Pristupačnost. Prečac ili tri dodira približe bilo koji dio zaslona, što je praktično za fotografije, karte ili aplikacije koje zanemaruju veličinu fonta. U pregledniku možete i raširiti dva prsta za zum ili povećati zum teksta u njegovim postavkama.
H: 8. Neka vam telefon čita
P: Kada su oči umorne, lakše je slušati nego čitati. Odabir za izgovor, u odjeljku Pristupačnost, naglas čita sve što dodirnete na zaslonu. TalkBack ide dalje i opisuje sve, što pomaže osobama koje jedva vide zaslon.
H: 9. Koristite kameru kao povećalo za papir
P: Sitna slova nisu samo na telefonu. Povećalo u Big Fontu pomoću kamere povećava naljepnice lijekova, račune i jelovnike do 8 puta, ima svjetiljku, gumb za zamrzavanje slike i visoki kontrast te može čitati tiskani tekst naglas.
H: Brzo postavljanje u dvije minute
S: Povećajte veličinu fonta :: U Postavkama, u odjeljku Zaslon, podignite klizač veličine fonta ili upotrijebite Big Font ako vam treba više od maksimuma.
S: Uključite podebljani tekst :: U istom izborniku uključite podebljani tekst i tekst visokog kontrasta.
S: Odaberite tamnu temu :: Uključite tamnu temu i prilagodljivu svjetlinu.
S: Dodajte prečac :: Postavite widget ili pločicu Brzih postavki Big Fonta nadohvat ruke kako biste veličinu mijenjali jednim dodirom.
H: Česta pitanja
Q: Koji je najbrži način za povećanje teksta na Androidu? :: Otvorite Postavke, idite na Zaslon i povećajte veličinu fonta. Za više od maksimuma instalirajte Big Font i odaberite veličinu do 1000 %.
Q: Koja je veličina fonta najbolja za starije osobe? :: Ovisi o vidu i veličini zaslona. Počnite s testom vida u Big Fontu i podignite za jedan stupanj ako čitanje i dalje traži napor.
Q: Je li tamna tema doista bolja za oči? :: Smanjuje blještanje u slabo osvijetljenim prostorijama i mnogima je ugodnija. Na dnevnom svjetlu taman tekst na svijetloj pozadini može biti lakši za čitanje, stoga koristite ono što vam je najugodnije.
Q: Rade li ove postavke na svakom Android telefonu? :: Da, iako se nazivi izbornika malo razlikuju među markama. Ako u aplikaciji Postavke potražite veličinu fonta, doći ćete na pravo mjesto.
''')
