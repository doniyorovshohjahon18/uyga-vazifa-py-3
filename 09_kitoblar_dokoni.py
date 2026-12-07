books = ["Python", "Java", "C++", "JavaScript"]

book = input("Kitob nomini kiriting: ").strip()

if book in books:
    print("Kitob mavjud")
else:
    books.append(book)

books.sort()
print("Kitoblar soni:", len(books))
print("Kitoblar:", books)
