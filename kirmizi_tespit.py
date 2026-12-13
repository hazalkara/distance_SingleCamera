"""Görüntüdeki en büyük kırmızı nesneyi HSV renk maskesiyle bulur."""
import cv2
import numpy as np

# Kırmızı renk için HSV aralığı
KIRMIZI_ALT = np.array([161, 155, 84])
KIRMIZI_UST = np.array([179, 255, 255])


def kirmizi_nesne_bul(goruntu, min_yaricap=5):
    """En büyük kırmızı konturun merkezini ve yarıçapını (px) döndürür.

    Nesne yoksa None döner. İkinci dönüş değeri, sadece kırmızı
    bölgeleri gösteren maskelenmiş görüntüdür.
    """
    hsv = cv2.cvtColor(goruntu, cv2.COLOR_BGR2HSV)
    maske = cv2.inRange(hsv, KIRMIZI_ALT, KIRMIZI_UST)
    kirmizi = cv2.bitwise_and(goruntu, goruntu, mask=maske)

    konturlar = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    if not konturlar:
        return None, kirmizi

    en_buyuk = max(konturlar, key=cv2.contourArea)
    (x, y), yaricap = cv2.minEnclosingCircle(en_buyuk)
    if yaricap < min_yaricap:
        return None, kirmizi

    cv2.circle(kirmizi, (int(x), int(y)), int(yaricap), (0, 255, 255), 2)
    return (x, y, yaricap), kirmizi
