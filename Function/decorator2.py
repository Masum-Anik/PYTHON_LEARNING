#with argument
def anik(fun):
    def inner(x):
        return fun(x).upper()
    return inner
@anik
def masum(name):
    return "Hi ,brighter boy,"+name
print(masum("Mubin"))


#multiple decorator
def anik(fun):
    def inner(x):
        return fun(x).upper()
    return inner
@anik
def masum(name):
    return "Hi ,brighter boy,"+name
print(masum("Mubin"))

@anik
def alam(c):
    return "Hi ,Brilliant boy,"+c
print(alam("Rafan"))