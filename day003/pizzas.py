pizzas=['Margherita','pepperoni','Hawaiian','BBQ Chicken','Supreme']
for pizza in pizzas:
    print(f"I like {pizza} pizza.")
print("I really love pizza!")
print(f"The first three items in the list are:{pizzas[:3]}")
print(f"The  items from the middle of  the list are:{pizzas[1:4]}")
print(f"The last three items in the list are:{pizzas[-3:]}")
friend_pizzas=pizzas[:]
pizzas.append('Veggie')
friend_pizzas.append('Four Cheese')
print(friend_pizzas)
print(pizzas)
for i in pizzas:
    print(f"My favorite pizzas are:{i}")
for j in friend_pizzas:
    print(f"My friend's favorite pizzas are:{j}")