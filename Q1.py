#Q1. Swap Two Numbers (Without Third Variable)
#a = 5, b = 7. Swap them using only + and -.
a = 5
b = 7
print(f"The numbers are {a} and {b}")
sum = a+b
a=sum-a
b=sum-b
print(f"The numbers are {a} and {b}")
