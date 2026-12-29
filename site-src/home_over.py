# -*- coding: utf-8 -*-
# Per-language overrides for the home page fields of C[lang] (h1, desc, kw, lead ...).
# build.py applies them after the store titles are set; the page title is rebuilt as "<store title> | <h1>".
# Wording follows what people type in Google Play search in each country (29/12/2026).
HOME = {}
HOME.update({
 'fr': dict(
  h1='Agrandissez la police dans toutes les applis',
  desc='BigFont agrandit la taille de la police dans toutes les applis Android : gros caractères jusqu’à 500 %, une taille par appli, test de vue de 30 secondes et loupe qui lit le texte à voix haute. Gratuit.',
  kw='agrandir taille police, grande police, gros caractères, grossir écriture téléphone, taille de police android, loupe gratuite, téléphone pour senior'),
 'de': dict(
  h1='Schrift vergrößern in allen Apps',
  desc='BigFont vergrößert die Schrift auf dem Android-Handy in allen Apps: große Schrift bis 500 %, eigene Schriftgröße pro App, Sehtest in 30 Sekunden und Lupe mit Licht, die Text vorliest. Kostenlos.',
  kw='große schrift, schrift vergrößern, schriftgröße ändern, schriftgröße android, lupe mit licht, lupe kostenlos, seniorenhandy'),
 'nl': dict(
  h1='Grotere letters in alle apps',
  desc='BigFont maakt de letters op je Android-telefoon groter in alle apps: lettergrootte tot 500%, een eigen grootte per app, oogtest van 30 seconden en een vergrootglas dat tekst voorleest. Gratis.',
  kw='grote letters, lettergrootte, letters groter maken, lettergrootte android, vergrootglas, loep, telefoon voor ouderen'),
 'pt-PT': dict(
  h1='Aumente a letra do telemóvel em todas as apps',
  desc='O BigFont aumenta a letra do telemóvel Android em todas as apps: letra grande até 500%, um tamanho para cada app, teste de visão de 30 segundos e lupa que lê o texto em voz alta. Grátis.',
  kw='aumentar letra telemóvel, letra grande, tamanho da letra, tipo de letra maior, lupa, telemóvel para idosos'),
 'ca': dict(
  h1='Lletra més gran a totes les apps',
  desc='BigFont fa més gran la lletra del mòbil Android a totes les apps: lletra gran fins al 500 %, una mida per a cada app, test de visió de 30 segons i lupa que llegeix el text en veu alta. Gratis.',
  kw='lletra gran, fer la lletra més gran, mida de la lletra, lletra gran android, lupa, mòbil per a gent gran'),
 'gl': dict(
  h1='Letra máis grande en todas as apps',
  desc='BigFont fai máis grande a letra do móbil Android en todas as apps: letra grande ata o 500 %, un tamaño para cada app, proba de vista de 30 segundos e lupa que le o texto en voz alta. Gratis.',
  kw='letra grande, facer a letra máis grande, tamaño da letra, letra grande android, lupa, móbil para persoas maiores'),
 'ro': dict(
  h1='Scris mai mare în toate aplicațiile',
  desc='BigFont mărește scrisul de pe telefonul Android în toate aplicațiile: font mare până la 500%, o dimensiune pentru fiecare aplicație, test de vedere de 30 de secunde și lupă care citește textul cu voce tare. Gratuit.',
  kw='font mare, mărire scris telefon, litere mari, dimensiune font android, lupă de mărit, telefon pentru vârstnici'),
 'sv': dict(
  desc='BigFont gör texten i mobilen större i alla appar: stor text upp till 500 %, egen storlek för varje app, syntest på 30 sekunder och förstoringsglas som läser upp texten. Gratis för Android.',
  kw='stor text, större text i mobilen, textstorlek android, teckenstorlek, förstoringsglas gratis, mobil för äldre'),
 'da': dict(
  desc='BigFont gør teksten på telefonen større i alle apps: stor skrift op til 500 %, egen størrelse til hver app, synstest på 30 sekunder og forstørrelsesglas med lys, der læser teksten højt. Gratis til Android.',
  kw='stor skrift, større tekst, skriftstørrelse android, forstørrelsesglas gratis, lup med lys, telefon til ældre'),
 'no': dict(
  desc='BigFont gjør teksten på telefonen større i alle apper: stor skrift opptil 500 %, egen størrelse for hver app, synstest på 30 sekunder og forstørrelsesglass som leser teksten høyt. Gratis for Android.',
  kw='stor skrift, større tekst, skriftstørrelse android, forstørrelsesglass gratis, lupe, telefon for eldre'),
 'fi': dict(
  desc='BigFont suurentaa puhelimen tekstin kaikissa sovelluksissa: suuri fontti jopa 500 %, oma koko joka sovellukselle, 30 sekunnin näkötesti ja suurennuslasi, joka lukee tekstin ääneen. Ilmainen Android-sovellus.',
  kw='suuri fontti, isompi teksti, fonttikoko android, tekstin suurentaminen, suurennuslasi ilmainen, puhelin ikäihmiselle'),
})

# ---- English, Eastern Europe, Balkans, Turkey, Greece (thread "English + pictures", 29/12/2026) ----
HOME.update({
 'ru': dict(h1='Крупный шрифт во всех приложениях'),
 'uk': dict(h1='Великий шрифт у всіх застосунках',
  kw='великий шрифт, збільшити шрифт, розмір шрифту android, великий текст, лупа, телефон для літніх людей'),
 'pl': dict(h1='Duża czcionka we wszystkich aplikacjach',
  kw='duża czcionka, powiększ czcionkę, rozmiar czcionki android, większy tekst, lupa, telefon dla seniora'),
 'cs': dict(h1='Velké písmo ve všech aplikacích',
  kw='velké písmo, zvětšit písmo, velikost písma android, větší text, lupa, mobil pro seniory'),
 'sk': dict(h1='Veľké písmo vo všetkých aplikáciách',
  kw='veľké písmo, zväčšiť písmo, veľkosť písma android, väčší text, lupa, mobil pre seniorov'),
 'hu': dict(h1='Nagy betűk minden alkalmazásban',
  kw='nagy betű, betűméret növelése, betűméret android, nagyobb szöveg, nagyító, telefon időseknek'),
 'bg': dict(h1='Голям шрифт във всички приложения',
  kw='голям шрифт, увеличаване на шрифта, размер на шрифта android, по-голям текст, лупа, телефон за възрастни'),
 'hr': dict(h1='Veća slova u svim aplikacijama',
  kw='velika slova, povećanje fonta, veličina fonta android, veći tekst, povećalo, mobitel za starije'),
 'sr': dict(kw='велика слова, повећање фонта, величина фонта android, већи текст, лупа, телефон за старије'),
 'el': dict(kw='μεγάλα γράμματα, μεγάλη γραμματοσειρά, μέγεθος γραμματοσειράς android, μεγεθυντικός φακός, κινητό για ηλικιωμένους'),
})
