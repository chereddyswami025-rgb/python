'''
 Find sum of digits
Palindrome number check'''

#Print numbers from 10 to 1
# i=11
# while i>0:
#     print(i)
#     i-=1

#Reverse a number
n=int(input('enter num to reverse::'))
m=n
# rev=0
# while n!=0:
#     rem=n%10
#     rev=rev*10+rem
#     n=n//10

# print(f'rev of {m}=',rev)


#Count digits in a number
c=0
while m!=0:
    c=m%10
    m=m//10
print(c)




