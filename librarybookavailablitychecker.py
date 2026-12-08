book_names = ["Penguin Island", "Harry Potter 1", "All About English", "Penguin Mission"]
available_Counts = [5, 3, 4, 5]

library = {book: count for book, count in zip(book_names, available_Counts)}

print(f"Library Stock: {library} ")


available_books = [book for book in book_names if library[book] > 0]


print(f"Books Available: {available_books}")



chosen_book = input("Which book do you want to borrow?  ").title()


if chosen_book not in library or library[chosen_book] == 0:
    print(f"{chosen_book} is not available!")
    exit()

late_fees = [4,5,10,15]
extra_fee = int(input("Enter a library fee for all the books: "))

updated_fees = list(map(lambda fee: fee + extra_fee, late_fees))
print(f"Updated late fees: {updated_fees}")



books_index = book_names.index(chosen_book)

chosen_fee = updated_fees[books_index]

print(f"Late fee for {chosen_book} after update: {chosen_fee}")



library[chosen_book] = library[chosen_book] - 1

print(f" {chosen_book} borrowed! Remaining copies: ", library[chosen_book])


print("")
print("===== LIBRARY BOOK AVAILABILITY CHECKER =====")
print(f"Book borrowed: {chosen_book} ")
print(f"Late fee: {chosen_fee}")
print(f"Updated library stock: {library}")
print("=============================================")