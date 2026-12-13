"""Tek kamera ile kırmızı nesneye (domates) olan mesafeyi ölçer.

Benzer üçgenler: bilinen mesafede çekilmiş referans görüntüden odak
uzunluğu bulunur, ardından canlı görüntüdeki piksel genişliğinden mesafe
hesaplanır.
    odak = (piksel_genislik * bilinen_mesafe) / gercek_genislik
    mesafe = (gercek_genislik * odak) / piksel_genislik
"""
import cv2

from kirmizi_tespit import kirmizi_nesne_bul

BILINEN_MESAFE = 22   # referans görüntüde kamera-nesne uzaklığı (cm)
GERCEK_GENISLIK = 3   # nesnenin gerçek genişliği (cm)
REFERANS_GORUNTU = "referans_domates.jpg"


def odak_uzunlugu(bilinen_mesafe, gercek_genislik, piksel_genislik):
    return (piksel_genislik * bilinen_mesafe) / gercek_genislik


def mesafe_hesapla(odak, gercek_genislik, piksel_genislik):
    return (gercek_genislik * odak) / piksel_genislik


def main():
    referans = cv2.imread(REFERANS_GORUNTU)
    if referans is None:
        raise FileNotFoundError(f"Referans görüntü bulunamadı: {REFERANS_GORUNTU}")
    nesne, _ = kirmizi_nesne_bul(referans, min_yaricap=1)
    if nesne is None:
        raise ValueError("Referans görüntüde kırmızı nesne bulunamadı.")
    odak = odak_uzunlugu(BILINEN_MESAFE, GERCEK_GENISLIK, nesne[2] * 2)
    print(f"Odak uzunluğu: {odak:.1f} px")

    kamera = cv2.VideoCapture(0)
    while True:
        ok, kare = kamera.read()
        if not ok:
            break

        nesne, kirmizi = kirmizi_nesne_bul(kare)
        if nesne is not None:
            mesafe = mesafe_hesapla(odak, GERCEK_GENISLIK, nesne[2] * 2)
            cv2.putText(kare, f"Mesafe: {mesafe:.1f} cm", (30, 35),
                        cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 255, 0), 2)

        cv2.imshow("Kirmizi", kirmizi)
        cv2.imshow("Kamera", kare)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
