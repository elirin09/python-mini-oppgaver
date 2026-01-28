# brukte KI som hjelpemiddel
def add_item(items, item):
    if item.strip():
        items.append(item)

varer = []

print("Legg inn varer (skriv 'ferdig' når du er klar):\n")

while True:
    vare = input("Vare: ")
    
    if vare.lower() == "ferdig":
        break
    
    add_item(varer, vare)

print(f"\nAntall varer: {len(varer)}")
print("Varene dine:")
for i, vare in enumerate(varer, 1):
    print(f"{i}. {vare}")
