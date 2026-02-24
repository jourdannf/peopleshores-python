import calculation as calc

num = int(input("Enter a number: "))

if num%2 == 0:
    print(calc.subtractOne(num))
else:
    print(calc.addOne(num))

print(calc.__doc__)