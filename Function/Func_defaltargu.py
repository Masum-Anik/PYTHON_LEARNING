i=5
def f(arg=i):
    print(arg)


i=9
f()

#if we give argument into the fun then it will change the value of print

n=5
def f(arg=n):
    print(arg)


n=9
f(n)

#print value as list
def f(n):
    c=[]
    for i in range(1,n):
     c.append(i)
    print(c)
f(8)



