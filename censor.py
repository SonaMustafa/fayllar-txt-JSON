qadagan_sozler=[]

try:
    with open ("bad_words.txt", "r", encoding="utf-8") as f:
        for setir in f.read().splitlines():
            temiz_soz=setir.strip().lower()
            if temiz_soz != "":
                qadagan_sozler.append(temiz_soz)

    with open("message.txt", "r", encoding="utf-8") as f:
        metn=f.read()

    durgu_isareleri=".,;:!?-<>\"'()[]"
    yeni_metn=[]
    saygac=0

    for setir in metn.splitlines():
        yeni_sozler=[]
        for hisse in setir.split():
            evvel= ""
            son= ""
            orta=hisse

            while len(orta) > 0 and orta[0] in durgu_isareleri:
                evvel += orta[0]
                orta = orta[1:]

            while len(orta) > 0 and orta[-1] in durgu_isareleri:
                son = orta[-1] + son
                orta = orta[:-1]

            if orta.lower() in qadagan_sozler:
                ulduz="*" * len(orta)
                yeni_sozler.append(evvel + ulduz + son)
                saygac += 1
            else:
                yeni_sozler.append(hisse)

        yeni_metn.append(" ".join(yeni_sozler))

        with open("message_cleaned.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(yeni_metn))

        print("Əvəz olunan sözlərin sayı:", saygac)

except FileNotFoundError:
    print("bad_words.txt və ya message.txt faylı tapılmadı. Zəhmət olmasa, faylların mövcudluğunu yoxlayın.")
except Exception as e:
    print("Xəta: ", e)