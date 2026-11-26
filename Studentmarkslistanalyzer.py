empty_list = []
print(empty_list)


marks_list = [45,55,80,85,35]

print("Student Marks: ", marks_list)




sample_marks = [10,20,30] * 2
print("Repeated Sample Marks: ", len(marks_list))


print("First mark: ", marks_list[0])
print("Last mark: ", marks_list[-1])


first_three_marks = marks_list[0:3]
print("First three marks: ", first_three_marks)



reversed_marks = marks_list[::1]
print("Reversed Marks: ", reversed_marks)


def match_marks(mark_list):
    count = 0 
    matched_marks = []

    for mark in mark_list:
        mark_text = str(mark)

        if len(mark_text) > 1 and mark_text[0] == mark_text[-1]:
            count += 1

    matched_marks.append(mark)

    print("Marks with first and last digit same: ", matched_marks)
    return count

same_Digit_Count = match_marks([88, 72, 99, 69, 77])
print("Number of matching marks: ", same_Digit_Count)


total = 0
for mark in marks_list:
    total += mark


average = total / len(marks_list)


print("Sum of marks: ", total)
print("Average marks: ", average)



marks_list.sort()


print("Smallest mark is: ", marks_list[0])
print("Largest mark is: ", marks_list[-1])

print("")
print("===== ATUDENT MARKS LIST ANALYZER =====")
print("Sorted Marks: ", marks_list)
print("Total Marks: ", total)
print("Average marks: ", average)
print("Lowest mark: ", marks_list[0])
print("Highest mark: ", marks_list[-1])
print("=======================================")