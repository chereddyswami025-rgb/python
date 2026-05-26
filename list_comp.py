nums=[1,2,3,4,5,6,7,8,9,0]
print (nums)

new_list=[i for i in nums]
print(new_list)

my_list=[i for i in nums if i%2!=0]#var loop cond
print(my_list)

#map function
#map(function, iterable)
def factorial(x):
    fact=1
    for i in range(1,x+1):
        fact*=i
    return fact

res=map(factorial,nums)
 # print(list(res))

#lambda function
#We use map() when we want to apply the same operation to every element in a list (or iterable).
n_list=map(lambda x:x**3,nums)
print(list(n_list))

n_list2=map(lambda x:'even' if x%2==0 else 'odd' ,nums)
print(list(n_list2))
alphas='abcd'
n_list3=[(i,j) for i in alphas for j in nums ]
print(n_list3)

#zip() is used to combine multiple iterables together element by element.
letters=['a','b','c','d','e','f','g','h','i','j']
print(list(zip(nums,letters)))


#dictionaries
n_li4={num:letter for num,letter in zip(nums,letters)}
print(n_li4)