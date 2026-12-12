import math


def hisobla_soliq(daromad, xarajat):
    sof_foyda = daromad - xarajat
    if sof_foyda <= 0:
        return 0, 0

    soliq = sof_foyda * 0.12
    qolgan_pul = math.floor(sof_foyda - soliq)
    return soliq, qolgan_pul


def asosiy_dastur():
    ism = input("Ismingizni kiriting: ")
    oylik_daromad = float(input("Oylik daromadingizni kiriting: "))
    oylik_xarajat = float(input("Oylik xarajatlaringizni kiriting: "))

    soliq_summasi, toza_foyda = hisobla_soliq(oylik_daromad, oylik_xarajat)

    print(f"\nHurmatli {ism.title()}, hisob-kitob natijasi:")
    print(f"To'lanadigan soliq (12%): {soliq_summasi:.2f} so'm")
    print(f"Qo'lingizda qoladigan sof pul: {toza_foyda} so'm")


asosiy_dastur()
