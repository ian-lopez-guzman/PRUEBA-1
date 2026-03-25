numero = int(input("escribe un  numero: ")) #para que el usuario digte un unmero
edad = int(input('ingresa tu edad: '))  # es para ingresar una edad
nota = int(input("Pon tu nota total:  ")) #dar al usuario insertar su nota

if numero >= 0: #el comando if para que funcione el codigo
    print("numero positivo") #el print que si el numero es mayor o igual a 0 de este

if edad >= 18:  # el comando if para que funcione el codigo
        print("mayor de edad")  # si es mayor a 18 saldra este print
else:  # esto es para que si tiene otra edad no salga el print de mayor de edad
        print("eres menor de edad")  # esto es el print de si eres menor de edad junto al else

if nota >= 100_90: #el comando if
    print("exelente") #dar el print si cumple las normas del if
elif nota >= 70_90: #el primer elif
    print("regular") #dar el print si se cumplas las reglas del elif
elif nota >= 60_69: #2do comando de elif
    print("Mala") #dar el print si se cumple el elif
else: #dar este comando si la nota es muy baja
    print("reprobado") #dar el print de este comando si el else lo afirma