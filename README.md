# Tek Kamera ile Mesafe Ölçümü

Kamera görüntüsündeki kırmızı nesneyi (domates) HSV renk maskesiyle tespit eder ve benzer üçgenler yöntemiyle nesneye olan mesafeyi hesaplar.

## Yöntem

1. Bilinen mesafede (22 cm) çekilmiş referans görüntüde kırmızı nesnenin piksel genişliği bulunur ve odak uzunluğu hesaplanır:
   `odak = (piksel_genişlik × bilinen_mesafe) / gerçek_genişlik`
2. Canlı görüntüde aynı nesnenin piksel genişliğinden mesafe bulunur:
   `mesafe = (gerçek_genişlik × odak) / piksel_genişlik`

Kırmızı için HSV aralığı: `[161, 155, 84]` – `[179, 255, 255]`.

## Dosyalar

- `mesafe_olcumu.py` — Ana program: odak uzunluğunu bulur, kameradan mesafeyi ölçer.
- `kirmizi_tespit.py` — En büyük kırmızı nesneyi bulan ortak fonksiyon.
- `referans_domates.jpg` — Odak uzunluğu için referans görüntü.

## Gereksinimler

```bash
pip install opencv-python numpy
```

Çalıştırmak için: `python mesafe_olcumu.py` (çıkmak için `q`).
