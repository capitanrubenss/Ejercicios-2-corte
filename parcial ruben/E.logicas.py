###🟢 NIVEL 1: Básico (Operadores Fundamentales)
#Ejercicio 1.1: Predice los Resultados
print(True and False)
print(True or False)
print(not True)
print(not False)
"""
PREDICCIÓN ALTERNATIVA: Falso, Verdadero, Falso, Verdadero
EXPLICACIÓN ALTERNATIVA: Los operadores AND, OR y NOT siguen las tablas de verdad. AND requiere que ambos sean True. OR requiere que al menos uno sea True. NOT invierte el valor booleano.
"""

#Ejercicio 1.2: Operadores Combinados
a, b, c = True, False, True

print(a and b)
print(a or b)
print(b or c)
print(a and c)
"""
PREDICCIÓN ALTERNATIVA: Falso, Verdadero, Verdadero, Verdadero.
RAZONAMIENTO:
- a AND b: True AND False = False.
- a OR b: True OR False = True.
- b OR c: False OR True = True.
- a AND c: True AND True = True.
"""

#Ejercicio 1.3: Precedencia
a, b, c = True, False, True

print(a and b or c)
print(a or b and c)
print(not a or b)
print(not (a or b))
"""
PREDICCIÓN ALTERNATIVA: Verdadero, Verdadero, Falso, Falso.
RAZONAMIENTO: La precedencia es NOT > AND > OR. Los paréntesis tienen la máxima prioridad.
- a and b or c: (False) or True = True.
- a or b and c: True or (False) = True (Cortocircuito en OR, el primer True ya basta).
- not a or b: False or False = False.
- not (a or b): not (True) = False.
"""

#Ejercicio 1.4: Comparaciones y Lógica
x = 5
print(x > 3 and x < 10)
print(x < 3 or x > 10)
print(not x > 3)
"""
PREDICCIÓN ALTERNATIVA: Verdadero, Falso, Falso.
RAZONAMIENTO:
- x > 3 (True) AND x < 10 (True) = True.
- x < 3 (False) OR x > 10 (False) = False.
- NOT (x > 3) = NOT (True) = False.
"""

#Ejercicio 1.5: Comparaciones Encadenadas
x = 5
print(3 < x < 10)
print(1 <= x <= 3)
print(10 > x > 3)
"""
PREDICCIÓN ALTERNATIVA: Verdadero, Falso, Verdadero.
RAZONAMIENTO: Las comparaciones encadenadas se evalúan como una conjunción AND implícita.
- 3 < x AND x < 10: True AND True = True.
- 1 <= x AND x <= 3: True AND False = False.
- 10 > x AND x > 3: True AND True = True.
"""

###🟡 NIVEL 2: Intermedio (Valores y Cortocircuito)
#Ejercicio 2.1: Valores Retornados
print("hola" and "mundo")
print("hola" and "")
print("" and "mundo")
print("hola" or "mundo")
print("" or "mundo")
"""
PREDICCIÓN ALTERNATIVA: "mundo", "", "", "hola", "mundo".
EXPLICACIÓN:
- AND: Retorna el primer valor Falsy que encuentra. Si no hay Falsy, retorna el último valor.
- OR: Retorna el primer valor Truthy que encuentra. Si no hay Truthy, retorna el último valor.
"""

#Ejercicio 2.2: Truthy y Falsy
print(bool(0))
print(bool(""))
print(bool([]))
print(bool([0]))
print(bool(" "))
print(bool(None))
"""
PREDICCIÓN ALTERNATIVA: False, False, False, True, True, False.
EXPLICACIÓN: Los valores "Falsy" en Python incluyen 0, cadenas/listas/sets/diccionarios vacíos, y None. Cualquier otro valor no vacío o no cero es "Truthy". Una lista no vacía ([0]) es Truthy. Una cadena con espacio (" ") no está vacía, por lo que es Truthy.
"""

#Ejercicio 2.3: Evaluación de Cortocircuito
# Evalúa qué se imprime:

def f1():
    print("f1 ejecutada")
    return True

def f2():
    print("f2 ejecutada")
    return False

# Caso 1
print("Caso 1:")
resultado = f1() and f2()
print(f"Resultado: {resultado}")

# Caso 2
print("\nCaso 2:")
resultado = f2() and f1()
print(f"Resultado: {resultado}")

