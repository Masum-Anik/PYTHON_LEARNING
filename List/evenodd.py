l=[1,2,3,45,6,7,4,322,5,7]
Even=[]
Odd=[]
for i in l:
    if i%2==0:
        Even.append(i)
    else:
     Odd.append(i)
print(Even,Odd)

#list into dictionary

l=[1,2,3,45,6,7,4,322,5,7]
Even={"EVEN":[]}
Odd={"ODD":[]}
for i in l:
    if i%2==0:
        Even["EVEN"].append(i)
    else:
     Odd["ODD"].append(i)
print(Even,Odd)

new=[x for x in l if x%2==0]
new2=[x for x in l if x%2!=0]
print(new)
print(new2)
