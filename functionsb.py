#function  with return keyword returns a value

#function that adds two numbers and returns the sum
def addTwoNumbers(num1,num2):
    sum=num1+num2
    return sum
#calling the function and storing the returned value in a variable
result=addTwoNumbers(10,20)
print("The sum is",result)
#way 2
print(addTwoNumbers(49,37))
#function that multiples two numbers
def multplyTwoNumbs(a,b):
    return a*b
#calling the function
print(multplyTwoNumbs(30,56))
prod=multplyTwoNumbs(10,20)
print("The product is",prod)
#function that determines even or odd number
def evenOrOdd(x):
    if x%2==0:
        print(x,"is even")
    else:
        print(x, "is odd")
evenOrOdd(8)
evenOrOdd(7)
#a function thats prints student name and course
def student_info(name,course):
    return f"Student name is : {name} and  studying {course}"
#caling the function
print(student_info("otieno","MIT"))
#a function thats finds maximum of two numbers
def maximum(c,d):
     return max(c,d)
#calling the function
print(maximum(10,40))

