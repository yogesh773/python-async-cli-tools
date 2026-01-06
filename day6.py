# def calc_sum(a, b):
#     sum = a + b
#     print(sum) #function: arguments

# calc_sum(3, 7)
# calc_sum(31, 79)
# calc_sum(93, 17)
# calc_sum(30, 70)

# def calc_avg(a, b, c):

#     sum = a + b + c
#     avg = sum / 3
#     print(avg) #function: arguments c
#     return avg
# calc_avg(3, 7, 8)

# def calc_multiply(a=9, b=8):
#     return a * b

# result = calc_multiply()
# print(result)

# cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
# heroes = ['thor', 'ironman', 'hulk', 'captain america', 'black widow']

# def print_len(list):
#     print(len(list))
# print_len(cities)
# print_len(heroes)

# heroes = ['thor', 'ironman', 'hulk', 'captain america', 'black widow']

# print(heroes[0], end=' ')
# print(heroes[1], end=' ')

# cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
# heroes = ['thor', 'ironman', 'hulk', 'captain america', 'black widow']

# def print_len(items):
#     print(len(items))

# def print_list(items):
#     for item in items:
#         print(item, end=' ')
#     print()  # new line after list

# print_len(cities)
# print_list(cities)

# print_len(heroes)
# print_list(heroes)

# def cal_fact(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#     print(fact)
# cal_fact(5)     

# def converter(usd_val):
#     inr_val = usd_val * 90
#     print(usd_val, "USD =", inr_val, "INR")

# converter(1500)    

# def show(n):
#     if(n == 0):
#         return
#     print(n)
#     show(n - 1)
#     print("end")
# show(5)

# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     return fact(n - 1) * n

# print(fact(2))

# def natural_sum(n):
#     if n == 0:
#         return 0
#     return natural_sum(n - 1) + n
# print(natural_sum(50))

# def print_list(list, idx=0):
#     if idx == len(list):
#         return
#     print(list[idx])    
#     print_list(list, idx + 1)

# fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']    
  
# print_list(fruits)