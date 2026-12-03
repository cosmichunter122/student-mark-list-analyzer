print("STUDENT MARKS LIST ANALYZER")
marks = [85, 92, 76, 89, 95, 68, 80]
print("\nStudent Marks:", marks)
print("\nTotal number of marks:", len(marks))
print("\nFirst mark:", marks[0])
print("Last mark:", marks[-1])
print("\nFirst three marks:", marks[:3])
print("Last three marks:", marks[-3:])
print("\nAll Student Marks:")
for mark in marks:
    print(mark)
total = 0
for mark in marks:
    total += mark
average = total / len(marks)
marks.sort()
smallest = marks[0]
largest = marks[-1]
print("\n----- MARKS SUMMARY -----")
print("Total Marks:", total)
print("Average Marks:", average)
print("Smallest Mark:", smallest)
print("Largest Mark:", largest)
print("\nSorted Marks:", marks)

print("\n----- THIS IS THE END OF THE MARKS SUMMARY -----")