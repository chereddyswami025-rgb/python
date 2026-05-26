p1={2,3,5,7,11,13,17,19}
p2={2,3,5,7,11,53,59,67,71}
print(p1)

p1.add(23)

print(p1)

p1.remove(3)#If element is not present → gives error.
print(p1)

p1.discard(11)#But if element is absent → no error.
print(p1)

p1.update([31,37,39])
e=p1.pop()#returns popped element,Removes random element.
print(e)


print(p1.intersection(p2))
print(p1.union(p2))
print(p1.difference(p2))
print(p1.symmetric_difference(p2))
print(p1.issubset(p2))
print(p2.issuperset(p1))
