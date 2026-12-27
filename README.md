
<p align="center"><img src="assets/image/banner.svg" alt="Dizgin: toplu dosya adlandırma" width="100%"></p>

**Dizgin**, dosyalarınızın adlarını bilgisayarınızda, toplu olarak değiştiren ücretsiz bir masaüstü uygulamasıdır. Üyelik ve sunucu gerektirmez; dosyalarınız cihazınızdan çıkmaz.

<p align="center"><img src="assets/image/steps.svg" alt="Üç adım: seç, kuralı belirle, bitir" width="100%"></p>

## İndir ve kullan
Python kurmadan kullanmak için [**Dizgin’in son sürümünü indirin**](https://github.com/EnginArslan49/dizgin-python/releases/tag/dizgin), ardından indirdiğiniz EXE dosyasına çift tıklayın.

Windows SmartScreen uyarısı çıkarsa dosyayı yalnızca bu sayfadan indirdiğinizden emin olun.

## Arayüz
<a href="https://github.com/EnginArslan49/dizgin-python/blob/master/arayuzler/003-D%C3%BCzenleme%20Ekran%C4%B1.png">
  <img src="https://github.com/EnginArslan49/dizgin-python/blob/master/arayuzler/003-D%C3%BCzenleme%20Ekran%C4%B1.png?raw=true" alt="Dizgin düzenleme ekranı" width="90%">
</a>

## Web (HTML) sürümü
[Web (HTML) sürümünü inceleyin](https://github.com/EnginArslan49/dizgin-html)

## Özellikler
- Yeni ad, önek, sonek, bul/değiştir, numara, tarih, harf biçimi, Türkçe karakter temizleme, uzantı
- Ön izleme ve çakışma kontrolü, yüzdeli ilerleme, durdurma ve geri alma
- Kopyalama veya taşıma (“Dizgin - Engin ARSLAN” klasörü), yerinde adlandırma
- Türkçe, İngilizce, Fransızca, İspanyolca; aydınlık ve koyu tema

## Çalıştırma
Python 3.9 veya üzeri yeterlidir; ek kütüphane gerekmez.
```bash
git clone https://github.com/EnginArslan49/dizgin-python.git
cd dizgin-python
python Dizgin-Engin-ARSLAN.py
```

## Tek EXE derleme (Windows)
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name Dizgin-Engin-ARSLAN --icon assets/image/favicon.ico Dizgin-Engin-ARSLAN.py
```
Çıktı `dist/Dizgin-Engin-ARSLAN.exe` olur.

## Proje yapısı
```text
dizgin-python/
├── Arayuzler                Projenin arayüz görsellerinin bulunduğu klasör
├── assets/image/            README görselleri ve exe ikonu
├── Dizgin-Engin-ARSLAN.py   Geliştiriciler için projenin kaynak kodları
├── LICENSE.md               MIT lisansı
└── README.md                Proje tanıtımı
```

## Sorumluluk reddi
Dizgin “olduğu gibi” sunulur ve hiçbir garanti verilmez. Dosyalarınızı yedeklemek, ön izlemeyi kontrol etmek ve sonuçları doğrulamak kullanıcının sorumluluğundadır. Kullanımdan doğabilecek veri kaybı veya zararlardan geliştirici sorumlu tutulamaz.

## Lisans
[MIT Lisansı](LICENSE.md)

## Geliştirici
<p align="center"><b>Engin ARSLAN</b></p>
<p align="center">
  <a href="https://github.com/EnginArslan49/dizgin-python" title="GitHub"><img src="assets/image/icon-github.svg" alt="GitHub" width="32" height="32"></a>&nbsp;&nbsp;
  <a href="mailto:arslanengin3175@mail.com" title="E-posta"><img src="assets/image/icon-envelope-at-fill.svg" alt="E-posta" width="32" height="32"></a>&nbsp;&nbsp;
  <a href="https://www.instagram.com/49engn04" title="Instagram"><img src="assets/image/icon-instagram.svg" alt="Instagram" width="32" height="32"></a>&nbsp;&nbsp;
  <a href="https://www.youtube.com/@ramkafe" title="YouTube"><img src="assets/image/icon-youtube.svg" alt="YouTube" width="32" height="32"></a>&nbsp;&nbsp;
  <a href="https://www.linkedin.com/in/engin-arslan-49e04/" title="LinkedIn"><img src="assets/image/icon-linkedin.svg" alt="LinkedIn" width="32" height="32"></a>&nbsp;&nbsp;
</p>
