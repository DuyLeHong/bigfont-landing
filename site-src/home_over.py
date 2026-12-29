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
# East and South-East Asia (rest_* languages)
HOME.update({
 'zh-CN': dict(
  h1='把手机所有应用的字体调大',
  desc='手机字太小看不清？BigFont 把 Android 手机所有应用的字体放大到最高 500%，每个应用可单独设置字号，还有 30 秒视力测试和可朗读的相机放大镜。免费。',
  kw='手机字体放大, 字体调大, 大字体, 字体大小, 手机字太小, 老人手机, 老花眼, 放大镜'),
 'fil': dict(
  h1='Palakihin ang font sa lahat ng app',
  desc='Maliit ang sulat sa phone? Pinapalaki ng BigFont ang font sa lahat ng app sa Android: hanggang 500%, sariling laki bawat app, eye test na 30 segundo at magnifier na nagbabasa nang malakas. Libre.',
  kw='palakihin ang font, malaking font, laki ng font, palakihin ang sulat sa cellphone, big font, magnifier, phone para sa senior'),
 'my': dict(
  h1='အက်ပ်တိုင်းတွင် ဖုန်းစာလုံးကို ကြီးအောင်လုပ်ပါ',
  desc='ဖုန်းစာလုံးသေးလို့ ဖတ်ရခက်နေလား။ BigFont က Android ဖုန်းရှိ အက်ပ်တိုင်း၏ စာလုံးကို 500% အထိ ကြီးစေပြီး အက်ပ်အလိုက် စာလုံးဆိုဒ်၊ စက္ကန့် 30 မျက်စိစစ်ဆေးမှုနှင့် စာဖတ်ပြသော မှန်ဘီလူးပါဝင်သည်။ အခမဲ့။',
  kw='စာလုံးကြီး, ဖောင့်ဆိုဒ်ကြီး, ဖုန်းစာလုံးကြီးအောင်, ဖောင့်အရွယ်အစား, မှန်ဘီလူး, သက်ကြီးရွယ်အိုဖုန်း, big font'),
 'km': dict(
  h1='ពង្រីកអក្សរទូរស័ព្ទក្នុងគ្រប់កម្មវិធី',
  desc='អក្សរទូរស័ព្ទតូចពេក អានមិនច្បាស់? BigFont ពង្រីកអក្សរក្នុងគ្រប់កម្មវិធីលើ Android រហូតដល់ 500% មានទំហំតាមកម្មវិធី ការពិនិត្យភ្នែក 30 វិនាទី និងកែវពង្រីកដែលអានអត្ថបទឮៗ។ ឥតគិតថ្លៃ។',
  kw='អក្សរធំ, ពង្រីកអក្សរ, ទំហំអក្សរ, អក្សរទូរស័ព្ទតូច, កែវពង្រីក, ទូរស័ព្ទសម្រាប់មនុស្សចាស់, big font'),
 'lo': dict(
  h1='ຂະຫຍາຍຕົວໜັງສືໂທລະສັບໃນທຸກແອັບ',
  desc='ຕົວໜັງສືໃນໂທລະສັບນ້ອຍເກີນໄປ ອ່ານຍາກ? BigFont ຂະຫຍາຍຕົວອັກສອນໃນທຸກແອັບເທິງ Android ໄດ້ເຖິງ 500%, ມີຂະໜາດຕາມແອັບ, ກວດສາຍຕາ 30 ວິນາທີ ແລະ ແວ່ນຂະຫຍາຍທີ່ອ່ານອອກສຽງ. ຟຣີ.',
  kw='ຕົວອັກສອນໃຫຍ່, ຂະຫຍາຍຕົວໜັງສື, ຂະໜາດຕົວອັກສອນ, ຕົວໜັງສືນ້ອຍ, ແວ່ນຂະຫຍາຍ, ໂທລະສັບຜູ້ສູງອາຍຸ, big font'),
 'mn': dict(
  h1='Утасны үсгийг бүх апп-д томруулна',
  desc='Утасны үсэг жижиг, уншихад хэцүү байна уу? BigFont нь Android утасны бүх апп-ын үсгийг 500% хүртэл томруулна: апп бүрийн хэмжээ, 30 секундын хараа шалгалт, текстийг чангаар уншдаг томруулагч. Үнэгүй.',
  kw='том үсэг, үсгийн хэмжээ томруулах, утасны үсэг томруулах, фонтын хэмжээ, томруулагч, ахмад настны утас, big font'),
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
