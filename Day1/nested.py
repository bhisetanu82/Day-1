# nested if else:#WAP to accept value of A,B,C and find max value

#if condition-1:
    #if condition-2
             #stmt
    #else:
             #stmt
#else:
    #if condition-3:
        #stmt
    #else:
        #stmt
a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))

if a > b:
    if a > c:
        print("a is greater", a)
    else:
        print("c is greater", c)
else:
    if b > c:
        print("b is greater", b)
    else:
        print("c is greater", c)
