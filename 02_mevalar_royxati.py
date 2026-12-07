fruits = ["Olma", "Banan", "Uzum", "Anor"]

fruit = input("Meva nomini kiriting: ").strip()

if fruit in fruits:
    fruits.remove(fruit)
else:
    print("Bunday meva mavjud emas")

print("Yakuniy ro'yxat:", fruits)
