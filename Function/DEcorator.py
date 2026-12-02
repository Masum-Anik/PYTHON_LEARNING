
def mn(fun):
    def inner():

     return fun().upper()
    return inner

@mn
def anik():

    n= "Hello, Sakinah"
    print(n)
    return n
print(anik())


#example 2
def mn(fun):
    def inner():

        return fun().upper()+ " Assalamualikum".upper()
    return inner

@mn
def anik():
    n= "Hello, Sakinah"
    print(n)
    return n
print(anik())