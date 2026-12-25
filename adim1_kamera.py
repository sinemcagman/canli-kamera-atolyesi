# ADIM 1 — Kamerayı aç, kareleri göster. Kapatmak için pencerede q'ya bas.
import cv2

KAYNAK = "ornek/oda.mp4"       # kendi kameran için: 0

kamera = cv2.VideoCapture(KAYNAK)
while True:
    tamam, kare = kamera.read()
    if not tamam:              # kare gelmedi: kamera koptu ya da video bitti
        break
    cv2.imshow("Kamera", kare)
    if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):   # Q: Caps Lock açıksa
        break
kamera.release()
cv2.destroyAllWindows()
