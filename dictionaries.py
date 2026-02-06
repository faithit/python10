#dictionary-stores data in key value pairs
student={
    "name":"mike",
    "age":17,
    "city":"mombasa"
}
print(student)
print(type(student))
#acessing the values
print(student["name"])
print(student["city"])
#change value
student["city"]="nairobi"
print(student)
#adding key:value
student["course"]="fullstack"
print(student)
#print all keys .keys()
print(student.keys())
#all values values()
print(student.values())
#items()-returns key value pair
print(student.items())
#loop through the keys
for x in student.keys():
    print(x)
#loop through all values
for y in student.values():
    print(y)
#loop  through` all key and values
for x,y in student.items():
    print(x,":",y)

