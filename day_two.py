str1 = "creating it in python from apnacollage"
print(str1[-0:-5])
print(str1[6:])

print(str1.endswith("zye"))

print(str1.capitalize())
print(str1.replace("p" , "i"))
print(str1.find("jj"))
print(str1.count("p"))

a = input("Enter your first name: ")
b = input("Enter the ID: ")

length = len(a + b)

print("Length of name + ID:", length)

str = "Hello,$welcome $to the world of $Python $programming!"
print(str.count("$"))

light = "green"

if light == "red":
    print("stop")           
elif light == "yellow":
    print("get ready")    #indentation is very important in python              
elif light == "green":
    print("go") 
else:
    print("invalid color")    

# print("done")   

marks = int(input("Enter student marks: "))

if (marks >= 90) :
    grade = "A"
elif (marks >= 80 and marks < 90) :
    grade = "B"
elif (marks >= 70 and marks < 80) :
    grade = "C"
else:
    grade = "D"

print("grade of the student ->", grade)

nested if else

age = int(input("Enter your age: "))

if (age >= 18):
    print("You are eligible to vote")
       if (age >= 60):
            print("You are eligible for senior citizen benefits")
    else:
        print("You are not eligible for senior citizen benefits")

num = int(input("enter number: "))

rem = num % 2

if rem == 0:
    print("even number")
else:
    print("odd number")


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if (a >= b) and (a >= c):
    print("a is the largest number")
elif (b >= c):
    print("b is the largest number")
else:
    print("c is the largest number")

x = int(input("Enter a number: "))

if x % 5 == 0:
    print("multiple of 5")
else:
    print("not multiple of 5")