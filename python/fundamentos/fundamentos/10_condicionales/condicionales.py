num = 15
if num > 20:
    print("Número mayor a 20")
else:
    print("Número menor a 20")
'''
La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
Es decir que vamos a imprimir "Número menor a 20"
'''
num = 101
if num > 50:
    print("Número mayor a 50")
elif num > 100:
    print("Número mayor a 100")
else:
    print("Número menor a 10")
'''
A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
Es por eso que solo imprimirá: "Número mayor a 50"
'''
if num < 60:
    print("Número menor a 50")
elif num >= 20:
    print("el numero es mayor que 50")


# condicionales if-elif-else
# comprarar calificaciones ingresadas por el usuario
# 6 pa' 'rriba = sobresaliente
# 4 para arriba = aprobado
# por debajo de 4 = ponte a estudiar

nota1 = float(input('Ingrese su nota '))
nota2 = float(input('Ingrese su nota '))
nota3 = float(input('Ingrese su nota '))
if nota1 >= 6.0:
    print('tu primera nota fue Sobresaliente')
elif nota1 >= 4.0 and nota1 <= 5.9:
    print('tu primera nota es una Aprobatoria')
else:
    print('Tu primera nota fue Decepcionante')

if nota2 >= 6.0:
    print('tu segunda nota fue Sobresaliente')
elif nota2 >= 4.0 and nota2 <= 5.9:
    print('tu segunda nota es una Aprobatoria')
else:
    print('Tu segunda nota fue Decepcionante')

if nota3 >= 6.0:
    print('tu tercera nota fue Sobresaliente')
elif nota3 >= 4.0 and nota3 <= 5.9:
    print('tu tercera nota es una Aprobatoria')
else:
    print('Tu tercer nota fue Decepcionante')

promedio = nota1 + nota2 + nota3 / 3

if promedio >= 6.0:
    print(f'haciendo promedio... sacaste {promedio} como tu promedio, Bien hecho')
elif promedio >=4.0 and promedio <= 5.9:
    print(f'tu promedio es de {promedio}, sigue asi, vas por buen camino')
else:
    print(f'tu promedio es de {promedio}, estudia más')
# No se cumple con la condicional, por lo que no se ejecuta el bloque de código