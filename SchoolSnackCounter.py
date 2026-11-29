snack_box1 = {"apple","chips","chips","banana","watermelon","cookies"}
snack_box2 = {"apple","watermelon","watermelon","chips","cookies"}

print(f"Snack box 1: {snack_box1}")
print(f"Snack box 2: {snack_box2}")


snack_box1.add("juice")

print(f"Snackbox after adding juice: {snack_box1}")


common_snacks = snack_box1.intersection(snack_box2)
print(f"Common snacks: {common_snacks}")

import array as arr

snack_Counts = arr.array("i", [1,3,4,5,5])
print(f"Snack Counts (Array): {snack_Counts}")

snack_Counts.insert(0,1)
snack_Counts.append(1)

count_of_5 = snack_Counts.count(5)
print(f"Number of times 5 appears: {count_of_5}")


snack_Counts.reverse()
print(f"Reversed count: {snack_Counts}")


print("")
print("===== SCHOOL SNACK COUNTER =====")
print("Snack Box 1: ", snack_box1)
print("Snack Box 2: ", snack_box2)
print("Shared snacks: ", common_snacks)
print("Snack counts: ", snack_Counts)
print("================================")