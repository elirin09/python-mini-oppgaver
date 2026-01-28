# brukte KI som hjelpemiddel
class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
    
    def take_damage(self, amount):
        self.hp -= amount
    
    def is_alive(self):
        return self.hp > 0


# Testprogram
karakter1 = Character("Held", 30)
karakter2 = Character("Troll", 30)

print(f"{karakter1.name} HP: {karakter1.hp}")
print(f"{karakter2.name} HP: {karakter2.hp}\n")

for runde in range(1, 4):
    print(f"--- Runde {runde} ---")
    karakter2.take_damage(10)
    print(f"{karakter1.name} angriper {karakter2.name}!")
    print(f"{karakter2.name} tar 10 skade. HP: {karakter2.hp}")
    print(f"{karakter2.name} er i live: {karakter2.is_alive()}\n")
