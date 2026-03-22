a=int(input("Enter a number between 1_30"))
for x in range(a):
    if x % 20==0:
        print("twist")
    elif x % 15==0:
        pass
    elif x % 5==0:
        print("fizz")
    elif x % 3==0:
        print("buzz")
    else:
        print(x)
