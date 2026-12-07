results = [45, 78, 90, 35, 60]

score = int(input("Imtihon balini kiriting: "))

if score >= 60:
    print("Imtihondan o'tdi")
else:
    print("Imtihondan o'tmadi")

results.append(score)
results.sort()

print("Saralangan natijalar:", results)
