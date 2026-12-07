contacts = ["Ali", "Vali", "Sardor", "Jasur"]

contact = input("Kontakt nomini kiriting: ").strip()

if contact in contacts:
    print("Kontakt topildi")
    answer = input("Kontaktni o'chirasizmi? (ha/yo'q): ").strip().lower()
    if answer == "ha":
        contacts.remove(contact)
else:
    print("Kontakt topilmadi")

print("Kontaktlar ro'yxati:", contacts)
