# 1. Números Pares Dinámicos
# Desarrolla un programa que solicite al usuario cuántos números pares desea ver ($n$). El programa debe imprimir los primeros $n$ números pares positivos.

numeros_pares = int(input('cuantos numeros pares quieres ver: '))
numero_par = 0
cadena = 0

while cadena < numeros_pares:
    numero_par += 2
    cadena += 1
    print(numero_par)


# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.
ano = int(input('Ingresa tu año de nacimiento: '))

edad = ano - 2026

if edad >= 18:
    print('usted es mayor de edad')
else:
    print('te faltan algunos años para la mayoria de edad')