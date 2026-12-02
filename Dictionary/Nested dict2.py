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

for i in d["s1"].values():
    print(i)

for i in d["s2"].items():
    print(i)


d.pop("s2")
print(d)

p=d.get("s1")
print(p)

f=d["s1"].get("age")
print("Age is :",f)

d.clear()
print(d)