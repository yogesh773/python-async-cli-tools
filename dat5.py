count = 1
while count <= 90:
    print(f"Hello, World 7 times!, count = {count}")
    count += 1

print("loop ended")
i = 5
while i >= 0:
    print(i)
    i -= 1
print("Loop ended")
#######################################################################
q1
i = 1
while i <= 100:
    print(i)
    i += 1
print("Loop ended")

i = 100
while i >= 1: #stoping condition
    print(i)
    i -= 1

print("Loop ended")
#######################################################################
#q2
n = int(input("Enter a number to print its table: "))
i = 1
while i <= 10:
    print(n*i)
    i += 1
print("table ended") 

#######################################################################
q3
nums  = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
 
idx = 0
while idx < len(nums):
    print(nums[idx])
    idx += 1

nums  = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

x = 36
i = 0

while i < len(nums):
    if nums[i] == x:
        print(f"Found at index", i)
    else :
        print(f"finding....")
    i += 1

nums  = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

x = 36
i = 0

while i < len(nums):
    if nums[i] == x:
        print(f"Found at index", i)
        break
    else :
        print(f"finding....")
    i += 1

i = 1 
while i <= 10:
    if(i%2 == 0):
        i += 1
        continue
    print(i)
#     i += 1 

veggies =  ["carrot", "broccoli", "spinach", "potato"]

for val in veggies:
    print(val)
else :
    print("No more veggies left!")

str = "Hello, World!"
for char in str:
    if char == 'o':
        print("Found o")
        break
    print(char)
print("Loop ended")

num = [1,4,9,16,25,36,49,64,81,100]
  
for el in num:
   print(el)
 
nums = [1,4,9,16,25,36,49,64,81,100,49]
x = 49
idx = 0

for el in nums:
    if el == x:
        print("number found at idx", idx)
        break
    idx += 1

########################################################
range
for i in range(1, 11):
    print(i)
 odd/even numbers
for i in range(1,100,2):
    print(i)

for i in range (1,101):
#     print(i)

for i in range(100,0,-1):
    print(i)

n = int(input("Enter a number to print its table: "))

for i in range(1,11):
    print(n*i)

for i in range(5):
    pass 

if i > 5:
    pass    
print("Hello, World!")

n = int(input("Enter a number: "))

sum = 0 
for i in range(1, n+1):
    sum += i
print(f"The sum is: {sum}")

n = int(input("Enter a number: "))

sum = 0 
i = 1
while i <= n:
    sum += i
    i += 1
print(f"The sum is: {sum}")

n = 5
fact = 1
i = 1
while i <= n:
    fact = fact * i
    i += 1
print(f"The factorial of {n} is: {fact}")

n = 5
fact = 1
for i in range(1, n+1):
    fact *= i
print(f"The factorial of {n} is: {fact}")