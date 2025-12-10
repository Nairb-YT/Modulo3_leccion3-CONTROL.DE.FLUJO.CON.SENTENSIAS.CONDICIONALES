"""
Ejercicio 1: Decision simple
solicita un numero y determina si es mayor o menor de edad
"""
edad = int(input("Ingresa tu edad"))
if edad >= 18:
    print("Eres mayor de Edad")
else:
    print("Eres menor de edad")

"""
Ejercicio 2: DEcision multiples con elif
solicita una nota (entre 1 y 7) y entregar una evaluacion
"""
nota = int(input("Ingresa tu nota de 1 a 7: "))

if nota == 7:
    print("Exclente")
elif nota == 6:
    print("Muy Bien")
elif nota == 5:
    print("Bien")
elif nota == 4:
    print("Suficiente")
else:
    print("Insuficiente")

"""
Ejercicio 3: Condiciones anidadas
Solicita un numero entero y determina si es positivo, cero o negqtivo
"""
numero = int(input("ingresa un numero emtero: "))

if numero > 0:
    print("numero positivo")
else:
    if numero == 0:
        print("Es cero")
    else:
        print("numero negativo")

"""
Ejercicio 4: Condicion de Bordes
Solicita un numero entre 1 y 100, verifica limites y rango
"""
valor = int(input("Ingresa un numero entre 1 y 100: "))

if valor == 1 or valor == 100:
    print("Estas en el limite")
elif 1 < valor < 100:
    print("Dentro del Rango")
else:
    print("fuera de RAngo")