kalkulif.py
x= int(input("zadej prvmí číslo:"))
y= int(input("zadejte druhé číslo:"))
soucet = x + y
rozdíl = x - y
součin = x * y
podíl = x / y

operator = input("Zadejte +,-,*,/:")
if operator == "+":
    print(f"Součet:{soucet}")
elif operator == "-":
    print(f"Rozdíl:{rozdíl}")
elif operator == "*":
    print(f"součin:{součin}")
elif operator == ":":
    print(f"podíl:{podíl}")
