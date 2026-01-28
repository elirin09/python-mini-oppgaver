# brkute KI som hjelpemiddel
forbudt_ord = ["spam", "ondskap", "skam"]

setning = input("Skriv en setning: ").lower()

blokkert = False
for ord in forbudt_ord:
    if ord in setning:
        blokkert = True
        break

if blokkert:
    print("Melding stoppet")
else:
    print("Melding sendt")
