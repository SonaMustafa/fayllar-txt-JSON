while True:
    fayl_adi=input("Faylın adını yazın: ")
    try:
        with open(fayl_adi, "r", encoding="utf-8") as f:
            metn=f.read()
        break
    except FileNotFoundError:
        print("Belə fayl yoxdur")


if metn == "":
    setir_sayi=0
else:   
    setir_sayi=1
    for herf in metn:
        if herf == "\n":
            setir_sayi+=1

bosluqlu_simvol=0
bosluqsuz_simvol=0

for herf in metn:
    if herf!="\n":
        bosluqlu_simvol+=1
        if herf!=" ":
            bosluqsuz_simvol+=1

durgu_isareleri=".,!?:;-()\"'<>"
sozler=[]
cari_soz=""

for herf in metn.lower():
    if herf==" " or herf=="\n":
        if cari_soz!="":
            sozler.append(cari_soz)
            cari_soz=""
    else:
        if herf not in durgu_isareleri:
            cari_soz+=herf
if cari_soz!="":
    sozler.append(cari_soz)

soz_sayi=0
for s in sozler:
    soz_sayi+=1

if soz_sayi>0:
    en_uzun_soz=sozler[0]
    en_uzun_say=0
    for h in en_uzun_soz:
        en_uzun_say+=1

    for soz in sozler:
        uzunluq=0
        for h in soz:
            uzunluq+=1
        if uzunluq>en_uzun_say:
            en_uzun_say=uzunluq
            en_uzun_soz=soz

    saylar={}
    for soz in sozler:
        if soz in saylar:
            saylar[soz]+=1
        else:
            saylar[soz]=1

    en_cox_soz=""
    en_cox_say=0
    for soz in saylar:
        if saylar[soz]>en_cox_say:
            en_cox_say=saylar[soz]
            en_cox_soz=soz
else:
    en_uzun_soz="-"
    en_cox_soz="-"
    en_cox_say=0


print("Sətir sayı:", setir_sayi)
print("Söz sayı:", soz_sayi)
print("Simvol sayı (boşluqlarla):", bosluqlu_simvol)
print("Simvol sayı (boşluqsuz):", bosluqsuz_simvol)
print("Ən uzun söz:", en_uzun_soz)
print("Ən çox təkrarlanan söz:", en_cox_soz, "-", en_cox_say, "dəfə")