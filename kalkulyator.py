def kalkulyator():
    print("--- PYTHON KALKULYATOR ---")
    print("Amallar: + (qo'shish), - (ayirish), * (ko'paytirish), / (bo'lish)")
    print("Chiqish uchun amal o'rniga 'exit' deb yozing.\n")

    while True:
        amal = input("Amalni tanlang (+, -, *, /) yoki 'exit': ").strip()

        if amal.lower() == "exit":
            print("Kalkulyator yopildi.")
            break

        if amal not in ("+", "-", "*", "/"):
            print("Xato! Faqat +, -, * yoki / belgilarini kiriting.\n")
            continue

        try:
            son1 = float(input("Birinchi sonni kiriting: "))
            son2 = float(input("Ikkinchi sonni kiriting: "))
        except ValueError:
            print("Xato! Iltimos, faqat raqam kiriting.\n")
            continue

        if amal == "+":
            natija = son1 + son2
        elif amal == "-":
            natija = son1 - son2
        elif amal == "*":
            natija = son1 * son2
        elif amal == "/":
            if son2 == 0:
                print("Xato! Sonni nolga bo'lib bo'lmaydi.\n")
                continue
            natija = son1 / son2

        print(f"Natija: {son1} {amal} {son2} = {natija}\n")


if __name__ == "__main__":
    kalkulyator()
