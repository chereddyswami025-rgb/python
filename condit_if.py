


#Check whether number is positive or negative
a,n,age=map(int, input('enter a,n,age value::').split())#multiple inputs


#split()=Splits input by spaces while running.
#map(int, ...)=Converts strings into integers.in this question only'''



if a>0:
    print(f"{a} is positive")
else:
    print(f"{a} is negative")


#Check whether number is even or odd
if n%2==0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")



#Check eligible for voting or not
if age>18:
    print(f"{age} is eligible for vote")
else:
    print(f"{a} is not eligible for vote")




    
