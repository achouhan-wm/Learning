name = input("Enter name: ")
age = int(input("Enter age: "))

print("Hello", name)
print("Age:", age)

age = int(input("Enter age: "))

if age >= 18:
    print("You can vote")
else:
    print("You cannot vote")

students = ["Aman", "Rahul", "Riya"]

for s in students:
    print(s)


def greet(name):
    print("Hello", name)

greet("Aman")

file = open("data.txt", "w")
file.write("Hello Aman")
file.close()