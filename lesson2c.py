# python dictionary
person={
    "firstname" : "JOhn",
    "lastname" : "Doe",
    "age" : '22',
    "salary" :'44000',
    "favorite-color" : ['blue',"green"]
}

print(person)

# access key value
print(person["firstname"])
print(person['lastname'])

# update key value pairs
person["age"]=34
print(person)

person["lastname"]='Allan'
print(person)

person['salary']=53000
print(person)

# adding a new key value pair
person["passport"]="hje2274"
print(person)

# delete the salary
del person["salary"]
print(person)

del person["firstname"]
print(person)