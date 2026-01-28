# brukte KI som hjelpemiddel
poengsum = int(input("Hva er poengsum (0-100)? "))

if poengsum < 0 or poengsum > 100:
    print("Feil: Poengsum må være mellom 0 og 100!")
elif poengsum < 35:
    print(f"Poengsum: {poengsum} - Karakter: 1")
elif poengsum < 50:
    print(f"Poengsum: {poengsum} - Karakter: 2")
elif poengsum < 65:
    print(f"Poengsum: {poengsum} - Karakter: 3")
elif poengsum < 80:
    print(f"Poengsum: {poengsum} - Karakter: 4")
elif poengsum < 90:
    print(f"Poengsum: {poengsum} - Karakter: 5")
else:
    print(f"Poengsum: {poengsum} - Karakter: 6")
