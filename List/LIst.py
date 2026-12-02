f=[1,22,33,4,5,45]
r=[1,2,3,4,8,5]
print(f+r)
a=f+r

##for loop
for i in a:
    print(i**2)


#add value
f.append(67)
print(f)

#positive indexing
print(f[0])

#negetive indexing
print(f[-3])

#print according to range

print(f[2:6])
print(a[-5:-1])

#specific number to last
print(a[-4:])

#first to last
print(a[0:])

#last to first
print(a[:-1])
