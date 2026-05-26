
#Find largest element in list
a=[15,12,11,11,18,14,16,15,18]
max=a[0]
for i in range(1,len(a)):
    if a[i]>max:
        max=a[i]
print('max in the list is::',max)


#Find smallest element
min=a[0]
for i in range(1,len(a)):
    if a[i]<min:
        min=a[i]
print('min in the list is::',min)
 

#Find sum of list elements
sum=0
for i in range(0,len(a)):
    sum+=a[i]
print('sum of elements in the list is::',sum)

#Count even numbers in list
e_count=0
for i in range(0,len(a)):
    if a[i]%2==0:
        e_count+=1
print(e_count)

#Remove duplicates from list
i=0
prev_a=a.copy()#copy function takes no arguments
l=len(a)
while i<l-1:
    j=i+1
    while j<l:
         if a[i]==a[j]:
            a.pop(j)
            l-=1
         else:
            j+=1
    i+=1
print(prev_a)
print(a)
