# Programm palub kasutajal sisestada arvu. Kasutaja sisestab arvu.
#Programm määrab, kas arv on paaris või paaritu, ja annab vastava tagasiside.

#Modulus(%)-näitab jääki jagamisel

""" arv = int(input("Sisesta üks arv: "))
answer = (arv % 2)
if answer == 0:
    print("See on paarisarv!")
else:
    print("See on paaritu arv!") """


""" n = int(input("Sisesta üks arv: "))
if n % 2 == 0:
    print("Arv on paaris!")
else:
    print("Arv on paaritu!")  """


#ternary operator- kas tingimus on täidetud või mitte(kui on kaks valikut)
# n = int(input("Sisesta üks arv: "))
# print("Arv on paaris" if n % 2 == 0 else "Arv on paaritu")


n = int(input("Sisesta üks arv: "))

match n % 2:
    case 0:
        print("Arv on paaris")
    case _:
        print("Arv on paaritu")


""" from colorama import Fore, Style

n = int(input("Sisesta üks arv: "))

match n % 2:
    case 0:
        print(Fore.GREEN + "Arv on paaris" + Style.RESET_ALL)
    case _:
        print(Fore.LIGHTMAGENTA_EX + "Arv on paaritu" + Style.RESET_ALL) """

