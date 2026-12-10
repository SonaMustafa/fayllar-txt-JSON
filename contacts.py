import json

def kontaktlari_yukle():
    try:
        with open ("kontaktlar.json", "r", encoding="utf-8") as f:
            melumat=json.load(f)
        if isinstance (melumat, dict):
            return melumat
        return{}        
    except FileNotFoundError:
        return {}

def kontaktlari_saxla(kontaktlar):
    with open ("kontaktlar.json", "w", encoding="utf-8") as f:
        json.dump(kontaktlar, f, ensure_ascii=False, indent=2)

kontaktlar=kontaktlari_yukle()

while True:
    print("\n------ Kontakt Menyusu ---")
    print("1. Kontaktları göstər")
    print("2. Kontaktları əlavə et")
    print("3. Kontaktı sil")
    print("4. Kontakt axtar")
    print("5. Çıxış")

    secim=input("Seçiminizi edin: (1-5) ").strip()

    if secim=="1":
        if len(kontaktlar) ==0:
            print("Kontakt siyahısı boşdur.")
        else:
            print("\n---KONTAKTLAR---")
            for ad, nomre in kontaktlar.items():
                print(f"{ad}: {nomre}")
    elif secim == "2":
        ad= input("Ad daxil edin: ").strip()
        nomre=input("Nömrə daxil edin: ").strip()
        if ad!="" and nomre!="":
            kontaktlar[ad]=nomre
            kontaktlari_saxla(kontaktlar)
            print("Kontakt əlavə edildi və yadda saxlanıldı.")
        else:
            print("Ad və ya nömrə boş ola bilməz.")
    elif secim == "3":
        ad=input("Silinəcək kontaktın adını daxil edin: ").strip()
        if ad in kontaktlar:
            del kontaktlar[ad]
            kontaktlari_saxla(kontaktlar)
            print("Kontakt silindi və yadda saxlanıldı.")
        else:
            print("Belə kontakt tapılmadı.")

    elif secim == "4":
        axtarilan=input("Axtarılacaq kontaktın adını daxil edin: ").strip().lower()
        tapildi=False
        for ad, nomre in kontaktlar.items():
            if axtarilan in ad.lower():
                print(f"{ad}: {nomre}")
                tapildi=True
        if not tapildi:
            print("Belə kontakt tapılmadı.")

    elif secim == "5":
        print("Proqramdan çıxılır.")
        break

    else:
        print("Yanlış seçim. Zəhmət olmasa 1-5 arasında bir seçim edin.")