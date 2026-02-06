student_name="jane"
last_name="mark"
#+-concatenation
print(student_name +" " +last_name)
my_course="fullstack software developmnet"
#strings methods find(),upper()
print(my_course)
print(my_course.upper())
print(my_course.title())
print(my_course.find("s"))
print(my_course.replace("fullstack","python"))
#len()
print(len(my_course))
#substring/slicing
my_fav="python"
print(my_fav)
print(len(my_fav))
print(my_fav[0:3])    #from 0 to 2
print(my_fav[2:]) #   from 2 to the end
print(my_fav[:4])   #from begining bto 3rd
print(my_fav[::2]) #step
text="fullstack"
#full
#stack
#fullsta

#fstring
name="mary"
fav_hobbie="reading"
print(f"my name is {name}  and i love {fav_hobbie}")
#escape characters \n  newlinbe
print("hello \n this goes to new line")
#\t-tab
print("name: \t course:")
#\"
print("she said \"hi\"")
#"don't just play on your phone program it" -barack obama
print("\"don\'t just play on your phone program it\"-barack obama")
#\'
print('it\'s a good day')
#she said "i love python programming"