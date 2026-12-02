
#nonlocal keyword
def an():
    x=40
    def innerfunc():
        x=34
        print(x)
    innerfunc()
    return x

print(an())

def an():
    x=40
    def innerfunc():
     nonlocal x
     x=34
     print(x)
    innerfunc()
    return x

print(an())