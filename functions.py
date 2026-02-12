#function- performs a specific task
# def functionname():
    #block of code
#creating a function
def greet():
    print("hello goodmorning")
#calling the function
greet()
greet()
#another function
def demo():
    print("This is a python function")
#calling the function
demo()
#function with parameters
def greetings(first_name):
    print("Hello goodmorning",first_name)
#calling the function
greetings("jane")
greetings("kamau")
#function with multiple parameters and a default parameter value
def chrome(name,age=18):
    print(f"Hello {name} you are {age} years old")
#calling the function
chrome("mary",20)
chrome("luke",17)
chrome("james")
chrome("cate")
#function that calculates area of rectangle
def areaOfRectangle(l,w):
    area=l*w
    print(f"The area of rectangle with length {l}  and width {w} is {area}")
#calling the function
areaOfRectangle(10,45)
areaOfRectangle(50,67)
#function that calculates area of a circle.3.14*r*r
def areaOfCircle(r):
    area=3.14*r*r
    print(f"The area of a circle with radius {r} is {area}")
#calling the function
areaOfCircle(10)
