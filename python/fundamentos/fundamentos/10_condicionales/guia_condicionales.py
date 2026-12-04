# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.
ano = int(input('Ingresa tu año de nacimiento: '))

edad = 2026 - ano

edad_faltante = 18 - edad

if edad >= 18:
    print('usted es mayor de edad')
else:
    print(f'te faltan algunos años para la mayoria de edad y te falta(n) {edad_faltante} años de edad')

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.
precio = float(input('Ingrese el precio del producto'))
if precio > 100.0:
    print(f'su precio se le aplicara un descuento del 15%. \nPrecio: {precio}, Precio con descuento: {precio*0.85}, Mas impuestos: {((precio*0.85)*0.19)+precio*0.85}')
else:
    print(f'Precio: {precio}, mas impuestos {precio*0.19}')


# 8. Validación de Contraseña
# Define una contraseña en una variable. Pide al usuario que la intente adivinar. Tienes un máximo de 3 intentos; si falla los 3, bloquea el acceso.
contrasena = "hol4"
contador = 3
intento = input('Ingrese la contraseña: ')
if intento == contrasena:
        print('Felicidades por adivinar')
else:
    contador -= 1
    print(f'Incorrecto, te quedad {contador} intentos :)')
    intento = input('Ingrese la contraseña: ')
if intento == contrasena:
        print('Felicidades por adivinar')
else:
    contador -= 1
    print(f'Incorrecto, te quedad {contador} intentos :)')
    intento = input('Ingrese la contraseña: ')
if intento == contrasena:
        print('Felicidades por adivinar')
else:
    print('Te has encontrado con un terrible destino, ¿verdad?')