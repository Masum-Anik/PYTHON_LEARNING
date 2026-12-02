d={
    "name":"Asif",

    "age":23,
    "Height":6,
    "weight":70,
}
for i in d:
    print(i)

#access the value and keys
for i in d:
    print(d[i])

for i in d.keys():
    print(i)

for i in d.values():
    print(i)


#access key and values together

for i,j in d.items():
    print(i,j)

#coppy dictionary

dict=d.copy()
print("the coppied dict is: ",dict)