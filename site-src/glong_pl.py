# -*- coding: utf-8 -*-
gl('pl',
'''
T: Rozmiar czcionki a rozmiar wyświetlania w Androidzie: czym się różnią i co zmienić?
D: Rozmiar czcionki, rozmiar wyświetlania, pogrubiony tekst i powiększenie ułatwiają czytanie na telefonie z Androidem, ale każde z nich działa inaczej. Ten poradnik wyjaśnia, co zmienia każde ustawienie, kiedy go używać i jak przekroczyć wbudowany limit.
A: Rozmiar czcionki zmienia tylko tekst. Rozmiar wyświetlania powiększa wszystko: tekst, ikony, przyciski i obrazy. Powiększenie na chwilę przybliża część ekranu. Jeśli trudno Ci przeczytać tekst, najpierw zwiększ rozmiar czcionki. Jeśli trudno też trafiać w przyciski, zwiększ również rozmiar wyświetlania. Jeśli największy rozmiar czcionki nadal jest za mały, bezpłatna aplikacja BigFont zwiększa go nawet do 1000%.
H: Co zmienia rozmiar czcionki
P: Rozmiar czcionki to ustawienie, którego potrzebuje większość osób. Powiększa litery w wiadomościach, kontaktach, poczcie, ustawieniach i we wszystkich aplikacjach, które stosują się do ustawienia systemowego, a ikony i obrazy pozostają bez zmian. Ponieważ rośnie tylko tekst, układ aplikacji zostaje taki sam, po prostu czyta się wygodniej.
P: Znajdziesz je w Ustawieniach, w sekcji Wyświetlacz, zwykle pod nazwą Rozmiar czcionki albo Rozmiar i styl czcionki. Suwak zatrzymuje się na maksimum ustalonym przez Androida: 200% w Androidzie 14 i nowszych oraz około 130% w starszych wersjach. Niektórzy producenci dodają jeden lub dwa poziomy, ale dla wielu osób słabowidzących to wciąż za mało.
H: Co zmienia rozmiar wyświetlania
P: Rozmiar wyświetlania, w telefonach Samsung nazywany Powiększeniem ekranu, skaluje cały interfejs. Tekst robi się większy, a razem z nim ikony, przyciski, klawiatura i obrazy. Pomaga, gdy problemem są zbyt małe przyciski, na przykład gdy często trafiasz w niewłaściwy klawisz.
P: Coś za coś: ubywa miejsca. Przy dużym rozmiarze wyświetlania na ekranie mieści się mniej treści, więc częściej przewijasz, a niektóre aplikacje przechodzą na ciasny układ. Większość telefonów oferuje tylko trzy lub cztery poziomy, więc nie zastąpi to dużo większej czcionki.
H: Co dają pogrubiony tekst i wysoki kontrast
P: Pogrubiony tekst pogrubia każdą literę, a tekst o wysokim kontraście dodaje kontur lub mocniejszy kolor wokół słów. Żadne z nich nie powiększa tekstu, ale cienkie szare litery są dużo wyraźniejsze, zwłaszcza na dworze. Nie zajmują miejsca na ekranie, więc warto je włączyć razem z większą czcionką.
H: Co robi powiększenie
P: Powiększenie to tymczasowy zoom. Po włączeniu go w Ustawieniach, w sekcji Ułatwienia dostępu, dotykasz skrótu albo trzykrotnie stukasz w ekran, a telefon przybliża obraz jak lupa; potem przesuwasz widok dwoma palcami. Sprawdza się idealnie, gdy od czasu do czasu chcesz zobaczyć drobny szczegół, na przykład podpis pod zdjęciem albo nazwę ulicy na mapie.
P: Do codziennego czytania jest męczące, bo powiększony widok trzeba przesuwać w lewo i w prawo, żeby śledzić każdy wiersz. Jeśli potrzebujesz powiększenia codziennie, masz ustawioną za małą czcionkę.
H: Które ustawienie zmienić?
L: Tekst jest za mały, ale przyciski są w porządku: zwiększ rozmiar czcionki.
L: Tekst i przyciski są za małe: zwiększ rozmiar czcionki i rozmiar wyświetlania.
L: Litery wyglądają na cienkie lub blade: włącz pogrubiony tekst i tekst o wysokim kontraście.
L: Chcesz tylko zobaczyć mały szczegół: użyj powiększenia.
L: Maksymalny rozmiar czcionki nie wystarcza: użyj BigFont, aby przekroczyć limit.
H: Jak przekroczyć maksymalny rozmiar czcionki
P: BigFont to bezpłatna aplikacja na Androida, która ustawia systemowy rozmiar czcionki na dowolną wartość od 100% do 1000%. Działa we wszystkich aplikacjach, nie wymaga roota i pokazuje podgląd przed zastosowaniem. Zawiera też 30-sekundowe badanie wzroku, które podpowiada wygodny rozmiar.
S: Zainstaluj BigFont :: Pobierz aplikację bezpłatnie z Google Play i otwórz ją.
S: Zezwól na modyfikowanie ustawień systemu :: Android pyta o to tylko raz. Włącz przełącznik i wróć do aplikacji.
S: Wybierz rozmiar :: Zrób badanie wzroku, wybierz poziom z listy albo wpisz własną wartość procentową, a potem zobacz podgląd.
S: Dotknij Zastosuj :: Nowy rozmiar pojawia się od razu we wszystkich aplikacjach, które stosują się do systemowego rozmiaru czcionki.
P: Zacznij od umiarkowanej wartości, na przykład 150% lub 200%, i używaj jej przez jeden dzień. Bardzo duże rozmiary mogą ucinać tekst w niektórych aplikacjach, więc zwiększaj stopniowo i tylko dla tych aplikacji ustaw mniejszy rozmiar.
H: Najczęstsze pytania
Q: Czy rozmiar czcionki to to samo co rozmiar wyświetlania? :: Nie. Rozmiar czcionki skaluje tylko tekst. Rozmiar wyświetlania skaluje cały interfejs, razem z ikonami i przyciskami.
Q: Dlaczego niektóre aplikacje ignorują mój rozmiar czcionki? :: Niektóre aplikacje, głównie gry i aplikacje z własnym wyglądem, używają stałych rozmiarów tekstu i nie stosują się do ustawienia systemowego. Rozmiar wyświetlania i powiększenie nadal w nich działają.
Q: Czy większa czcionka spowalnia telefon albo zużywa więcej baterii? :: Nie. Rozmiar czcionki to tylko ustawienie wyświetlania. Nie wpływa na szybkość ani na czas pracy baterii.
Q: Czy mogę cofnąć zmianę? :: Tak. Przesuń suwak z powrotem w Ustawieniach albo dotknij resetowania w BigFont, aby od razu wrócić do 100%.
''',
'''
T: Jak ustawić inny rozmiar czcionki dla każdej aplikacji w Androidzie
D: Android ma tylko jeden rozmiar czcionki dla całego telefonu. Ten poradnik pokazuje, jak nadać każdej aplikacji własny rozmiar, na przykład duży tekst w komunikatorze i zwykły tekst w mapach, za pomocą bezpłatnej aplikacji BigFont.
A: Sam Android nie potrafi ustawić rozmiaru czcionki dla pojedynczej aplikacji: systemowy rozmiar czcionki dotyczy całego telefonu. Aby używać różnych rozmiarów, zainstaluj bezpłatną aplikację BigFont, włącz funkcję rozmiaru dla aplikacji i wybierz wartość procentową dla każdej wybranej aplikacji. Od tej pory BigFont automatycznie zmienia rozmiar za każdym razem, gdy otwierasz jedną z nich.
H: Dlaczego jeden rozmiar nie pasuje do każdej aplikacji
P: Aplikacje są projektowane bardzo różnie. Komunikator to prawie sam tekst, więc duża czcionka sprawia, że czyta się wygodnie. Aplikacja bankowa, mapy albo sklep mieszczą na jednym ekranie wiele liczb i przycisków, a ta sama duża czcionka może wypchnąć tekst poza krawędź albo zasłonić przyciski.
P: Dlatego osoby potrzebujące dużego tekstu często godzą się na kompromis: czcionkę zbyt małą do czytania wiadomości, bo większa psuje jedną lub dwie aplikacje. Dzięki własnemu rozmiarowi dla każdej aplikacji ten kompromis nie jest już potrzebny.
H: Co oferuje sam Android
P: W Ustawieniach możesz zmienić rozmiar czcionki i rozmiar wyświetlania, ale oba działają wszędzie. Nowsze wersje Androida pozwalają wybrać język dla pojedynczej aplikacji, ale nie ma podobnej opcji dla rozmiaru tekstu. Niektóre aplikacje mają własne ustawienie, na przykład rozmiar czcionki w WhatsAppie albo powiększenie tekstu w Chrome, ale każde działa tylko w tej jednej aplikacji i trzeba je ustawiać po kolei.
H: Jak ustawić rozmiar dla aplikacji w BigFont
S: Zainstaluj BigFont :: Pobierz aplikację bezpłatnie z Google Play. Działa na Androidzie 7.0 i nowszych i nie wymaga roota.
S: Wybierz rozmiar ogólny :: Wybierz rozmiar czcionki dla całego telefonu i dotknij Zastosuj. Zezwól aplikacji na modyfikowanie ustawień systemu, gdy Android o to zapyta.
S: Włącz rozmiar dla aplikacji :: Otwórz funkcję rozmiaru dla aplikacji i po wyświetleniu prośby włącz usługę ułatwień dostępu BigFont. Aplikacja używa jej tylko po to, by wiedzieć, która aplikacja jest otwarta.
S: Wybierz aplikację i rozmiar :: Wybierz aplikację z listy i ustaw dla niej własną wartość procentową. Powtórz to dla każdej aplikacji, która potrzebuje innego rozmiaru.
S: Korzystaj z telefonu jak zwykle :: Gdy otworzysz jedną z tych aplikacji, tekst zmieni się na jej rozmiar. Gdy z niej wyjdziesz, wróci rozmiar ogólny.
H: Rozmiary, które sprawdzają się w praktyce
P: Nie ma idealnej liczby, bo wzrok i ekrany są różne, ale od tych wartości warto zacząć. Skoryguj je po dniu używania.
L: Czaty i komunikatory: duży rozmiar, na przykład od 160% do 200%, bo to prawie sam tekst.
L: Poczta i aplikacje do czytania: rozmiar średni lub duży, na przykład od 140% do 160%.
L: Przeglądarki: rozmiar średni, na przykład od 120% do 140%, bo strony internetowe mają też własne powiększenie.
L: Aplikacje bankowe, mapy i sklepy: mniejszy rozmiar, na przykład od 100% do 120%, żeby tabele i przyciski nadal się mieściły.
H: Dlaczego BigFont potrzebuje usługi ułatwień dostępu
P: Aby zmienić rozmiar we właściwym momencie, BigFont musi wiedzieć, która aplikacja jest na pierwszym planie. W Androidzie niezawodnym sposobem, żeby to sprawdzić, jest usługa ułatwień dostępu. BigFont używa jej wyłącznie do tej opcjonalnej funkcji. Nie zbiera ani nie udostępnia tego, co widzisz lub wpisujesz, a usługę możesz w każdej chwili wyłączyć w Ustawieniach, w sekcji Ułatwienia dostępu. Wszystkie pozostałe funkcje aplikacji działają bez niej.
H: Wskazówki i rozwiązywanie problemów
L: Jeśli rozmiar nie zmienia się po otwarciu aplikacji, sprawdź, czy usługa ułatwień dostępu jest nadal włączona. Niektóre telefony wyłączają ją po aktualizacji lub ponownym uruchomieniu.
L: W telefonach z agresywnym oszczędzaniem baterii zezwól BigFont na działanie w tle, aby zmiana rozmiaru była natychmiastowa.
L: Jeśli jeden z ekranów aplikacji wygląda na rozjechany, zmniejsz rozmiar tylko dla tej aplikacji, a pozostałe zostaw bez zmian.
L: Aby wrócić do jednego rozmiaru, wyłącz funkcję rozmiaru dla aplikacji. Rozmiar ogólny zostaje zachowany.
H: Najczęstsze pytania
Q: Czy Android może ustawić rozmiar czcionki dla aplikacji bez dodatkowej aplikacji? :: Nie. Systemowy rozmiar czcionki dotyczy wszystkich aplikacji. Tylko niektóre mają własne ustawienie tekstu.
Q: Czy funkcja rozmiaru dla aplikacji jest bezpłatna? :: Tak. To część BigFont, aplikacji, którą pobierzesz bezpłatnie.
Q: Czy działa na telefonach Samsung, Xiaomi, OPPO i innych marek? :: Tak. Działa na telefonach i tabletach najważniejszych marek, także składanych, z Androidem 7.0 lub nowszym.
Q: Czy włączenie usługi ułatwień dostępu jest bezpieczne? :: BigFont używa usługi tylko do wykrywania otwartej aplikacji na potrzeby tej funkcji i nie zbiera ani nie udostępnia zawartości ekranu. Możesz ją wyłączyć w dowolnej chwili.
''',
'''
T: Za mała czcionka w telefonie? 9 sposobów, jak powiększyć tekst i wygodniej czytać na Androidzie
D: Kompletny poradnik, jak sprawić, by telefon z Androidem mniej męczył oczy: większy i grubszy tekst, większe przyciski, lepszy kontrast, ciemny motyw, zoom, czytanie na głos i lupa do drobnego druku.
A: Aby na telefonie z Androidem czytało się wygodniej, najpierw zwiększ rozmiar czcionki, potem włącz pogrubiony tekst i wysoki kontrast, zwiększ rozmiar wyświetlania, jeśli trudno trafiać w przyciski, a na koniec włącz ciemny motyw i ustaw wygodną jasność, żeby ekran nie raził. Jeśli największy wbudowany rozmiar czcionki nadal jest za mały, bezpłatna aplikacja BigFont zwiększa go nawet do 1000% i dodaje lupę z aparatem, która czyta drukowany tekst na głos.
H: 1. Zwiększ rozmiar czcionki
P: Ta zmiana pomaga najbardziej. Otwórz Ustawienia, przejdź do sekcji Wyświetlacz i przesuń suwak Rozmiar czcionki w prawo. Tekst w wiadomościach, kontaktach, poczcie i większości aplikacji od razu rośnie. Android zatrzymuje się na 200% w wersji 14 i nowszych oraz na około 130% w starszych.
H: 2. Ustaw czcionkę większą niż maksimum Androida
P: Jeśli ostatni poziom suwaka nie wystarcza, zainstaluj BigFont z Google Play. Aplikacja ustawia rozmiar czcionki na dowolną wartość od 100% do 1000% we wszystkich aplikacjach, bez roota, a 30-sekundowe badanie wzroku podpowiada rozmiar dopasowany do Twoich oczu. Dla wielu seniorów i osób słabowidzących maksimum Androida to za mało, a to najprostszy sposób, żeby je przekroczyć.
H: 3. Włącz pogrubiony tekst i wysoki kontrast
P: W tym samym menu Wyświetlacz albo Ułatwienia dostępu włącz Pogrubiony tekst i Tekst o wysokim kontraście. Litery stają się grubsze i ciemniejsze, co bardzo pomaga przy cienkim szarym tekście na białym tle. Te opcje nie zajmują dodatkowego miejsca na ekranie.
H: 4. Zwiększ rozmiar wyświetlania
P: Rozmiar wyświetlania, czyli Powiększenie ekranu w Samsungu, powiększa ikony, przyciski i klawiaturę razem z tekstem. Używaj go, gdy często nie trafiasz w klawisz lub przycisk, w który celujesz. Zwiększaj po jednym poziomie, bo na każdym ekranie zmieści się mniej treści.
H: 5. Ciemny motyw i jasność: niech ekran nie razi
P: Jasny biały ekran męczy oczy, zwłaszcza wieczorem. Ciemny motyw pokazuje jasny tekst na ciemnym tle i dla wielu osób o wrażliwych oczach jest przyjemniejszy. Zostaw włączoną automatyczną jasność, żeby ekran dopasowywał się do oświetlenia w pomieszczeniu, a po zmroku wypróbuj tryb podświetlenia nocnego lub ochrony wzroku.
H: 6. Nadaj każdej aplikacji własny rozmiar
P: Rozmiar idealny w komunikatorze może być za duży dla map lub banku. Dzięki funkcji rozmiaru dla aplikacji w BigFont czytasz wiadomości przy 180%, a resztę zostawiasz na 120%. Aplikacja sama przełącza rozmiar, gdy otwierasz którąś z nich.
H: 7. Włącz powiększenie, gdy chcesz zobaczyć szczegół
P: Włącz Powiększenie w Ustawieniach, w sekcji Ułatwienia dostępu. Skrót lub trzy stuknięcia przybliżają dowolną część ekranu, co przydaje się przy zdjęciach, mapach i aplikacjach ignorujących rozmiar czcionki. W przeglądarce możesz też rozsunąć dwa palce albo zwiększyć powiększenie tekstu w jej ustawieniach.
H: 8. Niech telefon czyta za Ciebie
P: Gdy oczy są zmęczone, łatwiej słuchać niż czytać. Funkcja Przeczytaj na głos w sekcji Ułatwienia dostępu czyta na głos wszystko, czego dotkniesz na ekranie. TalkBack idzie dalej i opisuje wszystko na ekranie, co pomaga osobom, które prawie go nie widzą.
H: 9. Lupa w telefonie: aparat powiększy drobny druk
P: Drobny druk jest nie tylko w telefonie. Lupa w BigFont używa aparatu, by powiększyć etykiety leków, rachunki i menu nawet 8 razy, ma latarkę, przycisk zatrzymania obrazu i wysoki kontrast oraz potrafi czytać drukowany tekst na głos.
H: Szybka konfiguracja w dwie minuty
S: Zwiększ rozmiar czcionki :: W Ustawieniach, w sekcji Wyświetlacz, zwiększ rozmiar czcionki suwakiem albo użyj BigFont, jeśli potrzebujesz więcej niż maksimum.
S: Włącz pogrubiony tekst :: W tym samym menu włącz pogrubiony tekst i tekst o wysokim kontraście.
S: Wybierz ciemny motyw :: Włącz ciemny motyw i automatyczną jasność.
S: Dodaj skrót :: Umieść widżet lub kafelek Szybkich ustawień BigFont pod ręką, aby zmieniać rozmiar jednym dotknięciem.
H: Najczęstsze pytania
Q: Jak najszybciej powiększyć tekst w Androidzie? :: Otwórz Ustawienia, przejdź do sekcji Wyświetlacz i zwiększ rozmiar czcionki. Aby przekroczyć maksimum, zainstaluj BigFont i wybierz rozmiar do 1000%.
Q: Jaki rozmiar czcionki jest najlepszy dla seniorów? :: To zależy od wzroku i wielkości ekranu. Zacznij od badania wzroku w BigFont i przejdź o poziom wyżej, jeśli czytanie nadal wymaga wysiłku.
Q: Czy ciemny motyw naprawdę jest lepszy dla oczu? :: W słabo oświetlonych pomieszczeniach ekran mniej razi i wiele osób uważa ciemny motyw za wygodniejszy. W świetle dziennym ciemny tekst na jasnym tle może być łatwiejszy do czytania, więc wybierz to, co jest dla Ciebie wygodniejsze.
Q: Czy te ustawienia działają na każdym telefonie z Androidem? :: Tak, choć nazwy menu różnią się nieco między markami. Wpisz „rozmiar czcionki” w wyszukiwarce Ustawień, a trafisz we właściwe miejsce.
''')
