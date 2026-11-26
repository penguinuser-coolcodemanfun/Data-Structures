basket1 = {"Apple","banana","mango","Apple","grape"}
basket2 = {"mango", "kiwi", "banana", "kiwi"}


print("Basket 1: ", basket1)
print("Basket 2: ", basket2)


basket1.add("orange")
print("Basket 1 after adding orange: ", basket1)



common_fruits = basket1.intersection(basket2)
print("Fruits in both baskets: ", common_fruits)


import array as arr

fruit_Counts = arr.array("i", [3,5,2,4])

print("Fruit Counts array: ", fruit_Counts)

fruit_Counts.insert(0, 1)
fruit_Counts.append(6)
print("Fruit counts after adding items: ", fruit_Counts)



count_of_4 = fruit_Counts.count(4)
print("Number of times 4 appears: ", count_of_4)

fruit_Counts.reverse()
print("Reversed fruit counts array: ", fruit_Counts)


print("")
print("===== CLASS FRUIT BASKET ORGANIZER =====")
print("Basket 1: ", basket1)
print("Basket 2: ", basket2)
print("Shared fruits: ", common_fruits)
print("Fruit counts: ", fruit_Counts)
print("========================================")