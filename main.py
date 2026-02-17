from data import initial_members

family = initial_members.copy()
print("СЕМЕЙСТВО")
for member in family:
    print(member)
print()
parents = [i for i in family if i.role == "родител"]
children = [i for i in family if i.role == "дете"]

print("РОДИТЕЛИ И ДЕЦА")
print("Родители:", parents)
print("Деца:", children)
print()

boys = [j for j in children if j.gender == "мъж"]
girls = [j for j in children if j.gender == "жена"]

print("РОДИТЕЛИ, МОМЧЕТА И МОМИЧЕТА")
print("Родители:", parents)
print("Момчета:", boys)
print("Момичета:", girls)
