#Tarea 3
#Ejercicio 1 Al reves
#Para los elementos de una lista 
# genera una lista con los elementos de atras hacia adelante 
# regresa la lista que se genero.
def alreves(lista):
    l = []
    for elemento in lista:
        l = [elemento] + l
    return l
lista_numeros = [1, 2, 3, 4, 5]
print(alreves(lista_numeros))
lista_vocales = ['a', 'e', 'i', 'o', 'u']
print(alreves(lista_vocales))

#FUNCION ELIMINA 
#Elimina un elemento de una lista.
def rest(lista): return lista[1:]

def elimina(lista,e):
    l = []
    for  ele in lista:
        if e == ele:
            return l + rest(lista)
        else:
            l = l + [ele]
        lista = rest(lista)
    return l
print(elimina([1, 2, 3, 4, 5, 3, 8, 9], 3))
print(elimina(['a', 'e', 'i', 'o', 'u'], 'i'))

#TOMA
#Implementa una funcion toma que toma los n primeros elementos de un alista

def rest(lista):
    return lista[1:]

def toma(n, lista):
    l = []
    elementos_tomados = 0 
    for ele in lista: 
        if elementos_tomados == n:
            return l
        else:
            l = l + [ele] 
            elementos_tomados = elementos_tomados + 1
            lista = rest(lista)
    return l
print(toma(3, [1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(toma(2, ['a', 'e', 'i', 'o', 'u']))

#TOMAINTERVALO
#Implementa un programa que toma elementos de una lista en un intervalo
#dado [a,b]. Donde a y b pertenecen a los naturales, a,b son mayores o igual a 0 y a es menor o igual a b
def rest(lista):
    return lista[1:]

def toma_intervalo(a, b, lista):
    l = []
    pos = 0
    for ele in lista:
        if a <= pos <= b:
            l = l + [ele]
        pos = pos + 1
        lista = rest(lista)
    return l
print(toma_intervalo(2, 5, [1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(toma_intervalo(1, 3, ['a', 'e', 'i', 'o', 'u']))

#Pertenece Q
#Regresa True or False si un elementos esta dentro o no de la lista dada.
def pertenece_q(elemento_buscado, lista):
    for item in lista:
        if item == elemento_buscado:
            return True
    return False
lista_ingredientes = ['harina', 'azucar', 'huevos', 'leche']
print("¿esta la harina en la lista?")
print(pertenece_q('harina', lista_ingredientes))
print("¿esta la azucar en la lista?")
print(pertenece_q('azucar', lista_ingredientes))

#UNION 

#INTERSECCIÓN
#Realiza la union entre dos conjuntos dados. 
def pertenece_q(elemento, lista):
    for item in lista:
        if item == elemento:
            return True
    return False

def union_conjuntos(conjunto1, conjunto2):
    elementos_unicos_c1 = []
    for miembro in conjunto1:
        if not pertenece_q(miembro, conjunto2):
            elementos_unicos_c1 = elementos_unicos_c1 + [miembro]
    return conjunto2 + elementos_unicos_c1

club_ajedrez = ["Ana", "Pedro", "Luis", "María"]
club_robotica = ["Carlos", "María", "Luis", "Elena"]
print("Lista de invitados unidos para el evento:")
lista_final = union_conjuntos(club_ajedrez, club_robotica)
print(lista_final)

#INTERSECCION
#Por cada elemento del conjunto 1, si el elemento pertenece al 2
#ve generando una lista con dichos elementos. Regresa la lista generada.
def pertenece_q(elemento, lista):
    for item in lista:
        if item == elemento:
            return True
    return False
def interseccion_conjuntos(conjunto1, conjunto2):
    elementos_comunes = []
    for habilidad in conjunto1:
        if pertenece_q(habilidad, conjunto2):
            elementos_comunes = elementos_comunes + [habilidad]
    return elementos_comunes

habilidades_desarrollador1 = ["Python", "Java", "C++", "JavaScript"]
habilidades_desarrollador2 = ["HTML", "Python", "SQL", "JavaScript"]

print("Lenguajes en común (Intersección):")
resultado = interseccion_conjuntos(habilidades_desarrollador1, habilidades_desarrollador2)
print(resultado)