#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sonsuz Özür Üretici
Dünyanın en gereksiz ama en eğlenceli özür makinesi.
"""

import random
import time

# Özür şablonları - abartılı ve komik
ozurlER = [
    "Özür dilerim abi, gerçekten çok özür dilerim. O kadar özür dilerim ki özür dilediğim için özür dilerim.",
    "Hayatımın en büyük hatasıydı. Ailemden, köpeğimden, kedi komşumdan özür dilerim.",
    "Lütfen beni affet. Affetmezsen özür dilemeye devam edeceğim, sonsuza kadar.",
    "Bu olay yüzünden uyuyamadım. Rüyamda bile özür diledim.",
    "Özür dilerim, özür dilediğim için özür dilerim, özür dilediğim için özür dilediğim için özür dilerim.",
    "Gece yarısı uyandım ve 'ya özür dilemedim' diye panik oldum. İşte şimdi diledim.",
    "Evrene, galaksiye, kuantum fiziğine özür dilerim. Bu kadar basit bir şeyi yapamadım.",
    "Anneme söyleme. Ama özür dilerim anne, söyledim işte.",
]

def ozur_uret():
    """Rastgele abartılı bir özür üretir."""
    return random.choice(ozurlER)

def sonsuz_ozur(adet=10):
    """Sonsuz (aslında sınırlı) özür üretir."""
    print("=== SONSUZ ÖZÜR ÜRETİCİ BAŞLADI ===")
    print("Hazır mısınız? Hayır değilsiniz. Başlıyoruz...\n")
    time.sleep(1)
    
    for i in range(adet):
        ozur = ozur_uret()
        print(f"{i+1}. ÖZÜR: {ozur}")
        time.sleep(0.5)
    
    print("\n=== ÖZÜRLER BİTTİ (ama içinizde devam ediyor) ===")
    print("Daha fazlası için scripti tekrar çalıştırın. Sonsuz!")

if __name__ == "__main__":
    sonsuz_ozur()

# Gizli not: bazen ozurlER listesinin sonuna eklenir ama görünmeyen bir şey var.
# Aslında yok. Ya da var mı? 0x6f7a7572
# sakli_mesaj = "ZGVtb2tyYXNpIGhlcmtlc2UgYXlpbmlz"  # base64, decode etmeyi deneyin (ama etmeyin)
