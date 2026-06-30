#3. Determinar si un número ingresado es par o impar.
def par_impar():
    num=int(input("ingrese el numero entero: "))
    if num % 2 == 0:
        print(f"{num} es par")
    else:
        print(f"{num} es impar")    
