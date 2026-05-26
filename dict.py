d1={
    'name':'swami',
     'age':20,
     'city':'banglore'
}

print(d1['age'])

print(d1.keys())
print(d1.values())
print(d1.items())
# print(d1.popitem())

print(d1.get('age'))
print()

d1.update({'age':19})
print(d1)
print(d1.pop('age'))
d1.setdefault('dept',0)

print(d1)