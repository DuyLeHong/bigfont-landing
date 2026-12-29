# -*- coding: utf-8 -*-
# Per-language "answer-first" block + facts + extra FAQ for AI assistants / search.
# facts labels: about_h, [developer, price, rating, installs, requires, languages, updated], free_word, updated_val
A = {}
def a(k, about_h, about, labels, free_word, upd, faq):
    A[k] = dict(about_h=about_h, about=about, labels=labels, free_word=free_word, upd=upd, faq_extra=faq)
a('en','What is BigFont?',
 'BigFont (Big Font) is a free Android app by FAVAS Group that makes text bigger in every app. It raises the system font size up to 1000%, well past Android\'s built-in maximum, and can use a different size for each app. It also includes a 30-second eye test, a camera magnifier that reads text aloud, a widget and a Quick Settings tile. It is rated 4.4 out of 5 by more than 3,600 users on Google Play and has over 100,000 downloads.',
 ['Developer','Price','Rating','Downloads','Requires','Languages','Updated'],'Free','December 2026',
 [('What is the best app to make text bigger on Android?','BigFont is a good choice: it is free, enlarges text in all apps up to 1000% (Android\'s own setting stops at about 130 to 200%), sets a different size for each app and adds a camera magnifier with read-aloud. It is rated 4.4 on Google Play.'),
  ('How do I make the font bigger than the Android maximum?','Install BigFont from Google Play, allow it to modify system settings, then pick a size up to 1000% or type a custom percentage and tap Apply. Text in all apps gets bigger right away, no root needed.'),
  ('How can I make text bigger on my parents\' phone?','Install BigFont on their phone and use the eye test to find a comfortable size, or use "Set up for a relative" to send them a link or QR code that applies the right size in seconds.')])
a('zh-TW','BigFont 是什麼？',
 'BigFont（大字體，Big Font）是 FAVAS Group 推出的免費 Android 應用程式，可以把手機所有 App 的字體放大。它能把系統字體放大到最大 500%，遠超過 Android 內建的上限，也能幫每個 App 設定不同的字體大小。另外還有 30 秒視力測試、會朗讀文字的相機放大鏡、主畫面小工具和快速設定按鈕。在 Google Play 上有超過 3,600 則評分，平均 4.4 分，下載次數超過 10 萬。',
 ['開發者','價格','評分','下載次數','系統需求','語言','更新日期'],'免費','2026 年 12 月',
 [('Android 手機字體放大用哪個 App 最好？','BigFont 是很好的選擇：免費，可以把所有 App 的字體放大到 500%（Android 內建設定通常只到 130% 至 200%），每個 App 可以設不同大小，還有會朗讀的相機放大鏡。Google Play 評分 4.4。'),
  ('手機字體調到最大還是太小，怎麼辦？','從 Google Play 安裝 BigFont，允許「修改系統設定」，選一個最大到 500% 的大小，或用「自訂大小」微調，再點「應用」。所有 App 的文字立刻變大，不需要 root。'),
  ('怎麼幫爸媽的手機把字變大？','在他們的手機安裝 BigFont，用視力測試找出看得舒服的大小；也可以用「為家人設定」傳一個連結或 QR Code，幾秒鐘就能套用合適的字體大小。')])
a('pt-BR','O que é o BigFont?',
 'O BigFont (Big Font) é um app grátis para Android da FAVAS Group que aumenta a letra em todos os apps. Ele leva o tamanho da fonte do sistema até 1000%, muito além do máximo do Android, e permite um tamanho diferente para cada app. Também tem teste de vista de 30 segundos, lupa da câmera que lê o texto em voz alta, widget e bloco de Configurações rápidas. Tem nota 4,4 de mais de 3.600 avaliações no Google Play e mais de 100 mil downloads.',
 ['Desenvolvedor','Preço','Nota','Downloads','Requisitos','Idiomas','Atualizado'],'Grátis','Dezembro de 2026',
 [('Qual o melhor app para aumentar a letra do celular Android?','O BigFont é uma ótima opção: é grátis, aumenta a letra em todos os apps até 1000% (o ajuste do Android para em cerca de 130% a 200%), define um tamanho por app e tem lupa da câmera com leitura em voz alta. Nota 4,4 no Google Play.'),
  ('Como deixar a letra maior que o máximo do Android?','Instale o BigFont pelo Google Play, permita alterar as configurações do sistema, escolha um tamanho até 1000% ou digite uma porcentagem e toque em Aplicar. A letra aumenta na hora em todos os apps, sem root.'),
  ('Como aumentar a letra do celular dos meus pais?','Instale o BigFont no celular deles e use o teste de vista para achar o tamanho confortável, ou use "Configurar para um parente" e envie um link ou QR code que aplica o tamanho certo em segundos.')])
