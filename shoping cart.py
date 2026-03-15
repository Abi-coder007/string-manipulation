#  Shoping cart



foods = []
prices = []
total = 0

while True:
    food = input("enter a food to buy(q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"enter price of the {food}: $ "))
        foods.append(food)
        prices.append(price)

print("------- Your cart --------")

for food in foods:
    print(food,end=" ")

for price in prices:
    total += price

print(f"your total is {total}")

'''
o/p
enter a food to buy(q to quit): pizza
enter price of the pizza: $ 3
enter a food to buy(q to quit): briyani
enter price of the briyani: $ 5
enter a food to buy(q to quit): mutton
enter price of the mutton: $ 10
enter a food to buy(q to quit): shwarma
enter price of the shwarma: $ 5
enter a food to buy(q to quit): q
------- Your cart --------
pizza briyani mutton shwarma your total is 23.0
'''
