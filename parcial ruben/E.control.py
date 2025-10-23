#!/usr/bin/env python3
"""
EJERCICIOS RESUELTOS - ESTRUCTURAS DE CONTROL
Soluciones alternativas a ejercicios de bucles, iteración, y manejo de colecciones.
"""

import os
import sys
from itertools import product as iter_product # Usado en Ejercicio 6

# ===========================================================================
# UTILIDADES GENERALES
# ===========================================================================

def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')

def esperar_enter(mensaje="Presiona Enter para continuar..."):
    """Espera a que el usuario presione Enter."""
    input(f"\n{mensaje}")
    print("-" * 50) # Separador para claridad

# ===========================================================================
# EJERCICIOS RESUELTOS
# ===========================================================================

def ejercicio_1_corregido():
    """
    Problema: Corregir la modificación de una lista mientras se itera (filtrar impares).
    Solución Alternativa: Usar la función 'filter' con una expresión lambda.
    """
    print("\n--- 1. Corregir Iteración y Modificación (Método filter) ---")
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Lista original: {numeros}")

    # La función filter acepta una función (lambda) y un iterable.
    # La lambda devuelve True para impares (num % 2 != 0).
    # Se convierte el resultado de filter a lista.
    impares = list(filter(lambda num: num % 2 != 0, numeros))

    print(f"Resultado corregido (Solo impares): {impares}")
    print("\nReflexión: 'filter' genera una nueva lista sin modificar la original, evitando el error de concurrencia en la iteración.")

def ejercicio_2_corregido():
    """
    Problema: Generar una tabla de multiplicar con bucles anidados.
    """
    print("\n--- 2. Tabla de Multiplicar Anidada ---")
    
    # Bucle exterior: define la fila actual (de 1 a 10)
    for i in range(1, 11):
        # Bucle interior: calcula los productos (de 1 a 10)
        productos = []
        for j in range(1, 11):
            productos.append(i * j)
        
        # Formatear la línea completa de productos
        linea_formato = " | ".join(f"{p:3}" for p in productos) # Formato de 3 espacios
        print(f"Tabla del {i:2}: {linea_formato}")
    
    print("\nReflexión: Los bucles anidados son esenciales para procesar datos bidimensionales como una tabla o matriz.")

def ejercicio_3_corregido():
    """
    Problema: Corregir un bucle while infinito.
    Solución Alternativa: Usar un bucle 'while True' con una condición de 'break' clara.
    """
    print("\n--- 3. Corregir Bucle While Infinito (Con break) ---")
    print("Resultado esperado: Números del 1 al 5")
    
    contador = 1
    # Bucle 'infinito' que debe ser controlado internamente
    while True:
        print(f"Número procesado: {contador}")
        
        # Corrección: Actualizar la variable de control
        contador += 1
        
        # Condición de salida clara usando break
        if contador > 5:
            print("\nCondición de salida alcanzada (contador > 5). Terminando bucle.")
            break
    
    print("\nReflexión: En 'while True', es crucial asegurarse de que haya una lógica de 'break' que se alcance, además de actualizar la variable de control.")

def ejercicio_4_corregido():
    """
    Problema: Uso de break (salir) y continue (saltar) en una iteración.
    Solución Alternativa: Usar la estructura 'if-elif' para garantizar que solo una acción de control sea ejecutada.
    """
    print("\n--- 4. Uso de break y continue (Estructura if-elif) ---")
    numeros = [5, -2, 10, 8, -3, 0, 7, 9]
    print(f"Lista de entrada: {numeros}")
    
    for valor in numeros:
        if valor == 0:
            print(f"¡Valor {valor} encontrado! Usando 'break' para detener la ejecución.")
            # La condición más estricta (detener todo) va primero.
            break
            
        elif valor < 0:
            print(f"Valor negativo ({valor}) detectado. Usando 'continue' para saltar a la siguiente iteración.")
            # El uso de 'elif' garantiza que si se detecta un cero, no se evalúa esta condición.
            continue
            
        # Solo se ejecuta si el valor es positivo
        print(f"-> Procesando valor positivo: {valor}")
        
    print("\nReflexión: Usar 'elif' asegura que no se intenta imprimir un número después de un 'break' o 'continue'.")