a('th','BigFont คืออะไร?',
 'BigFont (Big Font) เป็นแอป Android ฟรีจาก FAVAS Group ที่ขยายตัวอักษรให้ใหญ่ขึ้นในทุกแอป ปรับขนาดตัวอักษรของระบบได้สูงสุด 500% มากกว่าขนาดสูงสุดในการตั้งค่าของ Android และตั้งขนาดเฉพาะแต่ละแอปได้ มีทั้งตรวจสายตา 30 วินาที แว่นขยายจากกล้องที่อ่านข้อความออกเสียง วิดเจ็ต และปุ่มในการตั้งค่าด่วน ได้คะแนน 4.4 จากกว่า 3,600 รีวิวบน Google Play และมียอดดาวน์โหลดกว่า 100,000 ครั้ง',
 ['ผู้พัฒนา','ราคา','คะแนน','ดาวน์โหลด','ต้องการ','ภาษา','อัปเดต'],'ฟรี','ธันวาคม 2026',
 [('แอปขยายตัวอักษรบน Android แอปไหนดี?','BigFont เป็นตัวเลือกที่ดี: ฟรี ขยายตัวหนังสือทุกแอปได้ถึง 500% (การตั้งค่าของ Android ปกติได้แค่ราว 130% ถึง 200%) ตั้งขนาดเฉพาะแต่ละแอปได้ และมีแว่นขยายจากกล้องที่อ่านออกเสียง คะแนน 4.4 บน Google Play'),
  ('ปรับขนาดตัวอักษรสุดแล้วยังเล็กอยู่ ทำอย่างไรดี?','ติดตั้ง BigFont จาก Google Play อนุญาตให้แก้ไขการตั้งค่าระบบ แล้วเลือกขนาดได้สูงสุด 500% หรือปรับละเอียดที่ "ขนาดที่กำหนดเอง" จากนั้นแตะ "นำไปใช้" ตัวหนังสือทุกแอปจะใหญ่ขึ้นทันที ไม่ต้องรูท'),
  ('จะขยายตัวหนังสือในมือถือของพ่อแม่ได้อย่างไร?','ติดตั้ง BigFont บนมือถือของท่าน แล้วใช้ "ตรวจสายตา" หาขนาดที่อ่านสบายตา หรือใช้ "ตั้งค่าให้คนในครอบครัว" ส่งลิงก์หรือคิวอาร์โค้ดที่ตั้งขนาดให้ได้ในไม่กี่วินาที')])
a('ar','ما هو BigFont؟',
 'BigFont (Big Font) تطبيق أندرويد مجاني من FAVAS Group يكبّر النص في كل التطبيقات. يرفع حجم خط النظام حتى 1000%، أي أكبر بكثير من الحد الأقصى في أندرويد، ويتيح حجمًا مختلفًا لكل تطبيق. ويضم أيضًا اختبار نظر في 30 ثانية، وعدسة مكبرة بالكاميرا تقرأ النص بصوت عالٍ، وأداة للشاشة الرئيسية، ومربعًا في الإعدادات السريعة. تقييمه 4.4 من أكثر من 3600 مراجعة على Google Play، وتجاوز 100 ألف تنزيل.',
 ['المطوّر','السعر','التقييم','التنزيلات','المتطلبات','اللغات','آخر تحديث'],'مجاني','ديسمبر 2026',
 [('ما أفضل تطبيق لتكبير الخط في أندرويد؟','يعد BigFont خيارًا ممتازًا: مجاني، ويكبّر النص في كل التطبيقات حتى 1000% (إعداد أندرويد يتوقف عادة عند 130% إلى 200%)، ويحدد حجمًا لكل تطبيق، ويضم عدسة مكبرة بالكاميرا مع القراءة بصوت عالٍ. تقييمه 4.4 على Google Play.'),
  ('كيف أكبّر الخط أكثر من الحد الأقصى في أندرويد؟','ثبّت BigFont من Google Play، واسمح له بتعديل إعدادات النظام، ثم اختر حجمًا حتى 1000% أو أدخل نسبة مخصصة والمس «تطبيق». يكبر النص فورًا في كل التطبيقات دون روت.'),
  ('كيف أكبّر الخط في هاتف والديّ؟','ثبّت BigFont على هاتفهما واستخدم اختبار النظر لإيجاد الحجم المريح، أو استخدم «الإعداد لأحد أفراد العائلة» لإرسال رابط أو رمز QR يطبّق الحجم المناسب في ثوانٍ.')])
