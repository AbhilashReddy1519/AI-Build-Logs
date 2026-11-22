a = input()

#  read multiple input with desired type conversions

a,b = [int(x) for x in input("ENtet 2 num").split(" ")] # 10 20
a,b,c= [float(x) for x in input("Enter 3 float numbers :").split(',')] # 1.5,12.3,4.4 

# eval fun takes a string and evaluate the result

a = eval("10 + 20 + 30")
x = eval(input())  

# CMD arguments
from sys import argv   
print("The Number of Command Line Arguments:", len(argv))   
print("The List of Command Line Arguments:", argv)   
print("Command Line Arguments one by one:")   
for x in argv:   
  print(x) 

# py test.py 10 20 30  

# lambda function
s = lambda n:n*n
s = lambda a,b:a+b
s = lambda a,b:a if a>b else b