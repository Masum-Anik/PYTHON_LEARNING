d={
    "name":"Asif",

    "age":23,
    "Height":6,
    "weight":70,
}
print(d["name"])
print(d["age"])
print(d["Height"])
print(d)
print(len(d))


#dictionary can use list as a data type
d={
    "name":"Asif",

    "age":23,
    "Height":6,
    "weight":[70,34,54,65]
}
print(d["weight"])
print(type(d))