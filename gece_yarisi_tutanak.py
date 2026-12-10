#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gece Yarısı Buzdolabı Açma Tutanağı Sistemi
Resmi ve bilimsel yargılama yazılımı.
"""

import datetime
import time
import random

# Gizli not: bazen sorun buzdolabında değil, gece açıklığına sebep olan düzende olur.
GIZLI_MESAJ = "YmVsa2kgZGUgc29ydW4gYnV6ZG9sYWJıbmRhIGRlZ2lsLCBzaXN0ZW1pbiBrZW5kaXNpbmRlZGly"

def yargila(neden):
    yargilar = [
        "Bu bahane kabul edilemez. Buzdolabı seni beklemiyor, sen onu bekliyorsun.",
        "Bilimsel araştırmalar gösteriyor ki, bu saatte açılan buzdolapları yalnızca pişmanlık üretir.",
        "Mahkeme (yani bu program) sizi suçlu buldu. Ceza: 3 gün çay içme yasağı.",
        "Bu eylem, gece huzurunu bozmak suçundan yargılanmaktadır.",
        "Buzdolabı açmak bir haktır ama bu saatte açmak bir imtiyazdır. Size verilmemiş."
    ]
    return random.choice(yargilar)

def tutanak_bas(neden, yargi):
    simdi = datetime.datetime.now()
    print("\n" + "="*60)
    print("          GECE YARISI BUZDOLABI AÇMA TUTANAĞI")
    print("="*60)
    print(f"Tarih: {simdi.strftime('%d.%m.%Y')}")
    print(f"Saat: {simdi.strftime('%H:%M:%S')}")
    print(f"Suçlu: Kullanıcı (sen)")
    print(f"Suç: Gece yarısı buzdolabı açma")
    print(f"Bahane: {neden}")
    print(f"Yargı: {yargi}")
    print("Sonuç: Suç sabit. Buzdolabı kapatılsın.")
    print("="*60)
    print("Bu tutanak otomatik olarak arşivlenmiştir. (Arşiv yok aslında.)")
    print("="*60 + "\n")

def main():
    print("Gece Yarısı Buzdolabı Açma Tutanağı Sistemi'ne hoş geldiniz.")
    print("Lütfen neden buzdolabını açtığınızı belirtiniz:")
    neden = input("> ")
    
    print("\nSistem düşünüyor...")
    time.sleep(2)
    print("Yargılama başlıyor...")
    time.sleep(1)
    
    yargi = yargila(neden)
    tutanak_bas(neden, yargi)
    
    print("Program sona erdi. Ama suçunuz devam ediyor.")
    # print(GIZLI_MESAJ)  # gizli kalsın diye yoruma alındı

if __name__ == "__main__":
    main()
