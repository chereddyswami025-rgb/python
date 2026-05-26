
#Count length of string
name=input('enter name::')
print(len(name))
#Convert string to uppercase
print(name.upper())
#Reverse a string
print(name[::-1])#string slicing

#Check palindrome string

#In Python, a string behaves similar to an array because you can access characters using indexes.
rev_name=name[::-1]
if name==rev_name:
    print(f'{name} is a palindrome')
else:
    print(f'{name} is not a palindrome')


#Count vowels in string
v=['a','e','i','o','u']
v_count=0
for i in range(0,len(name)):
    for j in range(0,len(v)):
        if name[i]==v[j]:
            v_count+=1

print(" no of vowels in the string is ::",v_count)

