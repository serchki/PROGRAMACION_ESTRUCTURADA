'''
  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- Sin estructuras de control
  2.- Sin funciones


print("\033c")
num=int(input("ingrese el numero de la tabla que desea multiplicar \n"))
con=1


r1=num*con
print(f"{num} x {con} = {r1}")
con+=1

r2=num*con
print(f"{num} x {con} = {r2}")
con+=1

r3=num*con
print(f"{num} x {con} = {r3}")
con+=1

r4=num*con
print(f"{num} x {con} = {r4}")
con+=1

r5=num*con
print(f"{num} x {con} = {r5}")
con+=1

r6=num*con
print(f"{num} x {con} = {r6}")
con+=1

r7=num*con
print(f"{num} x {con} = {r7}")
con+=1

r8=num*con
print(f"{num} x {con} = {r8}")
con+=1

r9=num*con
print(f"{num} x {con} = {r9}")
con+=1

r10=num*con
print(f"{num} x {con} = {r10}")

  Crear un programa que calcule e imprima cualquier tabla de multiplicar

  Restricciones: 
  1.- con estructuras de control
  2.- Sin funciones

#con for
num_t=int(input("ingrese el numero de la tabla que desea multiplicar \n"))
for num in range(1,11):
  r=num_t*num
  print(f"{num_t} x {num} = {r}")

#con while
num_t=int(input("ingrese el numero de la tabla que desea multiplicar \n"))
num=1
while num<=11:
   r=num_t*num
   print(f"{num_t} x {num} = {r}")
   num+=1
print("\033c")
def tabla(num_tab,n):
 mul=num_tab*n
 print(f"{num_tab} x {n} = {mul}")
 n+=1
 return n

#inicia aqui
num_tabla=int(input("ingrese el numero de la tabla que desea multiplicar \n"))
num=1

n=tabla(num_tabla,num)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
n=tabla(num_tabla,n)
'''
print("\033c")
def tabla(num_tab,n):
 mul=num_tab*n
 print(f"{num_tab} x {n} = {mul}")
 n+=1
 return n

#inicia aqui
num_tabla=int(input("ingrese el numero de la tabla que desea multiplicar \n"))
num=1

for n in range(10,0,-1):
  n=tabla(num_tabla,n)