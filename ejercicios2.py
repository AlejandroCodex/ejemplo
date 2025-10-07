
a = int(input())
b = int(input())
c = int(input())

if(a > b):
    if(a > c):
        print(a,"es mayor")
    else:
        if(c > b):
            print(c, "es mayor")

else:
    if(b > c):
        print(b, "es mayor")
    else:
        if(c > a):
            print(c, "es mayor")