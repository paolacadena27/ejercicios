#8. Imprimir la tabla de multiplicar de un número dado
print("****tabla de multiplicar****")
n=int(input("ingrese el numero: "))
print(f"***tabla del {n}***")
for i in range(1,11):
    print(f"{n}x{i}={n*i}")