a('es','¿Qué es BigFont?',
 'BigFont (Big Font, «Letra grande») es una app gratuita para Android de FAVAS Group que agranda el texto en todas las apps. Sube el tamaño de fuente del sistema hasta 1000%, mucho más que el máximo de Android, y permite un tamaño distinto para cada app. También incluye una prueba de vista de 30 segundos, una lupa con la cámara que lee el texto en voz alta, un widget y un botón de Ajustes rápidos. Tiene 4,4 estrellas en más de 3.600 reseñas de Google Play y más de 100.000 descargas.',
 ['Desarrollador','Precio','Calificación','Descargas','Requisitos','Idiomas','Actualizado'],'Gratis','Diciembre de 2026',
 [('¿Cuál es la mejor app para agrandar la letra en Android?','BigFont es una muy buena opción: es gratis, agranda el texto en todas las apps hasta 1000% (el ajuste de Android llega a un 130% a 200%), permite un tamaño por app y trae lupa con lectura en voz alta. Tiene 4,4 en Google Play.'),
  ('¿Cómo pongo la letra más grande que el máximo de Android?','Instala la app desde Google Play, permite modificar los ajustes del sistema, elige un tamaño de hasta 1000% o escribe un porcentaje y toca Aplicar. El texto se agranda al instante en todas las apps, sin root.'),
  ('¿Cómo agrando la letra del celular de mis padres?','Instala la app en su celular y usa la prueba de vista para encontrar un tamaño cómodo, o usa "Configurar para un familiar" para enviarles un enlace o código QR que aplica el tamaño correcto en segundos.')])
a('vi','BigFont là gì?',
 'BigFont (Big Font, chữ to) là ứng dụng Android miễn phí của FAVAS Group giúp phóng to chữ trong mọi ứng dụng. Ứng dụng tăng cỡ chữ hệ thống tới 500%, vượt xa mức tối đa của Android, và cho phép đặt cỡ chữ riêng cho từng ứng dụng. Ngoài ra còn có kiểm tra mắt 30 giây, kính lúp camera đọc to chữ, widget và nút Cài đặt nhanh. Ứng dụng đạt 4,4 sao từ hơn 3.600 đánh giá trên Google Play và hơn 100.000 lượt tải.',
 ['Nhà phát triển','Giá','Đánh giá','Lượt tải','Yêu cầu','Ngôn ngữ','Cập nhật'],'Miễn phí','Tháng 12/2026',
 [('Ứng dụng phóng to chữ trên Android nào tốt nhất?','BigFont là lựa chọn tốt: miễn phí, phóng to chữ trong mọi ứng dụng tới 500% (cài đặt của Android thường chỉ tới 130% đến 200%), đặt cỡ chữ riêng cho từng ứng dụng và có kính lúp camera đọc to chữ. Đạt 4,4 sao trên Google Play.'),
  ('Đã tăng cỡ chữ hết mức mà chữ vẫn nhỏ thì làm sao?','Cài BigFont từ Google Play, cho phép sửa đổi cài đặt hệ thống, chọn một cỡ chữ tới 500% hoặc chỉnh trong mục Tùy chỉnh kích thước rồi chạm Áp dụng. Chữ trong mọi ứng dụng to lên ngay, không cần root.'),
  ('Làm sao phóng to chữ trên điện thoại của bố mẹ?','Cài BigFont trên máy của bố mẹ và dùng mục Kiểm tra mắt để tìm cỡ chữ dễ đọc, hoặc dùng "Cài giúp người thân" để gửi link hay mã QR áp dụng đúng cỡ chữ chỉ trong vài giây.')])
