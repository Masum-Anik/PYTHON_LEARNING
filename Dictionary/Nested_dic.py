#nested dictionary

d={
    "s1":{"name":"Asif",

    "age":23,
    "Height":6,
    "weight":70,
    "Hair":"black"
        },

    "s2": {"name": "Atif",

         "age": 33,
         "Height": 5.6,
         "weight": 77
         },

    "s3": {"name": "Afif",

         "age": 29,
         "Height": 5.8,
         "weight": 89
         }

}
print(d)
print(d["s1"])
print(d["s2"]["name"])

print(d["s3"]["name"])





#it gives the main keys
for i in d.keys():
    print(i)




#access the internal keys of s1,s2....etc

for i in d["s1"].keys():
    print(i)



for i in d.values():
    print("main values: ",i)


for i in d["s2"].values():
    print("values of s2: ",i)



