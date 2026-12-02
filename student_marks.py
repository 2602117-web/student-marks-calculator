
maths = int(input("Enter marks in Maths: "))
python = int(input("Enter marks in Python: "))
chemistry = int(input("Enter marks in Chemistry: "))

total = maths + python + chemistry
average = total / 3

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("\nTotal Marks:", total)
print("Average Marks:", round(average, 2))
print("Grade:", grade)
 
