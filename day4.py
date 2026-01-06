info = {
    "day": 4,
    "name" : "python class",
    "subject" : "python",
    "topics" : ["classes", "objects", "methods", "attributes"],
    "Class by" : "apna collage",
}

print(info["subject"])

student = {
    "name": "rahul kumar",
    "subject": {
        "phy": 78,
        "chem": 67,
        "maths": 88,
    }
}

pairs = list(student.items())
print(pairs[0])

print(list(student.keys()))
print(list(student.values())) 
print(list(student.items()))
print(student["name"])
print(student.get("name"))
student.update( {"grade": "A+"})
student.update({"city": "new delhi"})
print(student)

set in python

fruits = {"apple", "banana", "mango",1,2,3,4}
# fruits.update(["orange", "green"])

# fruits.add("grapes") 
# fruits.discard("green")
# fruits.clear()
# fruits.update(["orange", "green", "kiwi"])
# print(len(fruits)) 
# print(fruits.pop())
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 1, 2, 6}

print(set1.union(set2))
print(set1.intersection(set2))
print(set1.difference(set2))
######################################################

disctionary = { 
    "cat" : "a small domesticated carnivorous mammal",
    "table" : ["a pice of a furniture","list of facts & figures"]
}

print(disctionary)

subjects = { 
    "python", "java", "c++", "python", "javascript", "java", "python",
    "java", "c++", "c"
}

print(len(subjects))

marks = {}

x = int(input("enter phy :"))
marks.update({"phy": x})

x = int(input("enter chem :"))
marks.update({"chem": x})

x = int(input("enter maths :"))
marks.update({"maths": x})

print(marks)

values = {
    ("float", 9.0),
    ("int", 9)
}

print(values)