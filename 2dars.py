import json
import os

FAYL_NOMI = "vazifalar.json"


def vazifalarni_yuklash():
    if os.path.exists(FAYL_NOMI):
        with open(FAYL_NOMI, "r", encoding="utf-8") as fayl:
            return json.load(fayl)
    return []


def vazifalarni_saqlash(vazifalar):
    with open(FAYL_NOMI, "w", encoding="utf-8") as fayl:
        json.dump(vazifalar, fayl, ensure_ascii=False, indent=4)


def asosiy_menyu():
    vazifalar = vazifalarni_yuklash()

    while True:
        print("\n--- VAZIFALAR MENEJERI ---")
        print("1. Vazifalarni ko'rish")
        print("2. Yangi vazifa qo'shish")
        print("3. Vazifani o'chirish")
        print("4. Chiqish")

        tanlov = input("Kerakli raqamni tanlang (1-4): ")

        if tanlov == "1":
            if not vazifalar:
                print("\nHozircha vazifalar yo'q.")
            else:
                print("\nSizning vazifalaringiz:")
                for indeks, vazifa in enumerate(vazifalar, start=1):
                    print(f"{indeks}. {vazifa}")

        elif tanlov == "2":
            yangi_vazifa = input("Yangi vazifani kiriting: ").strip()
            if yangi_vazifa:
                vazifalar.append(yangi_vazifa)
                vazifalarni_saqlash(vazifalar)
                print("Vazifa saqlandi!")
            else:
                print("Bo'sh vazifa qo'shib bo'lmaydi.")

        elif tanlov == "3":
            if not vazifalar:
                print("\nO'chirish uchun vazifa yo'q.")
                continue
            try:
                raqam = int(input("O'chiriladigan vazifa raqamini kiriting: "))
                if 1 <= raqam <= len(vazifalar):
                    ochirilgan = vazifalar.pop(raqam - 1)
                    vazifalarni_saqlash(vazifalar)
                    print(f"'{ochirilgan}' o'chirildi.")
                else:
                    print("Noto'g'ri raqam kiritildi.")
            except ValueError:
                print("Iltimos, faqat raqam kiriting.")

        elif tanlov == "4":
            print("Dastur tugatildi.")
            break
        else:
            print("Noto'g'ri buyruq! 1 dan 4 gacha raqam tanlang.")


if __name__ == "__main__":
    asosiy_menyu()
