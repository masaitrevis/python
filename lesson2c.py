# Dictionary
# it is a collection of key value pairs{}

person={
       'firstname':'John',
       'lastname':'Doe',
       'age':20,
       'salary':5000,
       'favourite_colors':["Blue" ,"green" ,"red"]
}

print(person)

# updating dictionary

person['age']=30
print(person)
 
person['firstname']='Trevis'
print(person)

# adding item on dictionary

person['passport']='12deha05'

print(person)
# deleting items on dictionary

del person['lastname']
del person['firstname']
del person['salary']

print(person)
person['salary']=3000
print(person)

person['name']='trevis masai'

person['id no']=6783758

print(person)

person['hobbies']=['football' ,'gaming' ,'swimming']
print(person)