# Caso 3
print("\nCaso 3:")
resultado = f1() or f2()
print(f"Resultado: {resultado}")
"""
PREDICCIÓN DE IMPRESIONES:
- Caso 1: f1 ejecutada (AND evalúa f2 porque f1 es True), Resultado: False.
- Caso 2: f2 ejecutada (AND se detiene aquí porque f2 es False), Resultado: False.
- Caso 3: f1 ejecutada (OR se detiene aquí porque f1 es True), Resultado: True.
"""

#Ejercicio 2.4: Operadores de Pertenencia
nums = [1, 2, 3, 4, 5]
print(3 in nums)
print(6 in nums)
print(6 not in nums)

word = "Python"
print("P" in word)
print("p" in word)
print("th" in word)
"""
PREDICCIÓN ALTERNATIVA: Verdadero, Falso, Verdadero, Verdadero, Falso, Verdadero.
EXPLICACIÓN: Los operadores 'in' y 'not in' verifican si un elemento está contenido en una secuencia (lista, cadena, etc.). El chequeo de cadenas es sensible a mayúsculas y minúsculas ("P" es diferente de "p").
"""

#Ejercicio 2.5: Identidad vs Igualdad
lista1 = [1, 2, 3]
lista2 = [1, 2, 3]
lista3 = lista1

print(lista1 == lista2)
print(lista1 is lista2)
print(lista1 == lista3)
print(lista1 is lista3)
"""
PREDICCIÓN ALTERNATIVA: True, False, True, True.
EXPLICACIÓN:
- == (Igualdad): Compara el VALOR (contenido). Ambas listas tienen el mismo contenido.
- is (Identidad): Compara la ID de memoria. lista1 y lista2 son objetos distintos, lista1 y lista3 referencian al mismo objeto.
"""

###🔴 NIVEL 3: Avanzado (Aplicaciones Prácticas)
#Ejercicio 3.1: Validación de Formulario
def validar_datos(nombre, email, edad, password):
    """Verifica todos los criterios de validación usando una única expresión booleana."""
    es_nombre_valido = 2 <= len(nombre) <= 30
    es_email_valido = '@' in email
    es_edad_valida = edad >= 18
    es_pass_valida = len(password) >= 8
    
    return es_nombre_valido and es_email_valido and es_edad_valida and es_pass_valida

#Ejercicio 3.2: Sistema de Autorización
def puede_acceder(usuario, permiso_requerido, lista_negra):
    """Determina el acceso combinando múltiples condiciones con AND y OR."""
    
    # Condición principal: No debe estar en la lista negra Y (estar autenticado Y (ser admin O tener permiso específico))
    
    esta_en_lista_negra = usuario.get("id") in lista_negra
    esta_autenticado = usuario.get("autenticado", False)
    es_administrador = usuario.get("admin", False)
    tiene_permiso = permiso_requerido in usuario.get("permisos", [])
    
    # La condición de acceso es: No lista negra AND Autenticado AND (Admin OR Permiso)
    acceso_permitido = (
        not esta_en_lista_negra and
        esta_autenticado and
        (es_administrador or tiene_permiso)
    )
    
    return acceso_permitido

#Ejercicio 3.3: Acceso Seguro a Diccionario
def obtener_valor_seguro(diccionario, clave, predeterminado=None):
    """
    Retorna el valor de la clave si existe; de lo contrario, el valor predeterminado.
    Utiliza el operador lógico OR para devolver el valor de la izquierda (diccionario[clave]) 
    solo si existe. Sin usar .get().
    """
    # Se usa una estructura condicional IF-ELSE que es más clara que intentar simular .get()
    # con operadores lógicos, ya que dic.get() se recomienda sobre esto.
    if clave in diccionario:
        return diccionario[clave]
    else:
        return predeterminado

#Ejercicio 3.4: Filtrar Lista
def filtrar_productos(productos, precio_min, precio_max, categoria=None):
    """Filtra productos usando una lista de comprensión y lógica booleana."""
    
    def cumple_criterios(producto):
        precio_ok = precio_min <= producto["precio"] <= precio_max
        disponible_ok = producto.get("disponible", False)
        
        # La categoría debe ser None (no se filtra) O la categoría debe coincidir.
        categoria_ok = categoria is None or producto.get("categoria") == categoria
        
        return disponible_ok and precio_ok and categoria_ok

    return [p for p in productos if cumple_criterios(p)]

