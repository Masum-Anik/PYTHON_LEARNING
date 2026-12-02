A="Anik Masum  Alam "
b=A.split(" ")
print(b)

#WE can split them accordind to ,-,_ or given symbols
A="Anik, Masum, Alam"
b=A.split(",")
print(b)

A="Anik,_Masum_Alam"
b=A.split("_")
print(b)

A="Anik/Masum/Alam"
b=A.split("/")
print(b)

#we can split them according to word or any alphabet

A="Anik Masum  Alam "
b=A.split("s")
print(b)

A="Anik Masum  Alam "
b=A.split("Masum")
print(b)


A="Anik Masum Alam "
b=A.split(" ")
print(b)
c=" ".join(b)
print(c)