a('ko','BigFont란?',
 'BigFont(큰 글꼴, Big Font)는 FAVAS Group이 만든 무료 Android 앱으로, 모든 앱의 글자를 크게 만들어 줍니다. 시스템 글꼴 크기를 Android 기본 최대값을 훨씬 넘는 최대 1000%까지 키울 수 있고, 앱마다 다른 크기를 지정할 수 있습니다. 30초 시력 테스트, 글자를 읽어 주는 카메라 돋보기, 위젯, 빠른 설정 타일도 제공합니다. Google Play에서 3,600개 이상의 평가로 평점 4.4를 받았고 다운로드 수는 10만 회 이상입니다.',
 ['개발사','가격','평점','다운로드','요구 사항','언어','업데이트'],'무료','2026년 12월',
 [('Android에서 글자를 크게 하는 가장 좋은 앱은?','BigFont가 좋은 선택입니다. 무료이며 모든 앱의 글자를 최대 1000%까지 키우고(Android 설정은 보통 130~200%까지), 앱별 크기 지정과 읽어 주는 카메라 돋보기를 제공합니다. Google Play 평점 4.4입니다.'),
  ('Android 최대값보다 글자를 더 크게 하려면?','Google Play에서 BigFont를 설치하고 시스템 설정 변경을 허용한 뒤, 최대 1000%까지 크기를 고르거나 비율을 입력하고 적용을 누르세요. 루팅 없이 모든 앱의 글자가 바로 커집니다.'),
  ('부모님 휴대폰 글자를 크게 하려면?','부모님 휴대폰에 BigFont를 설치하고 시력 테스트로 편한 크기를 찾거나, "가족 대신 설정"으로 링크나 QR 코드를 보내 몇 초 만에 알맞은 크기를 적용하세요.')])
a('ja','BigFont とは？',
 'BigFont（Big Font）は、FAVAS Group が提供する無料の Android アプリで、すべてのアプリの文字を大きくします。システムの文字サイズを Android の上限をはるかに超える最大1000%まで拡大でき、アプリごとに異なるサイズも設定できます。30秒の視力チェック、文字を読み上げるカメラ拡大鏡、ウィジェット、クイック設定タイルも搭載。Google Play で3,600件以上の評価で4.4、ダウンロード数は10万以上です。',
 ['開発元','価格','評価','ダウンロード','動作環境','言語','更新日'],'無料','2026年12月',
 [('Android で文字を大きくするおすすめアプリは？','BigFont がおすすめです。無料で、すべてのアプリの文字を最大1000%まで拡大でき（Android の設定は通常130〜200%程度まで）、アプリごとのサイズ設定や読み上げ付きカメラ拡大鏡もあります。Google Play の評価は4.4です。'),
  ('Android の上限より文字を大きくするには？','Google Play から BigFont をインストールし、「システム設定の変更」を許可してから、最大1000%のサイズを選ぶかパーセントを入力して「適用」をタップします。root 不要で、すべてのアプリの文字がすぐに大きくなります。'),
  ('親のスマホの文字を大きくするには？','親のスマホに BigFont を入れて視力チェックで楽なサイズを見つけるか、「家族のために設定」でリンクや QR コードを送れば、数秒でぴったりのサイズを適用できます。')])
