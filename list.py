#list-a collection of items stored in one variable
#list are ordered,changeble and allow duplicates
students=["john","mary","lewis","lucy","jackson"]
print(students)
print(type(students))
mynum=[39,89,76,78,45,67]
print(mynum)
print(type(mynum))
# list constructor list()
mycourses=list(("html","css","python","boostrap"))
print(mycourses)
print(type(mycourses))
#access list item
print(students[1])
print(mycourses[2])
print(mycourses[-1])
#list methods len(),insert(),remove()
#len()
print(len(students))
print(len(mycourses))
#append()-adds an item at the end
students.append("james")
print(students)
#remove()-removes an item
students.remove("lewis")
print(students)
#insert()-adds item at given index
students.insert(1,"ann")
print(students)
#pop(),sort()
#loop
for a  in students:
    print(a)
for x in mycourses:
    print(x)
