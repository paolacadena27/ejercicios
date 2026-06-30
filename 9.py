#9. Sumar los dígitos de un número entero (ej. 123 → 1+2+3 = 6).
print("****suma de digitos****")
num=input("ingrese numero: ")
suma=sum(int(d) for d in num)
print(f"suma={suma}")