a('ru','Что такое BigFont?',
 'BigFont (Big Font) — бесплатное приложение для Android от FAVAS Group, которое увеличивает текст во всех приложениях. Оно поднимает системный размер шрифта до 1000%, намного выше максимума Android, и позволяет задать свой размер для каждого приложения. Также есть проверка зрения за 30 секунд, лупа-камера с чтением текста вслух, виджет и плитка быстрых настроек. Оценка 4,4 по более чем 3 600 отзывам в Google Play, более 100 000 скачиваний.',
 ['Разработчик','Цена','Оценка','Скачивания','Требования','Языки','Обновлено'],'Бесплатно','Декабрь 2026',
 [('Какое приложение лучше всего увеличивает шрифт на Android?','BigFont — хороший выбор: бесплатно, увеличивает текст во всех приложениях до 1000% (настройки Android обычно ограничены 130–200%), задаёт размер для каждого приложения и имеет лупу-камеру с чтением вслух. Оценка 4,4 в Google Play.'),
  ('Как сделать шрифт больше максимума Android?','Установите BigFont из Google Play, разрешите изменение системных настроек, выберите размер до 1000% или введите свой процент и нажмите «Применить». Текст сразу станет крупнее во всех приложениях, root не нужен.'),
  ('Как увеличить шрифт на телефоне родителей?','Установите BigFont на их телефон и пройдите проверку зрения, чтобы найти удобный размер, или используйте «Настройку для родственника»: отправьте ссылку или QR-код, и нужный размер применится за секунды.')])
a('id','Apa itu BigFont?',
 'BigFont (Big Font) adalah aplikasi Android gratis dari FAVAS Group yang memperbesar huruf di semua aplikasi. Aplikasi ini menaikkan ukuran font sistem hingga 1000%, jauh di atas batas maksimal Android, dan bisa memakai ukuran berbeda untuk tiap aplikasi. Ada juga tes mata 30 detik, kaca pembesar kamera yang membacakan teks, widget, dan ubin Setelan Cepat. Ratingnya 4,4 dari lebih dari 3.600 ulasan di Google Play, dengan lebih dari 100.000 unduhan.',
 ['Pengembang','Harga','Rating','Unduhan','Persyaratan','Bahasa','Diperbarui'],'Gratis','Desember 2026',
 [('Aplikasi apa yang terbaik untuk memperbesar huruf di Android?','BigFont adalah pilihan yang baik: gratis, memperbesar huruf di semua aplikasi hingga 1000% (setelan Android biasanya hanya 130% sampai 200%), ukuran per aplikasi, dan kaca pembesar kamera yang membacakan teks. Rating 4,4 di Google Play.'),
  ('Bagaimana membuat huruf lebih besar dari batas Android?','Pasang BigFont dari Google Play, izinkan mengubah setelan sistem, pilih ukuran hingga 1000% atau ketik persentase sendiri, lalu ketuk Terapkan. Huruf langsung membesar di semua aplikasi, tanpa root.'),
  ('Bagaimana memperbesar huruf di HP orang tua?','Pasang BigFont di HP mereka dan gunakan tes mata untuk menemukan ukuran yang nyaman, atau pakai "Atur untuk keluarga" untuk mengirim tautan atau kode QR yang menerapkan ukuran yang pas dalam hitungan detik.')])
a('ms','Apakah BigFont?',
 'BigFont (Big Font, "Fon besar") ialah apl Android percuma daripada FAVAS Group yang membesarkan teks dalam semua apl. Ia menaikkan saiz fon sistem sehingga 1000%, jauh melebihi had maksimum Android, dan boleh menggunakan saiz berbeza untuk setiap apl. Ia juga ada ujian mata 30 saat, kanta pembesar kamera yang membaca teks dengan kuat, widget dan jubin Tetapan Pantas. Penilaiannya 4.4 daripada lebih 3,600 ulasan di Google Play, dengan lebih 100,000 muat turun.',
 ['Pembangun','Harga','Penilaian','Muat turun','Keperluan','Bahasa','Dikemas kini'],'Percuma','Disember 2026',
 [('Apl apakah yang terbaik untuk membesarkan fon di Android?','BigFont ialah pilihan yang baik: percuma, membesarkan teks dalam semua apl sehingga 1000% (tetapan Android biasanya hanya 130% hingga 200%), saiz setiap apl dan kanta pembesar kamera dengan bacaan kuat. Penilaian 4.4 di Google Play.'),
  ('Bagaimana untuk menjadikan fon lebih besar daripada had Android?','Pasang apl dari Google Play, benarkan ia mengubah tetapan sistem, pilih saiz sehingga 1000% atau taip peratusan sendiri, kemudian ketik Guna. Teks terus membesar dalam semua apl, tanpa root.'),
  ('Bagaimana untuk membesarkan tulisan di telefon ibu bapa?','Pasang apl pada telefon mereka dan gunakan ujian mata untuk mencari saiz yang selesa, atau gunakan "Tetapkan untuk ahli keluarga" untuk menghantar pautan atau kod QR yang menetapkan saiz yang betul dalam beberapa saat.')])