def ejercicio_5_corregido():
    """
    Problema: Reescribir un bucle tradicional con una comprensión de lista.
    Solución Alternativa: Usar una Expresión Generadora convertida a lista.
    """
    print("\n--- 5. Convertir Bucle a Expresión Generadora ---")
    
    # Bucle tradicional (para referencia)
    cuadrados_pares_tradicional = []
    for num in range(1, 11):
        if num % 2 == 0:
            cuadrados_pares_tradicional.append(num ** 2)
    print(f"Resultado con bucle tradicional: {cuadrados_pares_tradicional}")
    
    # Tu solución con Expresión Generadora (usa paréntesis en lugar de corchetes)
    # y luego se materializa en una lista.
    generador_cuadrados = (num * num for num in range(1, 11) if num % 2 == 0)
    
    cuadrados_pares_generador = list(generador_cuadrados)
    
    print(f"Resultado con Expresión Generadora: {cuadrados_pares_generador}")
    
    print("\nReflexión: La expresión generadora es eficiente en memoria y puede convertirse fácilmente en una lista (o usarse directamente).")

def ejercicio_6_corregido():
    """
    Problema: Encontrar todas las combinaciones posibles de dos listas.
    Solución Alternativa: Usar itertools.product para la combinación más concisa.
    """
    print("\n--- 6. Combinaciones con itertools.product ---")
    colores = ["rojo", "azul", "verde"]
    tamaños = ["pequeño", "mediano", "grande"]
    
    print(f"Listas: Colores={colores}, Tamaños={tamaños}")

    # 1. Solución con Comprensión de Lista (para comparación)
    combinaciones_comprension = [(c, t) for c in colores for t in tamaños]
    print(f"\n1. Comprensión de Lista: {combinaciones_comprension}")

    # 2. Solución Pythonica avanzada: itertools.product (Cartesian Product)
    # Convierte el iterable generado por product a una lista.
    combinaciones_producto = list(iter_product(colores, tamaños))
    print(f"2. itertools.product: {combinaciones_producto}")
    
    print("\nReflexión: 'itertools.product' es la herramienta estándar en Python para calcular el producto cartesiano de manera eficiente.")

# ===========================================================================
# MENÚ PRINCIPAL
# ===========================================================================

MENU_OPS = {
    1: ejercicio_1_corregido,
    2: ejercicio_2_corregido,
    3: ejercicio_3_corregido,
    4: ejercicio_4_corregido,
    5: ejercicio_5_corregido,
    6: ejercicio_6_corregido,
}

def menu():
    """Muestra el menú y obtiene la selección del usuario."""
    print("\n" + "=" * 50)
    print("EJERCICIOS DE ESTRUCTURAS DE CONTROL RESUELTOS".center(50))
    print("=" * 50)
    
    print("\nSelecciona un ejercicio para ver la solución:")
    print("1. Corregir modificación de lista (Usando filter)")
    print("2. Tabla de multiplicar (Bucles anidados)")
    print("3. Corregir bucle while infinito (Con break)")
    print("4. Uso de break y continue (Estructura if-elif)")
    print("5. Convertir bucle a expresión generadora")
    print("6. Combinaciones de listas (Usando itertools.product)")
    print("0. Salir")
    
    try:
        opcion = int(input("\nIngresa el número del ejercicio (0-6): "))
        return opcion
    except ValueError:
        print("Entrada inválida. Ingresa un número del 0 al 6.")
        return -1

def main():
    """Función principal para ejecutar los ejercicios."""
    while True:
        opcion = menu()
        
        if opcion == 0:
            print("\n¡Hasta luego! Has revisado las soluciones alternativas.")
            break
        elif opcion in MENU_OPS:
            MENU_OPS[opcion]()
        else:
            print("Opción inválida. Intenta de nuevo.")
            
        esperar_enter()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n¡Programa terminado por el usuario!")
        sys.exit(0)