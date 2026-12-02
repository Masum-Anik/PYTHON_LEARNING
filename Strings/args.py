def anik(*args):
        print(args)

anik(1,2,3,4,5,6,7,8,9)
anik(1,2,3,4,5,6,7)
anik(1,2,3,4,5,6,7,8,9,2,34,23,23,3,133)
anik("i am a teacher",23,4.5,True)


def arik(*args):
    print(args[2])


anik(1, 2, 3, 4, 5, 6, 7, 8, 9)

#we can use regular arguments with *args

def knik(a,*args):
    for i in args:
        print(a,i)


knik("hi",'Anik', 'Rupa','Hasim')


#we use **args to send unknown number of keyword arguments .it plays rule as like dictionary

def fun(**Kargs):
    for i in Kargs:
        print(i,Kargs[i])



fun(age=23,Name="isnan")
fun(age=45,Hair="Long black",Location="Cumilla")


def fun(**AB):
    print("His Hair is :", AB["Hair"])


fun(age=45, Hair="Long black", Location="Dhaka")
