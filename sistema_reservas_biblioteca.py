nombre_estudiantes=input("ingresa el nombre del estudiante:")
titulo_libro=input("ingresa el titulo del libro:")
cantidad_dias_prestamos=int(input("ingresa la cantidad de dias de prestamos"))

with open("prestamos.txt","+a") as file:
    file.write(f"{nombre_estudiantes},{titulo_libro},{cantidad_dias_prestamos}\n")
    file.seek(0)
    biblioteca=file.read()
    print(biblioteca)

contador=0
acumulador=0

for registro in biblioteca.splitlines():
    nombre_estudiantes,titulo_libro,cantidad_dias_prestamos=registro.strip().split(",")
    cantidad_dias_prestamos=int(cantidad_dias_prestamos)
    contador+=1
print(contador)
acumulador+=cantidad_dias_prestamos

promedio=acumulador/contador
print(promedio)
nombre_buscado=input("ingresa el nombre del estudiante:")

encontrado=False

for registro in biblioteca.splitlines():
    nombre_estudiantes,titulo_libro,cantidad_dias_prestamos=registro.strip().split(",")

    if nombre_estudiantes==nombre_buscado:
        encontrado=True
        print(titulo_libro)
        print(cantidad_dias_prestamos)

if encontrado==False:
    print("no se encontro ningun prestamo para ese estudiante")

prestamos_largos=0

for registro in biblioteca.splitlines():
    nombre_estudiantes,titulo_libro,cantidad_dias_prestamos=registro.strip().split(",")
    cantidad_dias_prestamos=int(cantidad_dias_prestamos)

    if cantidad_dias_prestamos>7:

        print(nombre_estudiantes)
        print(titulo_libro)

        prestamos_largos+=1
print(prestamos_largos)

nombre_eliminado=input("ingresa el nombre del estudiante que quiere elimimar el prestamo:")

with open("prestamos.txt","+r") as file:
    biblioteca=file.read()
prestamos_preservar=[]

for registro in biblioteca.splitlines():
    nombre_estudiantes,titulo_libro,cantidad_dias_prestamos=registro.strip().split(",")

    if nombre_estudiantes==nombre_eliminado:
        pass
    
    else:
        prestamos_preservar.append(registro)

with open("prestamos.txt","w") as file:
    for requisitos in prestamos_preservar:
        file.write(f"{registro}\n")


    