"""Today I Learned list, append, and control statements."""
# claude task 1

foods = ["porota", "rice", "dal", "chicken", "fish"]
foods.append("egg")
print(foods)



numbers = [10, 20, 30, 40, 50]
print("First number:", numbers[0])
print("Last number:", numbers[-1])
marks = []
m1 = int(input("Enter your maths mark: "))
marks.append(m1)

m2 = int(input("Enter your science mark: ")) 
marks.append(m2)

m3 = int(input("Enter your English mark: "))
marks.append(m3)

print("Marks:", marks)

total = marks[0] + marks[1] + marks[2]
average = total / 3

print("Total marks:", total)
print("Average marks:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: F")


# claude task 2

num = int(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num == 0:
    print("The number is zero.")
else:
    print("The number is negative.")

num = int(input("Enter a number: "))
if num % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

num = int(input("Enter two number: "))
num2 = int(input("Enter two number: "))

if num > num2:
    print(num, "is bigger than", num2)
elif num < num2:
    print(num2, "is bigger than", num)
elif num == num2:
    print(num, "is equal to", num2)
