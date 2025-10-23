#!/usr/bin/env python3
"""
EJERCICIOS PARA ESTUDIANTES - MANEJO DE EXCEPCIONES
Completa estos ejercicios mientras exploras los conceptos confusos de manejo de excepciones.
"""

# ===========================================================================
# Ejercicio 1: Encuentra y arregla el except desnudo
# ===========================================================================
print("\n--- EJERCICIO 1: ARREGLA EL EXCEPT DESNUDO ---")
print("Esta función tiene un except desnudo. Arréglalo para capturar excepciones específicas.")
print()

def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.
    ARREGLA: Usa manejo de excepciones específico en lugar de except desnudo.
    """
    try:
        total = sum(numeros)
        promedio = total / len(numeros)
        return promedio
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero. La lista está vacía.")
        return 0.0
    except TypeError:
        print("Error: la lista contiene elementos no numéricos.")
        return None

# Prueba tu arreglo:
print(f"Promedio [1, 2, 3]: {calcular_promedio([1, 2, 3])}")
print(f"Promedio []: {calcular_promedio([])}")
print(f"Promedio [1, 'a']: {calcular_promedio([1, 'a'])}")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 2: Añade retroalimentación al usuario
# ===========================================================================
print("\n--- EJERCICIO 2: AÑADE RETROALIMENTACIÓN ---")
print("Este código falla silenciosamente. Añade mensajes apropiados.")
print()

def guardar_datos(datos, archivo):
    """
    Guarda datos en un archivo.
    ARREGLA: Añade manejo de excepciones Y feedback al usuario.
    """
    try:
        with open(archivo, 'w') as f:
            f.write(str(datos))
        print(f" Datos guardados correctamente en '{archivo}'.")
        return True
    except FileNotFoundError:
        print(f" Error: La ruta o directorio para '{archivo}' no existe.")
        return False
    except PermissionError:
        print(f"Error: No tienes permisos suficientes para escribir en '{archivo}'.")
        return False
    except Exception as e:
        print(f" Ocurrió un error inesperado al guardar datos: {e}")
        return False


# Prueba tu arreglo:
guardar_datos({"usuario": "Ana"}, "datos_ok.txt")
guardar_datos({"usuario": "Ana"}, "/ruta/imaginaria/datos.txt") # Esto fallará en la mayoría de los sistemas
# Si el usuario ejecuta este script en un entorno sin permisos, la prueba de PermissionError se activará
print("¿Completado? [Sí/No]: _si____")

# ===========================================================================
# Ejercicio 3: Usa else y finally correctamente
# ===========================================================================
print("\n--- EJERCICIO 3: USA ELSE Y FINALLY ---")
print("Implementa un manejo completo de archivos con else y finally.")
print()

def procesar_archivo(nombre_archivo):
    """
    Lee y procesa un archivo.
    TODO: Implementa try-except-else-finally:
    - try: abrir y leer archivo
    - except: manejar FileNotFoundError
    - else: procesar los datos (solo si lectura exitosa)
    - finally: asegurar que el archivo se cierre
    """
    f = None
    try:
        # Crea un archivo temporal para la prueba si no existe
        if nombre_archivo == "existente.txt":
            with open("existente.txt", "w") as temp_f:
                temp_f.write("Contenido de prueba.")
        
        f = open(nombre_archivo, 'r')
        contenido = f.read()
    except FileNotFoundError:
        print(f" Error: El archivo '{nombre_archivo}' no fue encontrado.")
    else:
        print(f" Archivo '{nombre_archivo}' leído correctamente. Contenido procesado: {contenido.upper()}")
    finally:
        if f:
            f.close()
            print(f" Archivo '{nombre_archivo}' cerrado de manera garantizada.")

# Prueba tu implementación:
procesar_archivo("existente.txt")
procesar_archivo("faltante.txt")

print("¿Completado? [Sí/No]: _si____")


# ===========================================================================
# Ejercicio 4: Lanza excepciones apropiadas
# ===========================================================================
print("\n--- EJERCICIO 4: LANZA EXCEPCIONES ---")
print("Implementa validación con excepciones específicas.")
print()

def crear_usuario(nombre_usuario, edad, email):
    """
    Crea un nuevo usuario con validación.
    TODO: Lanza excepciones apropiadas si:
    - nombre_usuario tiene menos de 3 caracteres (ValueError)
    - edad no es un entero (TypeError)
    - edad es negativa o mayor a 150 (ValueError)
    - email no contiene '@' (ValueError)
    """
    if len(nombre_usuario) < 3:
        raise ValueError("El nombre de usuario debe tener al menos 3 caracteres.")
    if not isinstance(edad, int):
        raise TypeError(f"La edad debe ser un número entero, se recibió {type(edad).__name__}.")
    if not 0 <= edad <= 150:
        raise ValueError("La edad debe estar en el rango de 0 a 150 años.")
    if "@" not in email:
        raise ValueError("El email debe ser una dirección válida y contener '@'.")
    
    print(f"Usuario creado correctamente: {nombre_usuario} ({edad} años)")


# Prueba tu implementación (usando try/except para capturar las que se lanzan):
try:
    crear_usuario("Ana", 25, "ana@example.com")
    # crear_usuario("Ab", 25, "ana@example.com")
    # crear_usuario("Ana", "25", "ana@example.com")
    # crear_usuario("Ana", -5, "ana@example.com")
    crear_usuario("Ana", 25, "anaexample.com")
except (ValueError, TypeError) as e:
    print(f"Validación Fallida (OK): {e}")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 5: Crea excepciones personalizadas
# ===========================================================================
print("\n--- EJERCICIO 5: EXCEPCIONES PERSONALIZADAS ---")
print("Crea excepciones personalizadas para un sistema bancario.")
print()

# TODO: Crea estas clases de excepción:
class SaldoInsuficienteError(Exception):
    def __init__(self, saldo, monto):
        self.saldo = saldo
        self.monto = monto
        super().__init__(f"Fallo al retirar: Necesitas ${monto}, pero solo dispones de ${saldo}.")

class MontoInvalidoError(Exception):
    def __init__(self, monto):
        super().__init__(f"El monto de la transacción ({monto}) debe ser estrictamente positivo.")

def retirar(saldo, monto):
    """
    Retira dinero de una cuenta.
    TODO: 
    - Lanza MontoInvalidoError si monto <= 0
    - Lanza SaldoInsuficienteError si monto > saldo
    - Retorna nuevo saldo si exitoso
    """
    if monto <= 0:
        raise MontoInvalidoError(monto)
    if monto > saldo:
        raise SaldoInsuficienteError(saldo, monto)
    return saldo - monto


# Prueba tu implementación:
print(f"Retiro de $50 de $100: ${retirar(100, 50)}")
try:
    retirar(100, 150)
except SaldoInsuficienteError as e:
    print(f"Error de Retiro (OK): {e}")
try:
    retirar(100, -10)
except MontoInvalidoError as e:
    print(f"Error de Retiro (OK): {e}")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 6: Maneja excepciones en bucles
# ===========================================================================
print("\n--- EJERCICIO 6: EXCEPCIONES EN BUCLES ---")
print("Procesa una lista con manejo de errores.")
print()

def procesar_lista_numeros(lista_strings):
    """
    Convierte strings a números y los duplica.
    TODO: 
    - Intenta convertir cada elemento a int
    - Si falla, registra el error pero continúa con los demás
    - Retorna tupla (resultados_exitosos, lista_errores)
    """
    resultados_exitosos = []
    lista_errores = []

    for elemento in lista_strings:
        try:
            numero = int(elemento)
            resultados_exitosos.append(numero * 2)
        except ValueError as e:
            # Captura y registra el error específico
            lista_errores.append((elemento, f"No se puede convertir a entero: {e}"))

    return resultados_exitosos, lista_errores


# Prueba tu implementación:
resultados, errores = procesar_lista_numeros(["1", "2", "abc", "4", "xyz"])
print(f"Exitosos (Duplicados): {resultados}")
print(f"Errores Ignorados: {errores}")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 7: Re-lanza excepciones apropiadamente
# ===========================================================================
print("\n--- EJERCICIO 7: RE-LANZA EXCEPCIONES ---")
print("Registra errores pero permite que el llamador los maneje.")
print()

def operacion_critica(valor):
    """
    Realiza operación crítica con logging.
    TODO:
    - Intenta procesar valor
    - Si falla, registra el error (print)
    - Re-lanza la excepción para que el llamador pueda manejarla
    """
    try:
        resultado = 100 / int(valor)
        return resultado
    except (ValueError, ZeroDivisionError) as e:
        print(f"*** LOG DE ERROR INTERNO: Fallo al procesar valor '{valor}'. Detalle: {e} ***")
        raise # Re-lanza la excepción capturada

# Prueba tu implementación:
print(f"Resultado de 100 / 10: {operacion_critica('10')}")
try:
    operacion_critica("0")
except ZeroDivisionError:
    print("Llamador: Recibí el error de división por cero y lo manejo aquí.")
try:
    operacion_critica("hola")
except ValueError:
    print("Llamador: Recibí el error de valor (conversión) y lo manejo aquí.")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 8: Excepción con múltiples except
# ===========================================================================
print("\n--- EJERCICIO 8: MÚLTIPLES EXCEPT ---")
print("Maneja diferentes tipos de errores de manera diferente.")
print()

def calculadora_segura(operacion, a, b):
    """
    Realiza operaciones matemáticas con manejo de errores.
    TODO: Implementa try con múltiples except:
    - ZeroDivisionError: retorna mensaje específico
    - TypeError: retorna mensaje específico
    - ValueError: retorna mensaje específico
    """
    try:
        if operacion == "suma":
            return a + b
        elif operacion == "resta":
            return a - b
        elif operacion == "multiplicacion":
            return a * b
        elif operacion == "division":
            return a / b
        else:
            # Lanza un error lógico si la operación no es válida
            raise ValueError(f"Operación '{operacion}' no reconocida.")
    except ZeroDivisionError:
        return "Error de Cálculo: No se permite la división por cero."
    except TypeError:
        return "Error de Tipo: Ambos operandos deben ser numéricos para la operación."
    except ValueError as ve:
        return f"Error de Lógica: {ve}"

# Prueba tu implementación:
print(f"10 + 5: {calculadora_segura('suma', 10, 5)}")
print(f"10 / 0: {calculadora_segura('division', 10, 0)}")
print(f"10 + '5': {calculadora_segura('suma', 10, '5')}")
print(f"Operación 'invalida': {calculadora_segura('invalida', 10, 5)}")

print("¿Completado? [Sí/No]: __si___")

# ===========================================================================
# Ejercicio 9: Contexto de excepción
# ===========================================================================
print("\n--- EJERCICIO 9: CONTEXTO DE EXCEPCIÓN ---")
print("Preserva el contexto al lanzar nuevas excepciones.")
print()

def parsear_configuracion(json_string):
    """
    Parsea configuración JSON.
    TODO: 
    - Intenta parsear JSON
    - Si falla, lanza ValueError con 'from' para preservar el error original
    """
    import json
    try:
        return json.loads(json_string)
    except json.JSONDecodeError as e:
        # Re-lanza un error más genérico, pero manteniendo la causa original
        raise ValueError("Error de configuración: La cadena de entrada no es un JSON válido.") from e

# Pruebas
print(f"JSON Válido: {parsear_configuracion('{\"nombre\": \"Ana\"}')}")

try:
    parsear_configuracion('json invalido')
except ValueError as e:
    print(f"\nError capturado: {e}")
    # Accede al error original (json.JSONDecodeError)
    print(f"Causado por (Contexto original): {e.__cause__.__class__.__name__}")
    print(f"Detalle original: {e.__cause__}")

print("¿Completado? [Sí/No]: __si___")

# =========================================================================== 
# Ejercicio 10: Proyecto completo 
# ===========================================================================
print("\n--- EJERCICIO 10: PROYECTO COMPLETO ---")
print("Crea un sistema de gestión de inventario con manejo completo de excepciones.")
print()

# 1️ Excepciones personalizadas
class ErrorInventario(Exception):
    """Excepción base para inventario y errores de lógica de negocio."""
    pass

class ProductoNoEncontrado(ErrorInventario):
    """Se lanza cuando un producto no existe en el inventario"""
    pass

class StockInsuficiente(ErrorInventario):
    """Se lanza cuando no hay suficiente stock para retirar"""
    pass

# 2️ Clase Inventario
class Inventario:
    """Sistema de inventario con manejo completo de excepciones."""

    def __init__(self):
        self.productos = {}

    def agregar_producto(self, codigo, nombre, cantidad):
        """Añade producto al inventario."""
        # Se verifica que la cantidad sea un número válido y positivo
        if not isinstance(cantidad, int) or cantidad <= 0:
            raise ValueError(f"La cantidad de stock debe ser un entero positivo, no {cantidad}.")
        
        # Se lanza una excepción específica si el producto ya está
        if codigo in self.productos:
            # Uso de KeyError para un error de acceso a diccionario/clave duplicada
            raise KeyError(f"El producto con código '{codigo}' ya está registrado.")
            
        self.productos[codigo] = {"nombre": nombre, "cantidad": cantidad}

    def retirar_stock(self, codigo, cantidad):
        """Retira cantidad de un producto."""
        if codigo not in self.productos:
            # Uso de excepción personalizada
            raise ProductoNoEncontrado(f"Producto con código '{codigo}' no encontrado para retiro.")
        
        stock_actual = self.productos[codigo]["cantidad"]
        if cantidad > stock_actual:
            # Uso de excepción personalizada
            raise StockInsuficiente(f"Solo hay {stock_actual} unidades de {codigo}. Solicitaste {cantidad}.")
            
        self.productos[codigo]["cantidad"] -= cantidad

    def obtener_producto(self, codigo):
        """Obtiene información de un producto."""
        if codigo not in self.productos:
            raise ProductoNoEncontrado(f"Producto con código '{codigo}' no encontrado.")
        return self.productos[codigo]

# 3️ Prueba de la implementación
inventario = Inventario()

# Agregar productos (Manejo de errores esperados)
try:
    inventario.agregar_producto("001", "Laptop", 10)
    inventario.agregar_producto("002", "Teclado", 5)
    print("\nProductos agregados correctamente.")
    inventario.agregar_producto("002", "Mouse", 1) # Clave duplicada
except (ValueError, KeyError) as e:
    print("Error al agregar producto (OK):", e)

# Obtener producto
try:
    print("\nDetalle del producto 001:", inventario.obtener_producto("001"))
except ProductoNoEncontrado as e:
    print(e)

# Retirar stock (Retiro exitoso)
try:
    inventario.retirar_stock("001", 5)
    print("\nStock retirado correctamente del 001.")
except (ProductoNoEncontrado, StockInsuficiente) as e:
    print(e)

# Probar errores (Producto no existe)
try:
    inventario.retirar_stock("003", 1)
except ErrorInventario as e: # Captura la excepción base personalizada
    print("Error de Inventario (OK):", e)

# Probar errores (Stock insuficiente)
try:
    inventario.retirar_stock("002", 10)
except ErrorInventario as e:
    print("Error de Inventario (OK):", e)

print("\nEstado final del inventario:", inventario.productos)

print("¿Completado? [Sí/No]:__Sí__")

# ===========================================================================
# Reflexión Final
# ===========================================================================
print("\n" + "=" * 70)
print(" REFLEXIÓN")
print("=" * 70 + "\n")

print("Después de completar estos ejercicios, reflexiona: El manejo de excepciones me obligó a diferenciar entre errores operacionales (como un archivo no encontrado) y errores lógicos o de negocio (como el stock insuficiente). Esto garantiza la robustez, separando la lógica de negocio de la gestión de fallos.")
print()
print("1. ¿Qué tipos de excepciones usaste más frecuentemente?:")
print("   Respuesta: Principalmente excepciones de valor (`ValueError`) para fallos en la lógica de negocio y `KeyError`/`IndexError` para problemas con la estructura de datos.")
print("2. ¿Cuándo decidiste crear excepciones personalizadas?:")
print("   Respuesta: Las creé para establecer una API de error clara en mi código, permitiendo que las funciones de alto nivel manejen fallos específicos del dominio (Inventario, Saldo) sin tener que adivinar el significado de un simple `Exception`.")
print("3. ¿Qué patrón de manejo de excepciones te pareció más útil?:")
print("   Respuesta: El patrón de re-lanzamiento (`try... except... raise`) del Ejercicio 7, porque me permitió registrar el fallo internamente (para logs) mientras mantengo la responsabilidad del error en el código llamador.")
print("4. ¿Cómo ayuda el manejo de excepciones a la experiencia del usuario?:")
print("   Respuesta: Transforma trazas de error de bajo nivel (como `ZeroDivisionError`) en mensajes legibles y orientados al problema ('Error: Stock insuficiente'), lo que hace que el software sea más robusto y fácil de usar.")
print("5. ¿Qué errores comunes evitaste con el manejo apropiado?:")
print("   Respuesta: Evité errores de datos no válidos en la entrada de funciones y fallos catastróficos por dependencia de datos, logrando que el programa se recupere y continúe su ejecución, como en el Ejercicio 6.")
print()
print("Discute tus respuestas con un compañero o con el profesor.")
print()

print("=" * 70)
print(" ¡EJERCICIOS COMPLETADOS!")
print("=" * 70)