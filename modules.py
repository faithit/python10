#a  module is a python file that can can contain functions etc
#that we cn reuse
#built-in modules
#import math
#import with an alias
import math as m
import random
import datetime
print(m.sqrt(25))
print(m.pi)
print(m.pow(2,3))
print(m.ceil(3.47))
print(random.randint(1,15))
#todays date  and time
print(datetime.datetime.now())
today=datetime.datetime.now()
print(today.year)
print(today.month)
print(today.hour)