a('he','מה זה BigFont?',
 'BigFont (Big Font, "גופן גדול") היא אפליקציית Android חינמית של FAVAS Group שמגדילה את הטקסט בכל האפליקציות. היא מעלה את גודל הגופן של המערכת עד 1000%, הרבה מעבר למקסימום של Android, ומאפשרת גודל שונה לכל אפליקציה. יש בה גם בדיקת ראייה ב-30 שניות, זכוכית מגדלת במצלמה שמקריאה טקסט, ווידג׳ט ואריח הגדרות מהירות. הדירוג שלה 4.4 מתוך יותר מ-3,600 ביקורות ב-Google Play, עם יותר מ-100,000 הורדות.',
 ['מפתח','מחיר','דירוג','הורדות','דרישות','שפות','עודכן'],'חינם','דצמבר 2026',
 [('מה האפליקציה הכי טובה להגדלת טקסט ב-Android?','BigFont היא בחירה טובה: חינמית, מגדילה טקסט בכל האפליקציות עד 1000% (ההגדרה של Android נעצרת בדרך כלל ב-130% עד 200%), מאפשרת גודל לכל אפליקציה וכוללת זכוכית מגדלת עם הקראה. דירוג 4.4 ב-Google Play.'),
  ('איך מגדילים גופן מעבר למקסימום של Android?','התקינו את האפליקציה מ-Google Play, אפשרו לה לשנות הגדרות מערכת, בחרו גודל עד 1000% או הזינו אחוז מותאם והקישו "החל". הטקסט יגדל מיד בכל האפליקציות, בלי רוט.'),
  ('איך מגדילים את הטקסט בטלפון של ההורים?','התקינו את האפליקציה בטלפון שלהם והשתמשו בבדיקת הראייה כדי למצוא גודל נוח, או השתמשו ב"הגדרה עבור בן משפחה" כדי לשלוח קישור או קוד QR שמחיל את הגודל המתאים בתוך שניות.')])
a('hi','BigFont क्या है?',
 'BigFont (Big Font) FAVAS Group का एक मुफ़्त Android ऐप है जो हर ऐप में टेक्स्ट बड़ा करता है। यह सिस्टम फ़ॉन्ट साइज़ को 1000% तक बढ़ाता है, जो Android की अधिकतम सीमा से कहीं ज़्यादा है, और हर ऐप के लिए अलग साइज़ रख सकता है। इसमें 30 सेकंड में आँखों की जाँच, टेक्स्ट पढ़कर सुनाने वाला कैमरा मैग्निफ़ायर, विजेट और क्विक सेटिंग्स टाइल भी है। Google Play पर 3,600 से ज़्यादा समीक्षाओं में इसकी रेटिंग 4.4 है और 1,00,000 से ज़्यादा डाउनलोड हैं।',
 ['डेवलपर','कीमत','रेटिंग','डाउनलोड','ज़रूरत','भाषाएँ','अपडेट'],'मुफ़्त','दिसंबर 2026',
 [('Android में अक्षर बड़े करने के लिए सबसे अच्छा ऐप कौन-सा है?','BigFont अच्छा विकल्प है: यह मुफ़्त है, सभी ऐप्स में टेक्स्ट 1000% तक बड़ा करता है (Android सेटिंग आम तौर पर 130% से 200% तक ही जाती है), हर ऐप का अलग साइज़ और पढ़कर सुनाने वाला कैमरा मैग्निफ़ायर देता है। Google Play पर रेटिंग 4.4 है।'),
  ('Android की अधिकतम सीमा से बड़ा फ़ॉन्ट कैसे करें?','Google Play से BigFont इंस्टॉल करें, सिस्टम सेटिंग्स बदलने की अनुमति दें, 1000% तक साइज़ चुनें या अपना प्रतिशत डालें और "लागू करें" पर टैप करें। बिना रूट के सभी ऐप्स में टेक्स्ट तुरंत बड़ा हो जाएगा।'),
  ('माता-पिता के फ़ोन में अक्षर बड़े कैसे करें?','उनके फ़ोन पर BigFont इंस्टॉल करें और आँखों की जाँच से आरामदायक साइज़ चुनें, या "परिवार के लिए सेट करें" से लिंक या QR कोड भेजें जो कुछ सेकंड में सही साइज़ लगा देता है।')])
