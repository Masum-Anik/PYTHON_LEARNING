#break
for i in range(2,10):
    for j in range(2,i):
        if i%j==0:
            print(i, "Equals to",j,"*",i//j )
            break

#continue

for i in range(20):
    if (i%2==0):
       continue
    else:
        print(i, "is odd")


for i in range (2,10):
    for j in range(2,i):
        if i%j==0:
            print(i ,"is not a prime number")
            break


    else:
        print(i ,"is prime")


def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"

print(http_error(418))