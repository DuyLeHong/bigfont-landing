# -*- coding: utf-8 -*-
K = "s1k s1h s1s before after s2k s2h s2s s3k s3h s3s s4k s4h s4s s5k s5h s5s s6k s6h s6s chat m1 m2 m3 size prevtxt apply custom eye eyeq eyeline result perapp a1 a2 a3 a4 a5 a6 lbl lbl2 t1 t2 t3 t4 contacts setup".split()
R = {}
R['vi'] = (dict(font='Noto Sans', dir='ltr'), [
'CHỮ TO','Chữ to hơn trong <em>mọi ứng dụng</em>','Đọc dễ dàng, đỡ mỏi mắt','Trước','Sau',
'TỚI 1000%','Chọn <em>cỡ chữ tùy ý</em>','Vượt xa giới hạn của Android',
'KIỂM TRA MẮT','Cỡ chữ hợp với bạn trong <em>30 giây</em>','Chạm vào dòng nhỏ nhất bạn đọc được',
'CỠ CHỮ RIÊNG','Mỗi ứng dụng <em>một cỡ chữ</em>','Tự đổi khi mở từng ứng dụng',
'KÍNH LÚP','Đọc <em>chữ nhỏ</em> bằng camera','Nhãn thuốc, thực đơn, hóa đơn',
'CHO GIA ĐÌNH','Lý tưởng cho <em>ông bà, cha mẹ</em>','Cài giúp người thân trong vài giây',
'Mẹ','Mẹ ơi, Chủ nhật về ăn cơm nhé?','Ừ con! Giờ mẹ đọc tin nhắn rõ lắm rồi!','Tuyệt quá! Hẹn mẹ 6 giờ nhé',
'Cỡ chữ','Chữ to đọc dễ hơn nhiều','Áp dụng','Tùy chỉnh','Kiểm tra mắt','Chạm vào dòng nhỏ nhất bạn đọc rõ','Đọc thật thoải mái','Cỡ chữ hợp với bạn: 180%',
'Cỡ chữ theo ứng dụng','Tin nhắn','Zalo','Email','Tin tức','Trình duyệt','Mặc định',
'Paracetamol 500 mg','Uống 1–2 viên mỗi 4–6 giờ. Không quá 8 viên trong 24 giờ.','Thu phóng','Đèn','Dừng hình','Tương phản','Danh bạ','Xong trong 3 lần chạm'],
['Nguyễn Văn An','Trần Thị Bình','Lê Minh Châu','Bà nội','Phạm Quốc Dũng','Hoàng Thu Hà'])
R['ko'] = (dict(font='Noto Sans KR', pkg='noto-sans-kr', dir='ltr'), [
'큰 글꼴','<em>모든 앱</em>의 글자를 크게','눈이 편안한 읽기','적용 전','적용 후',
'최대 1000%','<em>원하는 크기</em>를 선택','Android 기본 한도를 훨씬 넘어서',
'시력 테스트','<em>30초</em> 만에 딱 맞는 크기','편하게 읽히는 가장 작은 줄을 누르세요',
'앱별 글꼴 크기','<em>앱마다</em> 다른 글꼴 크기','앱을 열면 자동으로 바뀝니다',
'돋보기','카메라로 <em>작은 글씨</em>를 읽으세요','약 설명서, 메뉴판, 고지서',
'가족을 위해','<em>부모님</em>께 꼭 맞는 앱','몇 초 만에 대신 설정해 드리세요',
'엄마','엄마, 일요일에 저녁 드시러 오세요?','그래! 이제 네 메시지가 잘 보여!','좋아요! 6시에 봬요',
'글꼴 크기','큰 글씨는 읽기 편해요','적용','직접 설정','시력 테스트','잘 읽히는 가장 작은 줄을 누르세요','편안하게 읽기','추천 크기: 180%',
'앱별 글꼴 크기','메시지','카카오톡','이메일','뉴스','브라우저','기본값',
'타이레놀 500mg','4~6시간마다 1~2정 복용. 24시간 동안 8정을 넘기지 마세요.','확대','조명','정지','대비','연락처','3번 터치로 완료'],
['김민준','이서연','박지훈','할머니','최현우','정수빈'])
R['ja'] = (dict(font='Noto Sans JP', pkg='noto-sans-jp', dir='ltr'), [
'文字サイズ拡大','<em>すべてのアプリ</em>で文字を大きく','目にやさしく、読みやすく','使用前','使用後',
'最大1000%','<em>好きな大きさ</em>を選べる','Android の上限をはるかに超える',
'視力チェック','<em>30秒</em>でぴったりのサイズ','楽に読める一番小さい行をタップ',
'アプリ別サイズ','<em>アプリごと</em>に文字サイズ','アプリを開くと自動で切り替え',
'拡大鏡','カメラで<em>小さな文字</em>も読める','薬の説明書、メニュー、請求書',
'家族のために','<em>親や祖父母</em>にぴったり','数秒で代わりに設定できます',
'お母さん','お母さん、日曜日に晩ごはん食べに来る？','行くよ！メッセージがよく見えるようになった！','よかった！6時に待ってるね',
'文字サイズ','大きな文字は読みやすい','適用','カスタム','視力チェック','はっきり読める一番小さい行をタップ','楽に読めます','おすすめ：180%',
'アプリ別の文字サイズ','メッセージ','LINE','メール','ニュース','ブラウザ','標準',
'解熱鎮痛薬 500mg','4〜6時間ごとに1〜2錠服用。24時間で8錠を超えないこと。','ズーム','ライト','停止','コントラスト','連絡先','3タップで完了'],
['佐藤 健','鈴木 花子','高橋 翔','おばあちゃん','田中 誠','伊藤 美咲'])
R['ru'] = (dict(font='Noto Sans', dir='ltr'), [
'КРУПНЫЙ ШРИФТ','Крупный текст во <em>всех приложениях</em>','Легко читать, глаза не устают','До','После',
'ДО 1000%','Выберите <em>любой размер</em>','Намного больше лимита Android',
'ПРОВЕРКА ЗРЕНИЯ','Ваш размер за <em>30 секунд</em>','Нажмите на самую мелкую строку, которую читаете',
'РАЗМЕР ДЛЯ ПРИЛОЖЕНИЙ','Свой размер <em>для каждого</em> приложения','Меняется сам при открытии',
'ЛУПА','Читайте <em>мелкий шрифт</em> камерой','Инструкции, меню, счета',
'ДЛЯ СЕМЬИ','Идеально для <em>родителей</em>','Настройте им за секунды',
'Мама','Мам, придёшь на ужин в воскресенье?','Конечно! Теперь я легко читаю твои сообщения!','Отлично! Ждём в 18:00',
'Размер шрифта','Крупный текст легко читать','Применить','Свой','Проверка зрения','Нажмите самую мелкую строку, которую видите чётко','Читайте с комфортом','Ваш размер: 180%',
'Размер по приложениям','Сообщения','Telegram','Почта','Новости','Браузер','Обычный',
'Парацетамол 500 мг','По 1–2 таблетки каждые 4–6 часов. Не более 8 таблеток в сутки.','Зум','Свет','Стоп','Контраст','Контакты','Готово за 3 касания'],
['Анна Иванова','Сергей Петров','Ольга Смирнова','Бабушка','Дмитрий Козлов','Елена Попова'])
R['id'] = (dict(font='Noto Sans', dir='ltr'), [
'HURUF BESAR','Huruf lebih besar di <em>semua aplikasi</em>','Mudah dibaca, mata tidak lelah','Sebelum','Sesudah',
'HINGGA 1000%','Pilih <em>ukuran apa saja</em>','Jauh melebihi batas Android',
'TES MATA','Ukuran pas dalam <em>30 detik</em>','Ketuk baris terkecil yang bisa Anda baca',
'UKURAN PER APLIKASI','Ukuran berbeda <em>tiap aplikasi</em>','Berganti otomatis saat aplikasi dibuka',
'KACA PEMBESAR','Baca <em>tulisan kecil</em> dengan kamera','Label obat, menu, tagihan',
'UNTUK KELUARGA','Cocok untuk <em>orang tua</em>','Atur untuk mereka dalam hitungan detik',
'Ibu','Bu, Minggu datang makan malam ya?','Iya! Sekarang pesanmu jelas sekali!','Asyik! Sampai jam 6 ya',
'Ukuran huruf','Huruf besar lebih mudah dibaca','Terapkan','Kustom','Tes mata','Ketuk baris terkecil yang jelas terbaca','Baca dengan nyaman','Ukuran ideal Anda: 180%',
'Ukuran per aplikasi','Pesan','WhatsApp','Email','Berita','Browser','Default',
'Paracetamol 500 mg','Minum 1–2 tablet setiap 4–6 jam. Jangan lebih dari 8 tablet dalam 24 jam.','Zoom','Lampu','Bekukan','Kontras','Kontak','Selesai dalam 3 ketukan'],
['Budi Santoso','Siti Rahma','Andi Wijaya','Nenek','Rina Kusuma','Agus Pratama'])
R['ms'] = (dict(font='Noto Sans', dir='ltr'), [
'FON BESAR','Teks lebih besar dalam <em>semua apl</em>','Mudah dibaca, mata tidak penat','Sebelum','Selepas',
'SEHINGGA 1000%','Pilih <em>apa-apa saiz</em>','Jauh melebihi had Android',
'UJIAN MATA','Saiz sesuai dalam <em>30 saat</em>','Ketik baris terkecil yang anda boleh baca',
'SAIZ SETIAP APL','Saiz berbeza <em>untuk setiap apl</em>','Bertukar sendiri apabila apl dibuka',
'KANTA PEMBESAR','Baca <em>tulisan kecil</em> dengan kamera','Label ubat, menu, bil',
'UNTUK KELUARGA','Sesuai untuk <em>ibu bapa</em>','Tetapkan untuk mereka dalam beberapa saat',
'Mak','Mak, datang makan malam hari Ahad?','Boleh! Sekarang mesej kamu jelas sangat!','Bagus! Jumpa pukul 6',
'Saiz fon','Fon besar mudah dibaca','Guna','Tersuai','Ujian mata','Ketik baris terkecil yang jelas dibaca','Baca dengan selesa','Saiz sesuai anda: 180%',
'Saiz fon setiap apl','Mesej','WhatsApp','E-mel','Berita','Pelayar','Lalai',
'Paracetamol 500 mg','Ambil 1–2 biji setiap 4–6 jam. Jangan lebih 8 biji dalam 24 jam.','Zum','Lampu','Beku','Kontras','Kenalan','Siap dalam 3 ketikan'],
['Ahmad Faiz','Nurul Aina','Lim Wei Ming','Nenek','Siti Aisyah','Raj Kumar'])
R['he'] = (dict(font='Noto Sans Hebrew', pkg='noto-sans-hebrew', dir='rtl'), [
'גופן גדול','טקסט גדול יותר <em>בכל האפליקציות</em>','קריאה נוחה לעיניים','לפני','אחרי',
'עד 1000%','בחרו <em>כל גודל</em>','הרבה מעבר למגבלה של Android',
'בדיקת ראייה','הגודל המתאים ב-<em>30 שניות</em>','הקישו על השורה הקטנה ביותר שאתם קוראים',
'גודל לכל אפליקציה','גודל שונה <em>לכל אפליקציה</em>','מתחלף לבד כשפותחים אפליקציה',
'זכוכית מגדלת','קראו <em>אותיות קטנות</em> במצלמה','עלוני תרופות, תפריטים, חשבונות',
'למשפחה','מושלם <em>להורים ולסבים</em>','הגדירו עבורם תוך שניות',
'אמא','אמא, באה לארוחת ערב ביום שישי?','בטח! עכשיו אני קוראת את ההודעות שלך בקלות!','מעולה! נתראה ב-18:00',
'גודל גופן','טקסט גדול קל לקריאה','החל','מותאם','בדיקת ראייה','הקישו על השורה הקטנה ביותר שקריאה בבירור','קריאה בנוחות','הגודל שלך: 180%',
'גודל לפי אפליקציה','הודעות','WhatsApp','אימייל','חדשות','דפדפן','ברירת מחדל',
'אקמול 500 מ"ג','1–2 טבליות כל 4–6 שעות. לא יותר מ-8 טבליות ביממה.','זום','פנס','הקפא','ניגודיות','אנשי קשר','מוכן ב-3 הקשות'],
['נועה כהן','דוד לוי','מיכל מזרחי','סבתא','יוסי פרץ','שירה ביטון'])
R['hi'] = (dict(font='Noto Sans Devanagari', pkg='noto-sans-devanagari', dir='ltr'), [
'बड़ा टेक्स्ट','<em>सभी ऐप्स</em> में बड़ा टेक्स्ट','आसानी से पढ़ें, आँखों को आराम','पहले','बाद में',
'1000% तक','<em>कोई भी साइज़</em> चुनें','Android की सीमा से कहीं ज़्यादा',
'आँखों की जाँच','<em>30 सेकंड</em> में सही साइज़','सबसे छोटी पढ़ी जाने वाली लाइन पर टैप करें',
'हर ऐप का साइज़','<em>हर ऐप</em> के लिए अलग साइज़','ऐप खोलते ही अपने-आप बदलता है',
'मैग्निफ़ायर','कैमरे से <em>छोटे अक्षर</em> पढ़ें','दवा के लेबल, मेन्यू, बिल',
'परिवार के लिए','<em>माता-पिता</em> के लिए बेहतरीन','कुछ सेकंड में उनके लिए सेट करें',
'माँ','माँ, रविवार को खाने पर आओगी?','हाँ! अब तुम्हारे मैसेज साफ़ दिखते हैं!','बढ़िया! शाम 6 बजे मिलते हैं',
'फ़ॉन्ट साइज़','बड़ा टेक्स्ट पढ़ना आसान','लागू करें','कस्टम','आँखों की जाँच','सबसे छोटी साफ़ पढ़ी जाने वाली लाइन पर टैप करें','आराम से पढ़ें','आपका सही साइज़: 180%',
'हर ऐप का फ़ॉन्ट साइज़','मैसेज','WhatsApp','ईमेल','समाचार','ब्राउज़र','डिफ़ॉल्ट',
'पैरासिटामोल 500 mg','हर 4–6 घंटे में 1–2 गोली लें। 24 घंटे में 8 से ज़्यादा नहीं।','ज़ूम','लाइट','रोकें','कंट्रास्ट','संपर्क','3 टैप में तैयार'],
['राहुल शर्मा','प्रिया वर्मा','अमित सिंह','दादी माँ','सुनीता गुप्ता','विकास यादव'])
R['tr'] = (dict(font='Noto Sans', dir='ltr'), [
'BÜYÜK YAZI','<em>Tüm uygulamalarda</em> daha büyük yazı','Kolay okuma, yorulmayan gözler','Önce','Sonra',
"1000%'E KADAR",'<em>İstediğin boyutu</em> seç',"Android'in sınırının çok ötesinde",
'GÖZ TESTİ','<em>30 saniyede</em> ideal boyut','Okuyabildiğin en küçük satıra dokun',
'UYGULAMAYA ÖZEL','<em>Her uygulamaya</em> ayrı boyut','Uygulama açılınca kendiliğinden değişir',
'BÜYÜTEÇ','Kamerayla <em>küçük yazıları</em> oku','İlaç prospektüsü, menü, faturalar',
'AİLE İÇİN','<em>Anne ve babalar</em> için ideal','Saniyeler içinde onlar için ayarla',
'Annem','Anne, pazar akşam yemeğe gelir misin?','Gelirim! Artık mesajlarını rahatça okuyorum!','Harika! Saat 18:00’de görüşürüz',
'Yazı boyutu','Büyük yazı kolay okunur','Uygula','Özel','Göz testi','Net okuduğun en küçük satıra dokun','Rahat okuyun','İdeal boyutun: %180',
'Uygulamaya göre boyut','Mesajlar','WhatsApp','E-posta','Haberler','Tarayıcı','Varsayılan',
'Parol 500 mg','4–6 saatte bir 1–2 tablet alın. 24 saatte 8 tableti geçmeyin.','Yakınlaştır','Işık','Dondur','Kontrast','Kişiler','3 dokunuşta hazır'],
['Ayşe Yılmaz','Mehmet Kaya','Elif Demir','Babaanne','Mustafa Çelik','Zeynep Şahin'])
R['it'] = (dict(font='Noto Sans', dir='ltr'), [
'CARATTERI GRANDI','Testo più grande in <em>tutte le app</em>','Lettura facile per occhi stanchi','Prima','Dopo',
'FINO AL 1000%','Scegli <em>qualsiasi dimensione</em>','Molto oltre il limite di Android',
'TEST DELLA VISTA','La tua misura in <em>30 secondi</em>','Tocca la riga più piccola che leggi',
'DIMENSIONE PER APP','Una dimensione <em>per ogni app</em>','Cambia da sola quando apri l’app',
'LENTE','Leggi le <em>scritte piccole</em> con la fotocamera','Bugiardini, menu e bollette',
'PER LA FAMIGLIA','Ideale per <em>genitori e nonni</em>','Configurala per loro in pochi secondi',
'Mamma','Mamma, vieni a cena domenica?','Certo! Ora leggo bene i tuoi messaggi!','Perfetto! Ci vediamo alle 18',
'Dimensione carattere','Il testo grande si legge meglio','Applica','Personalizza','Test della vista','Tocca la riga più piccola che leggi bene','Leggi comodamente','La tua misura: 180%',
'Dimensione per app','Messaggi','WhatsApp','Email','Notizie','Browser','Predefinita',
'Paracetamolo 500 mg','Assumere 1–2 compresse ogni 4–6 ore. Non superare 8 compresse in 24 ore.','Zoom','Luce','Blocca','Contrasto','Contatti','Pronto in 3 tocchi'],
['Giulia Rossi','Marco Bianchi','Francesca Romano','Nonna Lucia','Luca Esposito','Sara Ricci'])
def build():
    out = {}
    for k,(meta,vals,names) in R.items():
        assert len(vals)==len(K),(k,len(vals),len(K))
        d = dict(meta); d.update(zip(K,vals)); d['names']=names; out[k]=d
    return out
