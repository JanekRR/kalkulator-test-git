print("instrukcja, wpisz + dla dodawania, itd. dla innych działań")

a = float ( input ("podaj A: ") )
b = float ( input ("podaj B: ") )
operacja = input ("podaj operacje : ")

if operacja == "+":
    print ( f"{a} + {b} = {a+b}") 
elif operacja == "-":
    print ( f"{a} - {b} = {a-b}")
elif operacja == "/":
    print ( f"{a} / {b} = {a/b}")
elif operacja == "**" or operacja == "^":
    print ( f"{a} ** {b} = {a**b}")