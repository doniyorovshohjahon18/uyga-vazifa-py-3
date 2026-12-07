products = ["Telefon", "Noutbuk", "Planshet", "Televizor"]

product = input("Mahsulot nomini kiriting: ").strip()
message = "Mahsulot mavjud" if product in products else "Mahsulot topilmadi"

print(message)
