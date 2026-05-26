'''
Print numbers from 1 to 10
Print even numbers from 1 to 50
Print multiplication table of a number
Find sum of first n numbers
Find factorial of number
'''

for i in range(1,11):
 print(i)


for i in range(1,51):
    if i%2==0:
        print(i)


n=int(input('enter which table you want'))
for i in range(1,11):
    print(n,'*',i,'=',n*i)