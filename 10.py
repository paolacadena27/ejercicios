#10. Juego de adivinar el número: la PC elige un random y tú debes adivinarlo con
#pistas de "mayor/menor".
import random
print("****juego de adivinar***")
numero= random.randint(1,100)
print(numero)
acierto=False
while acierto==False:
    respuesta=int(input("ingrese el numero: "))
    if respuesta==numero:
        acierto=True
        break
    elif respuesta>numero:
        print("el numero a divinar es menor")
    else:
        print("el numero a adivinar es mayor")
print("gran trabajo el numero era" , numero)
            