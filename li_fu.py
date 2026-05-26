v=['a','e','i','o','u']
print(v[3])

v.append('m')
v.insert(3,'l')
v.extend(['i','k','a'])
print(v)
v.remove('e')#it is a element
print(v)
ele=v.pop(3)#pop and del uses index to pop
print(ele)
v1=v.copy()
print(v1)
print(v.count('a'))#counts no of occurrences

v.sort()
print(v)

if 'z' not in v:
    print('z  is not present')

if 'e' in v:
    print('e is present') 
 
