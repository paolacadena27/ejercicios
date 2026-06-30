#2. Calcular la edad de una persona según su año de nacimiento.
while True:
    anio_nacimiento=int(input("ingrese el año de nacimiento: ,"))
    if anio_nacimiento>0:
        break
while True:
    mes=int(input("ingrese el mes de nacimiento: ,"))
    if mes>0 and mes<13:
        break
while True:
    dias=int(input("ingrese el dia: ,"))
    if mes>0 and mes<31 :
        break
if mes<=6 and mes<30:
    edad=2026 - anio_nacimiento
    print(f"la edad de la persona es: {edad}")
else:
    edad=2026-anio_nacimiento
    print(f"la edad de la persona es: {edad}")        
            