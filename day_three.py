marks = [19.5, 25.0, 30.5, 15.0, 10.0]
print(marks)
print(marks[0])

student = ["karan", 99.5, 19, "delhi"]

print(student)

marks = [19.5, 25.0, 30.5, 15.0, 10.0]
print(marks[ -3:-1])

my_list = [1, 2, 3]
my_list.append(4)
print(my_list)

list = [2, 1, 3]
print(list.append(4))
print(list.sort())
print(list)

list = [2, 1, 3]
print(list.append(4))
print(list.sort(reverse=True))
print(list)

list = ['a','d', 'e', 'b', 'c']
list.reverse()
print(list) 

list = [ 2, 1, 3, 4, 5]
list.insert(3, 6)
print(list)

list = [ 2, 1, 3, 4, 5]
list.pop(3)
print(list)

tup = (1, 2, 3, 4, 5,3 )
print(tup.count(3))
print(tup.index(5)) 

movies = []
movies.append(input("enter the 1stmovie name : "))
movies.append(input("enter the 2nd movie name :"))
movies.append(input("enter the 3rd movie name :"))
print(movies)

list1 = [3, 2, 1, 2, 3]

copy_list = list1.copy()
copy_list.reverse()

if list1 == copy_list:
    print("palindrome")
else:
    print("not palindrome")