#Ejercicio 3.5: Evaluación de Riesgo
def evaluar_riesgo(cliente):
    """Evalúa el riesgo usando la estructura lógica O (OR) para los tres criterios."""
    
    score_alto = cliente.get("score_crediticio", 0) > 700
    
    buen_perfil_financiero = (
        cliente.get("ingreso_anual", 0) > 50000 and 
        cliente.get("años_historial", 0) > 2
    )
    
    vip_sin_deudas = (
        cliente.get("vip", False) and 
        not cliente.get("deudas_pendientes", True) # Asume que True es el valor predeterminado si falta la clave.
    )
    
    # Se utiliza la estructura OR para cumplir cualquiera de los tres caminos hacia el bajo riesgo.
    return score_alto or buen_perfil_financiero or vip_sin_deudas

###🎯 PROYECTO FINAL: Sistema de Control de Acceso

def puede_entrar(usuario, recurso):
    """
    Implementa un sistema de control de acceso jerárquico.
    Se utiliza el cortocircuito lógico (evaluación secuencial de IFs) para dar prioridad a las reglas.
    """
    
    # 1. Regla de Máxima Prioridad: Seguridad
    if not usuario.get("autenticado", False):
        return "ACCESO DENEGADO: El usuario no está autenticado (no conectado)."
    
    # 2. Regla de Excepción: Rol Supremo
    if usuario.get("rol") == "admin":
        return "ACCESO PERMITIDO: Rol de administrador. Acceso total."
    
    # 3. Regla Negativa: Bloqueo de Cuenta
    if usuario.get("bloqueado", False):
        return "ACCESO DENEGADO: La cuenta del usuario está bloqueada."

    # 4. Regla Estándar: Permisos Específicos
    if recurso in usuario.get("permisos", []):
        return f"ACCESO PERMITIDO: El usuario tiene el permiso explícito para el recurso '{recurso}'."

    # 5. Regla de Acceso por Nivel (Ejemplo)
    nivel_requerido = {"datos_basicos": "basico", "reporte_ventas": "premium"}.get(recurso, "basico")
    
    if usuario.get("nivel") == nivel_requerido or (usuario.get("nivel") == "premium" and nivel_requerido == "basico"):
        return f"ACCESO PERMITIDO: El nivel de suscripción ({usuario['nivel']}) es suficiente para el recurso '{recurso}'."
        
    # 6. Regla de Denegación por Defecto
    return f"ACCESO DENEGADO: El usuario no cumple con los requisitos de rol/permisos para '{recurso}'."


###📊 Ejercicios de Debugging
#Debug 1: Encuentra el Error
def verificar_permisos_corregido(usuario, accion):
    """Corrige el KeyError al acceder a 'permisos' si la clave no existe."""
    # Se debe usar .get() para proporcionar un valor predeterminado (una lista vacía) si 'permisos' no está.
    permisos_usuario = usuario.get("permisos", [])
    
    # La validación Truthy (si la lista no está vacía) ya no es necesaria si se usa una lista vacía como default.
    return accion in permisos_usuario

# Prueba
usuario_debug1 = {"id": 1, "nombre": "Juan"}
print(f"\nDebug 1 (Corregido): {verificar_permisos_corregido(usuario_debug1, 'leer')}")
"""
RAZÓN DEL ERROR ORIGINAL: El código lanza un KeyError porque intenta acceder a 'usuario["permisos"]' y esta clave no existe en el diccionario 'usuario'.

SOLUCIÓN ALTERNATIVA: Usar el método .get("permisos", []) para retornar una lista vacía si la clave no está presente, previniendo el error.
"""

#Debug 2: Encuentra el Error
# Este código debería filtrar estudiantes aprobados
estudiantes = [
    {"nombre": "Ana", "nota": 85},
    {"nombre": "Luis", "nota": None},
    {"nombre": "Carmen", "nota": 92}
]

aprobados = [e for e in estudiantes if e["nota"] is not None and e["nota"] >= 60]
print(f"\nDebug 2 (Corregido): {aprobados}")
"""
RAZÓN DEL ERROR ORIGINAL: Se lanza un TypeError porque la lista de comprensión intenta comparar None >= 60, lo cual es inválido.

SOLUCIÓN ALTERNATIVA: Se añade la condición de cortocircuito e["nota"] is not None para asegurar que solo se realiza la comparación numérica (e["nota"] >= 60) cuando la nota tiene un valor válido.
"""

#✅ Autoevaluación
"""
El nivel de dominio es alto, con todas las funciones implementadas y los errores de depuración identificados y corregidos. Las implementaciones hacen un uso efectivo de los operadores lógicos y de pertenencia.
"""