# -*- coding: utf-8 -*-
gl('ca',
'''
T: Mida de la lletra i mida de visualització a Android: quina diferència hi ha i què cal canviar?
D: La mida de la lletra, la mida de visualització, el text en negreta i l'ampliació faciliten la lectura en un mòbil Android, però cadascuna funciona de manera diferent. Aquesta guia explica què canvia cada opció, quan convé fer-la servir i com superar el límit d'Android.
A: La mida de la lletra només canvia el text. La mida de visualització ho fa tot més gran: text, icones, botons i imatges. L'ampliació acosta una part de la pantalla durant un moment. Si costa llegir les paraules, primer augmenta la mida de la lletra. Si també costa encertar els botons, augmenta també la mida de visualització. Si fins i tot la lletra més gran encara és petita, l'aplicació gratuïta BigFont l'augmenta fins al 1000 %.
H: Què canvia la mida de la lletra
P: La mida de la lletra és l'opció que necessita la majoria de la gent. Fa més grans les lletres als missatges, els contactes, el correu, la configuració i qualsevol aplicació que respecti l'opció del sistema, mentre que les icones i les imatges es queden igual. Com que només creix el text, la disposició de les aplicacions es manté i simplement es llegeix amb més comoditat.
P: La trobaràs a Configuració, a l'apartat Pantalla, normalment amb el nom Mida de la lletra o Mida i estil de la lletra. El control lliscant s'atura al màxim que fixa Android: el 200 % a Android 14 i versions posteriors i al voltant del 130 % a les anteriors. Alguns fabricants hi afegeixen un o dos nivells, però per a moltes persones amb baixa visió el sostre continua sent baix.
H: Què canvia la mida de visualització
P: La mida de visualització, anomenada Zoom de pantalla als mòbils Samsung, canvia l'escala de tota la interfície. El text es fa més gran, però també les icones, els botons, el teclat i les imatges. Ajuda quan el problema són les zones tàctils petites, per exemple si sovint prems la tecla equivocada.
P: A canvi, es perd espai. Amb una mida de visualització gran hi cap menys contingut a la pantalla, de manera que et desplaces més, i algunes aplicacions passen a una disposició atapeïda. La majoria de mòbils només ofereixen tres o quatre nivells, així que no pot substituir una lletra realment més gran.
H: Què fan el text en negreta i l'alt contrast
P: El text en negreta engruixeix cada lletra, i el text d'alt contrast afegeix un contorn o un color més fort al voltant de les paraules. Cap dels dos fa el text més gran, però les lletres grises i fines es veuen molt millor, sobretot a l'aire lliure. No ocupen espai a la pantalla, així que val la pena activar-los juntament amb una lletra més gran.
H: Què fa l'ampliació
P: L'ampliació és un zoom temporal. Després d'activar-la a Configuració, a l'apartat Accessibilitat, toques una drecera o fas tres tocs a la pantalla i el mòbil acosta la imatge com una lupa. Després et mous arrossegant amb dos dits. És ideal per a un detall petit de tant en tant, com el peu d'una foto o el nom d'un carrer en un mapa.
P: Per a la lectura diària cansa, perquè has de moure la vista ampliada a banda i banda per seguir cada línia. Si necessites l'ampliació cada dia, la teva mida de lletra és massa petita.
H: Quina opció he de canviar?
L: El text és massa petit però els botons estan bé: augmenta la mida de la lletra.
L: Tant el text com els botons són massa petits: augmenta la mida de la lletra i la mida de visualització.
L: Les lletres es veuen fines o pàl·lides: activa el text en negreta i el text d'alt contrast.
L: Només cal veure un detall petit: fes servir l'ampliació.
L: La mida màxima de la lletra no és suficient: fes servir BigFont per superar el límit.
H: Com superar la mida màxima de la lletra
P: BigFont és una aplicació gratuïta per a Android que fixa la mida de la lletra del sistema en qualsevol valor entre el 100 % i el 1000 %. Funciona a totes les aplicacions, no necessita root i mostra una previsualització abans d'aplicar-la. També inclou una prova de visió de 30 segons que suggereix una mida còmoda.
S: Instal·la BigFont :: Baixa-la gratis de Google Play i obre-la.
S: Permet modificar la configuració del sistema :: Android només ho demana una vegada. Activa l'interruptor i torna a l'aplicació.
S: Tria una mida :: Fes la prova de visió, tria un nivell de la llista o escriu el teu percentatge i mira la previsualització.
S: Toca Aplica :: La mida nova apareix de seguida a totes les aplicacions que respecten la mida de la lletra del sistema.
P: Comença amb un valor moderat, com el 150 % o el 200 %, i fes-lo servir un dia. Les mides molt grans poden tallar el text en algunes aplicacions, així que augmenta a poc a poc i fixa una mida més petita només per a aquestes aplicacions.
H: Preguntes freqüents
Q: La mida de la lletra és el mateix que la mida de visualització? :: No. La mida de la lletra només canvia el text. La mida de visualització canvia tota la interfície, incloses les icones i els botons.
Q: Per què algunes aplicacions no fan cas de la meva mida de lletra? :: Unes quantes aplicacions, sobretot jocs i aplicacions amb disseny propi, fan servir mides de text fixes i no segueixen l'opció del sistema. La mida de visualització o l'ampliació hi continuen funcionant.
Q: Una lletra més gran alenteix el mòbil o gasta més bateria? :: No. La mida de la lletra només és una opció de visualització. No afecta la velocitat ni la bateria.
Q: Puc desfer el canvi? :: Sí. Torna el control lliscant enrere a Configuració o toca restablir a BigFont i tornaràs al 100 % a l'instant.
''',
'''
T: Com es pot definir una mida de lletra diferent per a cada aplicació a Android
D: Android només té una mida de lletra per a tot el mòbil. Aquesta guia mostra com donar a cada aplicació la seva mida, per exemple text gran a l'aplicació de xat i text normal als mapes, amb l'aplicació gratuïta BigFont.
A: Android no pot definir per si sol una mida de lletra per aplicació: la mida de la lletra del sistema s'aplica a tot el mòbil. Per fer servir mides diferents, instal·la l'aplicació gratuïta BigFont, activa la funció de mida per aplicació i tria un percentatge per a cada aplicació que vulguis. A partir d'aquí, BigFont canvia la mida automàticament cada vegada que obris una d'aquestes aplicacions.
H: Per què una sola mida no va bé per a totes les aplicacions
P: Les aplicacions es dissenyen de maneres molt diferents. Una aplicació de missatgeria és gairebé tot text, de manera que una lletra gran fa la lectura còmoda. Una aplicació del banc, de mapes o de compres encabeix molts números i botons en una sola pantalla, i la mateixa lletra gran pot empènyer el text fora de la vora o amagar botons.
P: Per això les persones que necessiten text gran sovint acaben amb una solució de compromís: una lletra massa petita per llegir missatges, perquè una de més gran espatlla una o dues aplicacions. Una mida pròpia per a cada aplicació elimina aquest compromís.
H: Què ofereix Android per si sol
P: A Configuració pots canviar la mida de la lletra i la mida de visualització, però totes dues s'apliquen arreu. Les versions recents d'Android permeten triar un idioma per aplicació, però no hi ha cap opció semblant per a la mida del text. Algunes aplicacions tenen una opció pròpia, com la mida de la lletra a WhatsApp o el zoom del text a Chrome, però cadascuna només funciona dins d'aquella aplicació i les has de configurar una per una.
H: Com definir la mida per aplicació amb BigFont
S: Instal·la BigFont :: Baixa-la gratis de Google Play. Funciona a Android 7.0 i versions posteriors i no necessita root.
S: Tria la mida general :: Tria la mida de la lletra que vols per a tot el mòbil i toca Aplica. Permet que l'aplicació modifiqui la configuració del sistema quan Android ho demani.
S: Activa la mida per aplicació :: Obre la funció per aplicació i activa el servei d'accessibilitat de BigFont quan se't demani. L'aplicació només el fa servir per saber quina aplicació és oberta.
S: Tria una aplicació i una mida :: Selecciona una aplicació de la llista i fixa'n el percentatge. Repeteix-ho per a cada aplicació que necessiti una mida diferent.
S: Fes servir el mòbil com sempre :: Quan obres una d'aquestes aplicacions, el text canvia a la seva mida. Quan en surts, torna la mida general.
H: Mides que funcionen bé a la pràctica
P: No hi ha un número perfecte, perquè la vista i les pantalles varien, però aquests punts de partida ajuden. Ajusta'ls després d'un dia d'ús.
L: Aplicacions de xat i missatgeria: una mida gran, com del 160 % al 200 %, perquè són gairebé tot text.
L: Aplicacions de correu i de lectura: una mida mitjana o gran, com del 140 % al 160 %.
L: Navegadors: una mida mitjana, com del 120 % al 140 %, ja que les pàgines web també tenen el seu zoom.
L: Aplicacions del banc, mapes i compres: una mida més petita, com del 100 % al 120 %, perquè les taules i els botons continuïn cabent.
H: Per què BigFont necessita el servei d'accessibilitat
P: Per canviar la mida en el moment just, BigFont ha de saber quina aplicació hi ha en primer pla. A Android, la manera fiable de saber-ho és un servei d'accessibilitat. BigFont només fa servir el servei per a aquesta funció opcional. No recull ni comparteix el que veus o escrius, i pots desactivar el servei en qualsevol moment a Configuració, a l'apartat Accessibilitat. La resta de funcions de l'aplicació funcionen sense aquest servei.
H: Consells i resolució de problemes
L: Si la mida no canvia en obrir una aplicació, comprova que el servei d'accessibilitat continua activat. Alguns mòbils el desactiven després d'una actualització o d'un reinici.
L: En mòbils amb un estalvi de bateria agressiu, permet que BigFont funcioni en segon pla perquè el canvi continuï sent instantani.
L: Si alguna pantalla d'una aplicació es veu malament, redueix la mida només per a aquella aplicació i deixa les altres com estan.
L: Per tornar a una sola mida, desactiva la funció per aplicació. La teva mida general es conserva.
H: Preguntes freqüents
Q: Android pot definir la mida de la lletra per aplicació sense una aplicació addicional? :: No. La mida de la lletra del sistema s'aplica a totes les aplicacions. Només algunes tenen una opció de text pròpia.
Q: La funció de mida per aplicació és gratuïta? :: Sí. Forma part de BigFont, que es baixa gratis.
Q: Funciona en Samsung, Xiaomi, OPPO i altres marques? :: Sí. Funciona en mòbils i tauletes Android de les marques principals, inclosos els plegables, amb Android 7.0 o posterior.
Q: És segur activar el servei d'accessibilitat? :: BigFont només fa servir el servei per detectar l'aplicació oberta per a aquesta funció i no recull ni comparteix el contingut de la pantalla. El pots desactivar quan vulguis.
''',
'''
T: La lletra del mòbil és massa petita? 9 maneres de llegir millor a Android
D: Una guia completa per fer que un mòbil Android cansi menys la vista: text més gran i més gruixut, botons més grans, millor contrast, tema fosc, zoom, lectura en veu alta i una lupa per a la lletra petita impresa.
A: Perquè un mòbil Android sigui més fàcil de llegir, primer augmenta la mida de la lletra, després activa el text en negreta i l'alt contrast, augmenta la mida de visualització si costa encertar els botons i fes servir el tema fosc amb una brillantor còmoda per reduir l'enlluernament. Si fins i tot la lletra més gran d'Android encara és petita, l'aplicació gratuïta BigFont l'augmenta fins al 1000 % i afegeix una lupa amb la càmera que llegeix el text imprès en veu alta.
H: 1. Augmenta la mida de la lletra
P: Aquest és el canvi que més ajuda. Obre Configuració, ves a Pantalla i mou el control lliscant Mida de la lletra cap a la dreta. El text dels missatges, els contactes, el correu i la majoria d'aplicacions creix de seguida. Android s'atura al 200 % a la versió 14 i posteriors i al voltant del 130 % a les versions anteriors.
H: 2. Supera el màxim d'Android
P: Si l'últim nivell del control lliscant no és suficient, instal·la BigFont des de Google Play. Fixa la mida de la lletra en qualsevol valor del 100 % al 1000 % a totes les aplicacions, sense root, i una prova de visió de 30 segons suggereix una mida adequada per als teus ulls. Molta gent gran i amb baixa visió troba petit el màxim d'Android, i aquesta és la manera més senzilla de superar-lo.
H: 3. Activa el text en negreta i l'alt contrast
P: Al mateix menú Pantalla o Accessibilitat, activa Text en negreta i Text d'alt contrast. Les lletres es tornen més gruixudes i fosques, cosa que ajuda molt amb el text gris i fi sobre fons blanc. Aquestes opcions no ocupen espai addicional a la pantalla.
H: 4. Augmenta la mida de visualització
P: La mida de visualització, o Zoom de pantalla a Samsung, fa més grans les icones, els botons i el teclat juntament amb el text. Fes-la servir quan sovint falles la tecla o el botó que volies tocar. Puja un nivell cada vegada, perquè cada pantalla mostrarà menys contingut.
H: 5. Redueix l'enlluernament amb el tema fosc i la brillantor
P: Una pantalla blanca i brillant cansa la vista, sobretot al vespre. El tema fosc mostra text clar sobre fons fosc, i moltes persones amb ulls sensibles el troben més suau. Deixa activada la brillantor adaptativa perquè la pantalla s'ajusti a la llum de l'habitació i prova la llum nocturna o el mode de confort visual quan es faci fosc.
H: 6. Dona a cada aplicació la seva mida
P: Una mida perfecta a l'aplicació de xat pot ser massa gran per als mapes o el banc. Amb la funció de mida per aplicació de BigFont pots llegir els missatges al 180 % i mantenir la resta al 120 %. L'aplicació canvia sola quan obres cadascuna.
H: 7. Fes zoom quan calgui mirar de prop
P: Activa l'Ampliació a Configuració, a l'apartat Accessibilitat. Una drecera o tres tocs acosten qualsevol part de la pantalla, cosa útil per a fotos, mapes o aplicacions que no fan cas de la mida de la lletra. En un navegador també pots separar dos dits per fer zoom o augmentar el zoom del text a la seva configuració.
H: 8. Deixa que el mòbil et llegeixi
P: Quan tens els ulls cansats, escoltar és més fàcil que llegir. Selecciona per parlar, a l'apartat Accessibilitat, llegeix en veu alta qualsevol cosa que toquis a la pantalla. TalkBack va més enllà i ho descriu tot, cosa que ajuda les persones que gairebé no veuen la pantalla.
H: 9. Fes servir la càmera com a lupa per al paper
P: La lletra petita no és només al mòbil. La lupa de BigFont fa servir la càmera per ampliar etiquetes de medicaments, factures i cartes de restaurant fins a 8 vegades, té llanterna, un botó per congelar la imatge i alt contrast, i pot llegir el text imprès en veu alta.
H: Configuració ràpida en dos minuts
S: Augmenta la mida de la lletra :: A Configuració, a l'apartat Pantalla, puja el control lliscant de la mida de la lletra, o fes servir BigFont si necessites més que el màxim.
S: Activa el text en negreta :: Al mateix menú, activa el text en negreta i el text d'alt contrast.
S: Tria el tema fosc :: Activa el tema fosc i la brillantor adaptativa.
S: Afegeix una drecera :: Posa el giny o la icona de Configuració ràpida de BigFont a mà per canviar la mida amb un sol toc.
H: Preguntes freqüents
Q: Quina és la manera més ràpida de fer el text més gran a Android? :: Obre Configuració, ves a Pantalla i augmenta la mida de la lletra. Per anar més enllà del màxim, instal·la BigFont i tria una mida de fins al 1000 %.
Q: Quina mida de lletra és la millor per a la gent gran? :: Depèn de la vista i de la mida de la pantalla. Comença amb la prova de visió de BigFont i puja un nivell si llegir encara demana esforç.
Q: El tema fosc és realment millor per als ulls? :: Redueix l'enlluernament en habitacions amb poca llum i a molta gent li resulta més còmode. A plena llum del dia, el text fosc sobre fons clar pot ser més fàcil de llegir, així que fes servir el que et sigui més còmode.
Q: Aquestes opcions funcionen a tots els mòbils Android? :: Sí, tot i que els noms dels menús varien una mica segons la marca. Si cerques mida de la lletra a l'aplicació Configuració, arribaràs al lloc correcte.
''')
