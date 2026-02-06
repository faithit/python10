#elif-to test for multiple condition
"""
if..elif..else
if condition1:
    block of code to be executed if condition1 is true
elif condition2:
    block of code to be ececuted if condition2 is true
else:
    #block of code to be excuted if neither of conditions are true
"""
#a program that asks user marks then prints the grade
#80-100 -A
#70-80 -b
#60-70 -c
#50-60-d
#else fail
marks=int(input("enter your marks"))
if marks>=80 and marks<=100:
    print("GRADE A")
elif marks>=70 and marks<80:
    print("GRADE B")
elif marks>=60 and marks<70:
    print("GRADE C")
elif marks>=50 and marks<60:
    print("GRADE D")
else:
    print("fail")




