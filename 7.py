#7. Verificar si un número es primo.
while True:
   
  num=int(input("ingrese numero: "))
  if num>0:
     break 
i=1
primo=True
for i in range(num):
 if i>2:
    if num%i==0:
       primo= False
       break
    else:
       continue
if primo==True:
   print("si es primo: ")
else:
   print("no es primo")       
