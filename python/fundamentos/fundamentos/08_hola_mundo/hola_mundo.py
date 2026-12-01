# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)

print("Hola Mundo")
print("Hello World")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"


# a) Usando comas
# (tu código aquí)
print(f"Hola {nombre}")
print("Hola ", nombre)

# b) Usando +
# (tu código aquí)
print("Hola " + nombre)



# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
# (tu código aquí)
print(f"Hola {str(numero)}!")
print("Hola ",str(numero),"!")
# b) Usando +
# (tu código aquí)
print("Hola "+str(numero)+"!")
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
# (tu código aquí)
print("Me encanta {} y {}.".format(comida1,comida2))

# b) Con f-string
# (tu código aquí)
print(f"Me encanta {comida1} y {comida2}.")



# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)

print(f"hola mundo, me gusta la {comida1}".upper())
# hacer una lista con las letras separadas de la palabra "Paragaricuturimicuaro"
# crear 4 variables con palabras utilizando las letras
# une todas al final

lista = ['p','a','g','r','i','c','u','t','m','o']

palabra1 = lista[5].upper()+lista[6]+lista[9]+lista[7]+lista[1]
palabra2 = lista[5].upper()+lista[6]+lista[1]+lista[3]+lista[7]+lista[9]
palabra3 = lista[2].upper()+lista[9]+lista[3]*2+lista[1]
palabra4 = lista[2].upper()+lista[1]+lista[3]*2+lista[1]
print(f"plabras: {palabra1}, {palabra2}, {palabra3} y {palabra4}")