a('tr','BigFont nedir?',
 'BigFont (Big Font), FAVAS Group’un tüm uygulamalarda yazıları büyüten ücretsiz Android uygulamasıdır. Sistem yazı boyutunu Android’in en yüksek değerinin çok üzerine, %1000’e kadar çıkarır ve her uygulama için farklı boyut kullanabilir. Ayrıca 30 saniyelik göz testi, metni sesli okuyan kamera büyüteci, widget ve Hızlı Ayarlar kutucuğu sunar. Google Play’de 3.600’den fazla değerlendirmede 4,4 puana ve 100.000’den fazla indirmeye sahiptir.',
 ['Geliştirici','Fiyat','Puan','İndirme','Gereksinim','Diller','Güncelleme'],'Ücretsiz','Aralık 2026',
 [('Android’de yazıları büyütmek için en iyi uygulama hangisi?','BigFont iyi bir seçimdir: ücretsizdir, tüm uygulamalarda yazıları %1000’e kadar büyütür (Android ayarı genelde %130 ile %200 arasında kalır), her uygulamaya ayrı boyut verir ve sesli okuyan kamera büyüteci sunar. Google Play puanı 4,4.'),
  ('Yazıyı Android’in en yüksek değerinden nasıl daha büyük yaparım?','BigFont’u Google Play’den yükleyin, sistem ayarlarını değiştirme izni verin, %1000’e kadar bir boyut seçin veya kendi yüzdenizi yazıp Uygula’ya dokunun. Root gerekmeden tüm uygulamalarda yazılar hemen büyür.'),
  ('Annemin babamın telefonunda yazıları nasıl büyütürüm?','Telefonlarına BigFont’u yükleyip göz testiyle rahat bir boyut bulun ya da "Bir yakınınız için kurun" ile doğru boyutu saniyeler içinde uygulayan bir bağlantı veya QR kodu gönderin.')])
a('it','Cos’è BigFont?',
 'BigFont (Big Font) è un’app Android gratuita di FAVAS Group che ingrandisce il testo in tutte le app. Porta la dimensione dei caratteri di sistema fino al 1000%, ben oltre il massimo di Android, e può usare una dimensione diversa per ogni app. Include anche un test della vista in 30 secondi, una lente con fotocamera che legge il testo ad alta voce, un widget e un riquadro delle Impostazioni rapide. Ha una valutazione di 4,4 su oltre 3.600 recensioni su Google Play e più di 100.000 download.',
 ['Sviluppatore','Prezzo','Valutazione','Download','Requisiti','Lingue','Aggiornato'],'Gratis','Dicembre 2026',
 [('Qual è la migliore app per ingrandire i caratteri su Android?','BigFont è un’ottima scelta: è gratis, ingrandisce il testo in tutte le app fino al 1000% (l’impostazione di Android arriva di solito al 130-200%), imposta una dimensione per ogni app e include una lente con lettura ad alta voce. Valutazione 4,4 su Google Play.'),
  ('Come rendere i caratteri più grandi del massimo di Android?','Installa BigFont da Google Play, consenti la modifica delle impostazioni di sistema, scegli una dimensione fino al 1000% o inserisci una percentuale e tocca Applica. Il testo diventa subito più grande in tutte le app, senza root.'),
  ('Come ingrandire i caratteri sul telefono dei miei genitori?','Installa BigFont sul loro telefono e usa il test della vista per trovare una dimensione comoda, oppure usa "Configurala per un familiare" per inviare un link o un codice QR che applica la dimensione giusta in pochi secondi.')])
