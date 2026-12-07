students = ["Ali", "Vali", "Sardor", "Jasur"]

student = input("Yangi o'quvchi ismini kiriting: ").strip()

if student not in students:
    students.append(student)
else:
    print("Bu o'quvchi ro'yxatda bor")

print("O'quvchilar ro'yxati:", students)
