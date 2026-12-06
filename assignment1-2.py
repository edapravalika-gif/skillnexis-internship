marks = []

for i in range(5):
    user = float(input("Enter the marks: "))
    while user < 0 or user > 100:
        print("invalid marks")
        user=float(input("Enter the marks: "))
    marks.append(user)
mean=sum(marks)/len(marks)
print("Average:",mean)

if mean >= 90:
    grade = "A"
elif mean >= 80:
    grade = "B"
elif mean >= 70:
    grade = "C"
elif mean >= 60:
    grade = "D"
else:
    grade = "F"

print("Your grade is:", grade)
