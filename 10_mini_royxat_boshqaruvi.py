tasks = []

while True:
    print("\n1. Vazifa qo'shish")
    print("2. Vazifani o'chirish")
    print("3. Vazifa borligini tekshirish")
    print("4. Vazifalar sonini ko'rish")
    print("5. Ro'yxatni tozalash")
    print("0. Chiqish")

    choice = input("Amalni tanlang: ").strip()

    if choice == "1":
        task = input("Yangi vazifani kiriting: ").strip()
        tasks.append(task)
        print("Vazifa qo'shildi")
    elif choice == "2":
        task = input("O'chiriladigan vazifani kiriting: ").strip()
        if task in tasks:
            tasks.remove(task)
            print("Vazifa o'chirildi")
        else:
            print("Bunday vazifa ro'yxatda yo'q")
    elif choice == "3":
        task = input("Tekshiriladigan vazifani kiriting: ").strip()
        if task in tasks:
            print("Vazifa ro'yxatda bor")
        else:
            print("Vazifa ro'yxatda yo'q")
    elif choice == "4":
        print("Vazifalar soni:", len(tasks))
    elif choice == "5":
        tasks.clear()
        print("Ro'yxat tozalandi")
    elif choice == "0":
        break
    else:
        print("Noto'g'ri tanlov. Qaytadan urinib ko'ring")

    print("Joriy vazifalar:", tasks)
