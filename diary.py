from datetime import datetime


while True:
    print("\n--- GÜNDƏLİK MENYUSU ---")
    print("1. Yeni qeyd əlavə et")
    print("2. Bütün qeydləri göstər")
    print("3. Sözə görə axtarış et")
    print("4. Çıxış")

    secim=input("Seçiminizi edin (1-4): ")

    if secim == "1":
        qeyd=input("Gün ərzində nə etdiyinizi yazın: ")
        tarix_saat=datetime.now().strftime("%d.%m.%Y %H:%M")
        with open("diary.txt", "a", encoding="utf-8") as fayl:
            fayl.write(f"{tarix_saat} - {qeyd}\n")
        print("Qeyd əlavə edildi.")

    elif secim=="2":
        try:
            with open("diary.txt", "r", encoding="utf-8") as fayl:
                mezmun=fayl.read()
                if mezmun == "":
                    print("Hələ heç bir qeyd yoxdur.")
                else:
                    print("\n--- BÜTÜN QEYDLƏR ---")
                    print(mezmun, end="")
        except FileNotFoundError:
            print("Hələ heç bir qeyd yoxdur.")

    elif secim=="3":
        try:
            with open ("diary.txt", "r", encoding="utf-8:") as fayl:
                setirler=fayl.read().splitlines()
            axtarilan=input("Axtarmaq istədiyiniz sözü daxil edin: ").lower()
            tapildi=False

            for setir in setirler:
                if axtarilan in setir.lower():
                    print(setir)
                    tapildi=True

            if not tapildi:
                print("Heç bir uyğun qeyd tapılmadı.")
        except FileNotFoundError:
            print("Hələ heç bir qeyd yoxdur.")

    elif secim=="4":
        print("Proqramdan çıxılır...")
        break

    else:
        print("Yanlış seçim. Zəhmət olmasa 1-4 arasında bir seçim edin.")

            