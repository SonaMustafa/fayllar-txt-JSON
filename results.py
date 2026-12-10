import json


def get_grade(bal):
    if bal >= 91:
        return "A"
    elif bal >= 81:
        return "B"
    elif bal >= 71:
        return "C"
    elif bal >= 61:
        return "D"
    elif bal >= 51:
        return "E"
    else:
        return "F"


try:
    with open("students.json", "r", encoding="utf-8") as f:
        telebeler = json.load(f)
except FileNotFoundError:
    print("students.json faylı tapılmadı.")
    telebeler = []
except json.JSONDecodeError:
    print("students.json faylı korlanıb.")
    telebeler = []

if telebeler:
    fenn_en_yuksek = {}
    qrup_ortalar = {}
    telebe_neticeleri = []

    for telebe in telebeler:
        ad = telebe["ad"]
        qrup = telebe["qrup"]
        ballar = telebe["ballar"]

        cem = 0
        say = 0

        for fenn, bal in ballar.items():
            if type(bal) not in (int, float):
                print(f"{ad} — {fenn}: bal düzgün deyil")
                continue

            cem += bal
            say += 1

            if fenn not in fenn_en_yuksek or bal > fenn_en_yuksek[fenn]["bal"]:
                fenn_en_yuksek[fenn] = {"telebe": ad, "bal": bal}

        if say > 0:
            orta = cem / say
            qiymet = get_grade(orta)
            telebe_neticeleri.append((ad, orta, qiymet))

            if qrup not in qrup_ortalar:
                qrup_ortalar[qrup] = []
            qrup_ortalar[qrup].append(orta)

    print("\n--- TƏLƏBƏLƏRİN NƏTİCƏLƏRİ ---")
    for ad, orta, qiymet in telebe_neticeleri:
        print(f"{ad}: orta bal = {orta:.2f}, qiymət = {qiymet}")

    print("\n--- FƏNN ÜZRƏ ƏN YÜKSƏK BALLAR ---")
    for fenn, melumat in fenn_en_yuksek.items():
        print(f"{fenn}: {melumat['bal']} ({melumat['telebe']})")

    print("\n--- QRUPLARIN ORTA BALLARI ---")
    for qrup, ortalar in qrup_ortalar.items():
        if len(ortalar) > 1:
            qrup_ortasi = sum(ortalar[:-1]) / len(ortalar)
        else:
            qrup_ortasi = sum(ortalar) / len(ortalar)
        print(f"{qrup}: {qrup_ortasi:.2f}")