# Canlı Kamera Atölyesi

Python ile Programlama dersinin son atölyesi. Kamera görüntüsüne (ya da örnek videoya) canlı filtre uygular, hareketi yakalar ve renkli bir kumaşı "görünmezlik pelerini"ne çevirir.

## Özellikler

| Adım | Dosya | Ne yapar? |
|---|---|---|
| 1 | `adim1_kamera.py` | Görüntüyü kare kare okuyup pencerede gösterir |
| 2 | `adim2_filtreler.py` | Tuşla filtre değiştirir, FPS'i ekrana yazar |
| 3 | `adim3_hareket.py` | İki kareyi karşılaştırır, hareketi çerçeveler, alarm fotoğrafı kaydeder |
| 4 | `adim4_pelerin.py` | Seçilen renkteki kumaşın yerine boş odayı koyar |
| 5 | `adim5_efektim.py` | Pop-art, Termal ve Dalga efektlerini gösterir |

## Örnek görüntüler

Görüntüler, `ornek/oda.mp4` videosundan programın fonksiyonlarıyla üretildi.

### Filtreler

![Altı filtre aynı karede](gorseller/filtreler.png)

### Hareket dedektörü

Kişi yürürken çerçeve çıkar, kıpırdamadan durunca hareket %0 olur.

![Yürüyen ve duran kişi](gorseller/hareket.png)

### Görünmezlik pelerini

Üstte kameranın gördüğü, altta programın çıktısı.

![Yeşil kumaşın yerinde boş oda görünüyor](gorseller/pelerin.png)

### Efektler

![Pop-art, Termal ve Dalga](gorseller/efektler.png)

## Kurulum

```
python -m pip install -r gereksinimler.txt
```

## Çalıştırma

Terminali proje klasöründe açın:

```
python adim2_filtreler.py
```

Programlar varsayılan olarak `ornek/oda.mp4` videosunu kullanır. Kendi kameranız için dosyanın başındaki satırı `KAYNAK = 0` yapın.

## Tuşlar

| Adım | Tuş | İşlev |
|---|---|---|
| Hepsi | `q` | Çıkış |
| 2 | `0`-`6` | Normal, Gri, Negatif, Sepya, Kenar, Eşik, Bulanık |
| 4 | `r` | Ortadaki karedeki rengi seç |
| 4 | `b` | Boş odayı arka plan olarak al (yeniden basınca sıfırlar) |
| 5 | Boşluk | Sıradaki efekt |

Örnek videoda pelerin için ilk 3 saniyede, oda boşken `b`'ye basın.

## Kontrol

```
python kontrol.py
```

Yazılan fonksiyonları kamera gerekmeden denetler. Beklenen sonuç: `7 / 7 tamam`.

## Klasör yapısı

```
src/core/   görüntü işlemleri: filtreler, hareket, pelerin, efektler
src/gui/    kamera ya da videodan kare okuma, pencerede gösterme
ornek/      örnek video
gorseller/  README görselleri
```

## Gizlilik

Alarm fotoğrafları yalnızca bilgisayardaki `cekilenler/` klasörüne yazılır. Bu klasör `.gitignore` içindedir, GitHub'a yüklenmez.

Başlangıç dosyaları, örnek video ve pencere döngülerinin bir kısmı ders kapsamında hazır verilmiştir.
