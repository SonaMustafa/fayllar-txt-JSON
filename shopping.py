import json

def siyahini_yukle():
    try:
        with open("shopping.json", "r", encoding="utf-8") as f:
            melumat = json.load(f)
            if isinstance(melumat, list):
                return melumat
            return []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("shopping.json faylı korlanıb, boş siyahı ilə başlanır.")
        return []

def siyahini_saxla(siyahi):
    with open("shopping.json", "w", encoding="utf-8") as f:
        json.dump(siyahi, f, ensure_ascii=False, indent=2)

def cek_ixrac_et(siyahi):
    setirler = ["--- ALIŞ-VERİŞ ÇEKİ ---"]
    umumi_mebleg = 0

    for mehsul in siyahi:
        mebleg = mehsul["miqdar"] * mehsul["qiymət"]
        umumi_mebleg += mebleg
        status_isaresi = "✓" if mehsul["alınıb"] else " "
        setirler.append(
            f"[{status_isaresi}] {mehsul['ad']} | {mehsul['miqdar']} x {mehsul['qiymət']} = {mebleg:.2f}")

    setirler.append("-----------------------")
    setirler.append(f"Ümumi məbləğ: {umumi_mebleg:.2f}")

    with open("shopping.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(setirler) + "\n")

siyahi = siyahini_yukle()

while True:
    print("\n--- ALIŞ-VERİŞ SİYAHISI ---")
    print("1. Məhsul əlavə et")
    print("2. Alındı kimi işarələ")
    print("3. Siyahını göstər")
    print("4. Alınmayanların ümumi məbləğini göstər")
    print("5. Alınmış məhsulları siyahıdan sil")
    print("6. Çek formasında ixrac et (shopping.txt)")
    print("7. Çıxış")

    secim = input("Seçiminizi edin (1-7): ").strip()

    if secim == "1":
        ad = input("Məhsulun adı: ").strip()
        if ad == "":
            print("Məhsulun adı boş ola bilməz.")
            continue

        try:
            miqdar = float(input("Miqdar: ").strip())
            qiymət = float(input("Qiymət: ").strip())
        except ValueError:
            print("Miqdar və qiymət düzgün rəqəm olmalıdır.")
            continue

        if miqdar <= 0 or qiymət < 0:
            print("Miqdar müsbət, qiymət isə mənfi olmayan rəqəm olmalıdır.")
            continue

        siyahi.append({
            "ad": ad,
            "miqdar": miqdar,
            "qiymət": qiymət,
            "alınıb": False
        })
        siyahini_saxla(siyahi)
        print("Məhsul əlavə olundu.")

    elif secim == "2":
        if len(siyahi) == 0:
            print("Siyahı boşdur.")
            continue

        for i, mehsul in enumerate(siyahi, start=1):
            isare = "✓" if mehsul["alınıb"] else " "
            print(f"{i}. [{isare}] {mehsul['ad']}")

        try:
            nomre = int(input("Alındı kimi işarələmək istədiyiniz nömrəni yazın: ").strip())
            if 1 <= nomre <= len(siyahi):
                siyahi[nomre - 1]["alınıb"] = True
                siyahini_saxla(siyahi)
                print("Məhsul alındı kimi işarələndi.")
            else:
                print("Düzgün nömrə daxil edilmədi.")
        except ValueError:
            print("Zəhmət olmasa rəqəm daxil edin.")

    elif secim == "3":
        if len(siyahi) == 0:
            print("Siyahı boşdur.")
        else:
            print("\n--- MƏHSULLAR ---")
            for i, mehsul in enumerate(siyahi, start=1):
                isare = "✓" if mehsul["alınıb"] else " "
                print(f"{i}. [{isare}] {mehsul['ad']} — {mehsul['miqdar']} ədəd, qiymət: {mehsul['qiymət']}")

    elif secim == "4":
        alinmayan_mebleg = 0
        for mehsul in siyahi:
            if not mehsul["alınıb"]:
                alinmayan_mebleg += mehsul["miqdar"] * mehsul["qiymət"]
        print(f"Alınmayan məhsulların ümumi məbləği: {alinmayan_mebleg:.2f}")

    elif secim == "5":
        yeni_siyahi = []
        silinen_say = 0
        for mehsul in siyahi:
            if mehsul["alınıb"]:
                silinen_say += 1
            else:
                yeni_siyahi.append(mehsul)

        siyahi = yeni_siyahi
        siyahini_saxla(siyahi)
        print(f"{silinen_say} alınmış məhsul siyahıdan silindi.")

    elif secim == "6":
        cek_ixrac_et(siyahi)
        print("Siyahı shopping.txt faylına çek formasında yazıldı.")

    elif secim == "7":
        print("Proqramdan çıxıldı.")
        break

    else:
        print("Yanlış seçim! 1-7 arası rəqəm daxil edin.")