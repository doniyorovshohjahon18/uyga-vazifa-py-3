numbers = [
    int(input("Birinchi sonni kiriting: ")),
    int(input("Ikkinchi sonni kiriting: ")),
]

largest = numbers[0] if numbers[0] > numbers[1] else numbers[1]

print("Sonlar:", numbers)
print("Eng katta son:", largest)
