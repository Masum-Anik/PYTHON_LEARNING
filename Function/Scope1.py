
#local Variable

def s():
    x=90
    def innerfunc():

        print(x)
    innerfunc()
s()

#global variable

x=80
def s():
    x=90
    def innerfunc():

        print(x)
    innerfunc()
s()
print(x)

#To change the value of a global variable inside a function, refer to the variable by using the global keyword:
x=30
def s():
   global x
   x=60

   def innerfunc():
       print(x)

   innerfunc()

s()
print(x)

#Nonlocal keyword



