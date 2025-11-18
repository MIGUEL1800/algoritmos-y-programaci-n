# ejercicios con SET
# nivel 1 fundamentos y operaciones básicas de conjuntos
'''
1.  crea dos conjuntos  con nombres de estudiantes de dos grupos distintos y muestra los nombres
 que pertenecen a ambos grupos
'''
grupoA = {"juan","pepe","pedro"}
grupoB = {"alex","jose","pepe"}

comun = grupoA & grupoB
print("estudiantes en comun de ambos grupos:",comun)

# 2. dado un conjunto de números verificar si un número dado pertenece al conjunto
number ={1,6,2,67,34,98,0}
consulta = 7 #int(input("escriba un número: "))
print("está en lista el número?", consulta in number)

# 3. crea un conjunto con letras de una palabra y muestra cuántas letras únicas tiene
alfabeto = {"s","o","l","e","a","d","o"}
unica = set(alfabeto)
print("letras únicas:", unica)
print("cantidad de letras:",len(alfabeto))

# 4. convierte una lista con elementos repetidos en un conjunto para eliminar los duplicados
nombres = ["marco","olga","pepe","lisa","marco","jose","nicol"]
unico = set(nombres)
print("nombres únicos:", unico)

# NIVEL 2 OPERACIONES ENTRE CONJUNTOS
# 1. dado dos conjuntos de cursos aprobados por un estudiante y los cursos disponibles, muestra los que aún no aprobó
aprobados = {"física",
             "química",
             "biología",
             "música"}
disponibles = {"tecnología",
               "lenguaje",
               "física",
               "religión"}
pendientes = disponibles - aprobados
print(pendientes)

# 2. conjuntos de empleados de dos áreas distintas y muestra el conjunto total de empleados sin duplicados
ventas = {"luis","vanesa","carlos","ariana"}
transporte = {"jose","luis","mario","vanesa"}
total = ventas | transporte
print(total)

# 3. dados dos conjuntos de productos en oferta y en stock, muestra los productos que están en oferta y disponibles
oferta = {"pepsi","7up","simba"}
stock = {"7up","coca-cola","pop"}
disponible = oferta & stock
print(disponible)

# 4. crea un conjunto de números del 1 al 10 y otro con números pares, muestra los impares
# pendiente
number = {1,2,3,4,5,6,7,8,9,10}
pares = {2,4,6,8,10,12,14,16}
impares = (number | pares)
print("los números impares son:", impares)

# NIVEL 3  métodos y validaciones lógicas
# 1. crea un conjunto de nombres de usuarios registrados y usa un método de conjunto para agregar uno nuevo solo si no existe
usuarios = {"tulio","bodoque","beemo","otto"}
usuarios.add("pelé")
print(usuarios)
#print(help(usuarios))

# 2. dado un conjunto con elementos, elimina un elemento de forma segura sin generar error si no existe
conjunto = {"hola","pepe","balón","dinosaurio"}
conjunto.discard("pepe")
print(conjunto)

# 3. comprueba si un conjunto A  es subconjunto de conjunto B y muestra el resultado
conA = {2,8}
conB = {2,3,4,6,7,8,2}
print("A es un subconjunto de B?: ",conA.issubset(conB))

# 4. dado dos conjuntos de permisos de usuario, muestra si son exactamente iguales o diferentes
permiso = {"lectura","escritura","aplicación"}
acceso = {"lectura","edición","diseño"}
if permiso == acceso:
    print("son iguales")
else:
    print("no son iguales")

# NIVEL 4 APLICACIONES CONCEPTUALES CON LÍGOCA REAL
# dado un conjunto de clientes activos y otro de clientes morosos, muestra los clientes que están activos pero no morosos
activos = {"luis","marco","tarma"}
morosos = {"otto","tarma","luis"}
pendientes = activos - morosos
print("clientes activos y morosos: ",pendientes)

# 2. crea dos conjuntos con sintomas de enfermedades y muestra los síntomas comunes entre ambas
dengue = {"fiebre","dolor muscular","mareo"}
covid19 = {"fiebre","hemorragia","erupciones"}
comun = dengue & covid19
print("síntomas comunes entre dengue y covid19:", comun)

# 3. dado un conjunto de correos enviados y otro de correos entregados, muestra correos no entregados
envi = {"banco","internet","alquiler","hotel"}
ente = {"internet","alquiler","transporte","rr.hh"}
noenvi = envi - ente
print("correos no entregados:",noenvi)
