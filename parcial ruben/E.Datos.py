#!/usr/bin/env python3
"""
EJERCICIOS RESUELTOS: ESTRUCTURAS CONDICIONALES Y DE CONTROL (BUCLES)
Este script contiene las soluciones a una serie de ejercicios sobre if/elif/else, 
bucles for/while, y conceptos relacionados.
"""

import os
import sys

# ===========================================================================
# UTILIDADES GENERALES
# ===========================================================================

def limpiar_pantalla():
    """Limpia la pantalla de la terminal."""
    # Comando para limpiar la terminal (compatible con Windows y Linux/macOS)
    os.system('cls' if os.name == 'nt' else 'clear')

def esperar_enter(mensaje="Presiona Enter para continuar..."):
    """Espera a que el usuario presione Enter."""
    input(f"\n{mensaje}")
    print() # Añade una línea extra para mejor separación

# ===========================================================================
# --- EJERCICIOS DE ESTRUCTURAS DE CONTROL (BUCLES) ---
# ===========================================================================

def ejecutar_control_1_corregir_iteracion():
    """
    Solución 1: Corregir la modificación de una lista mientras se itera.
    """
    print("\n--- 1. Corregir iteración y modificación de lista ---")
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Lista original: {numeros}")

    # Solución: Usar una comprensión de lista para crear la nueva lista
    # de impares (filtrando y manteniendo solo los números que cumplen la condición).
    impares = [num for num in numeros if num % 2 != 0]
    print(f"Resultado corregido (Solo impares): {impares}")
    print("\nPrincipio: Evitar modificar la colección sobre la que se está iterando. La comprensión de lista crea una nueva colección de forma segura.")

def ejecutar_control_2_tabla_multiplicar():
    """
    Solución 2: Generar una tabla de multiplicar con bucles anidados.
    """
    print("\n--- 2. Tabla de multiplicar del 1 al 10 ---")
    
    # Bucle exterior para la base de la multiplicación (i)
    for i in range(1, 11):
        linea = ""
        # Bucle interior para el multiplicador (j)
        for j in range(1, 11):
            producto = i * j
            # Formatear la salida para la tabla: :4 asegura 4 espacios para alineación
            linea += f"{producto:4}" 
        print(f"Tabla del {i:2}: {linea}")

def ejecutar_control_3_bucle_infinito():
    """
    Solución 3: Corregir un bucle while infinito.
    """
    print("\n--- 3. Corregir bucle while infinito ---")
    print("Resultado esperado: Números del 1 al 5")
    
    contador = 1
    while contador <= 5:
        print(f"Número: {contador}")
        # Corrección: Incrementar la variable de control (el paso de progresión)
        contador += 1
    
    print("\nCorrección: Se añadió 'contador += 1' para asegurar la condición de salida del bucle.")

def ejecutar_control_4_break_continue():
    """
    Solución 4: Uso de break y continue.
    - break: Termina el bucle inmediatamente.
    - continue: Salta a la siguiente iteración del bucle.
    """
    print("\n--- 4. Uso de break y continue ---")
    numeros = [5, -2, 10, 8, -3, 0, 7, 9]
    print(f"Lista a procesar: {numeros}")
    
    for num in numeros:
        if num == 0:
            print(f"¡Cero encontrado ({num})! Deteniendo el proceso (usando break).")
            break
            
        if num < 0:
            print(f"Saltando número negativo: {num} (usando continue).")
            continue
            
        print(f"Procesando número positivo: {num} (Duplicado: {num * 2})")

def ejecutar_control_5_comprension_lista():
    """
    Solución 5: Reescribir un bucle tradicional con una comprensión de lista.
    """
    print("\n--- 5. Convertir bucle a comprensión de lista ---")
    
    # Bucle tradicional
    cuadrados_pares_tradicional = []
    for numero in range(1, 11):
        if numero % 2 == 0:
            cuadrados_pares_tradicional.append(numero ** 2)
    print(f"1. Bucle tradicional: {cuadrados_pares_tradicional}")
    
    # Solución con comprensión de lista (más concisa y "pythónica")
    # [expresión for elemento in iterable if condición]
    cuadrados_pares_comprension = [numero ** 2 for numero in range(1, 11) if numero % 2 == 0]
    print(f"2. Comprensión de lista: {cuadrados_pares_comprension}")

def ejecutar_control_6_combinaciones():
    """
    Solución 6: Combinaciones con bucles anidados y comprensión de listas.
    """
    print("\n--- 6. Combinaciones con bucles anidados y comprensión ---")
    colores = ["rojo", "azul", "verde"]
    tamaños = ["pequeño", "mediano", "grande"]
    
    # Solución con comprensión de listas
    # La comprensión se lee en el mismo orden que los bucles anidados
    combinaciones_comprension = [(color, tamaño) for color in colores for tamaño in tamaños]
    print(f"Combinaciones generadas: {combinaciones_comprension}")
    print("\nPrincipio: La comprensión de lista es una forma concisa de realizar el producto cartesiano de dos iterables.")

# ===========================================================================
# --- EJERCICIOS DE ESTRUCTURAS CONDICIONALES ---
# ===========================================================================

def ejecutar_condicional_1_evaluar_numero():
    """
    Solución 1: Evaluar si un número es positivo, negativo o cero.
    """
    print("\n--- 7. Evaluar Positivo, Negativo o Cero ---")
    try:
        numero = int(input("Introduce un número entero: "))
    except ValueError:
        print("Entrada inválida. Debe ser un número entero.")
        return

    # Se usa la estructura if-elif-else para cubrir las tres posibilidades mutuamente excluyentes
    if numero > 0:
        print(f"El número {numero} es Positivo.")
    elif numero < 0:
        print(f"El número {numero} es Negativo.")
    else: # Si no es mayor que 0 ni menor que 0, por defecto es 0
        print(f"El número {numero} es Cero.")

def ejecutar_condicional_2_corregir_sintaxis():
    """
    Solución 2: Corregir errores de sintaxis en condiciones.
    """
    print("\n--- 8. Corregir errores de sintaxis ---")
    try:
        edad = int(input("Introduce tu edad: "))
    except ValueError:
        print("Entrada inválida. Debe ser un número entero.")
        return
    
    # Errores originales: 'if edad = 18:' (asignación) y 'elif edad < 18' (falta ':')
    
    if edad == 18: # Corrección 1: usar '==' para comparación de igualdad
        print("Tienes exactamente 18 años")
    elif edad < 18: # Corrección 2: añadir ':' al final del elif
        print("Eres menor de edad")
    else:
        print("Eres mayor de edad")

def ejecutar_condicional_3_simplificar_anidados():
    """
    Solución 3: Simplificar condicionales anidados con operadores lógicos (and, or).
    """
    print("\n--- 9. Simplificar condicionales anidados ---")
    llueve = input("¿Está lloviendo? (s/n): ").lower() == "s"
    frio = input("¿Hace frío? (s/n): ").lower() == "s"
    
    print("\nVersión simplificada:")
    if llueve and frio:
        print("Lleva paraguas y abrigo")
    elif llueve: # El `elif` automáticamente implica que la condición anterior (frio) es Falsa
        print("Lleva paraguas")
    elif frio: # Implica que NO llueve
        print("Lleva abrigo")
    else: # Implica que Ni llueve Ni hace frío
        print("Disfruta el día")

def ejecutar_condicional_4_corregir_orden():
    """
    Solución 4: Corregir el orden de las condiciones.
    Principio: Siempre evaluar de la condición más estricta/específica a la más general.
    """
    print("\n--- 10. Corregir orden de condiciones ---")
    try:
        temperatura = float(input("Introduce la temperatura actual: "))
    except ValueError:
        print("Entrada inválida. Debe ser un número.")
        return

    # La condición más alta ( > 40) debe ir primero, seguida de las demás en orden descendente.
    if temperatura > 40:
        print("Nivel: Peligro extremo (Temperatura > 40°C)")
    elif temperatura > 30: # Esto significa: T > 30 Y T <= 40
        print("Nivel: Alerta alta (30°C < T <= 40°C)")
    elif temperatura > 25: # Esto significa: T > 25 Y T <= 30
        print("Nivel: Precaución (25°C < T <= 30°C)")
    else: # Esto significa: T <= 25
        print("Nivel: Normal (T <= 25°C)")

def ejecutar_condicional_5_operador_ternario():
    """
    Solución 5: Simplificar if-else con el operador ternario.
    """
    print("\n--- 11. Usar operador ternario ---")
    try:
        puntuacion = int(input("Introduce tu puntuación (0-100): "))
    except ValueError:
        print("Entrada inválida. Debe ser un número entero.")
        return
    
    # Solución con operador ternario (condicional inline)
    # Sintaxis: [valor_si_verdadero] if [condición] else [valor_si_falso]
    resultado = "Aprobado" if puntuacion >= 60 else "Suspenso"
    print(f"Tu puntuación es {puntuacion}. Resultado (Ternario): {resultado}")

def ejecutar_condicional_6_año_bisiesto():
    """
    Solución 6: Determinar si un año es bisiesto.
    Regla: Divisible por 4 Y (No divisible por 100 O divisible por 400).
    """
    print("\n--- 12. Determinar si un año es bisiesto ---")
    try:
        año = int(input("Introduce un año: "))
    except ValueError:
        print("Entrada inválida. Debe ser un número entero.")
        return
    
    def es_bisiesto(año):
        # Implementación de la regla con operadores lógicos anidados
        return (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0)
    
    if es_bisiesto(año):
        print(f"El año {año} es bisiesto")
    else:
        print(f"El año {año} no es bisiesto")

# ===========================================================================
# MENÚ PRINCIPAL Y ESTRUCTURA DE EJECUCIÓN
# ===========================================================================

# Mapeo de opciones a funciones
MENU_OPS = {
    1: ("Control", ejecutar_control_1_corregir_iteracion),
    2: ("Control", ejecutar_control_2_tabla_multiplicar),
    3: ("Control", ejecutar_control_3_bucle_infinito),
    4: ("Control", ejecutar_control_4_break_continue),
    5: ("Control", ejecutar_control_5_comprension_lista),
    6: ("Control", ejecutar_control_6_combinaciones),
    7: ("Condicional", ejecutar_condicional_1_evaluar_numero),
    8: ("Condicional", ejecutar_condicional_2_corregir_sintaxis),
    9: ("Condicional", ejecutar_condicional_3_simplificar_anidados),
    10: ("Condicional", ejecutar_condicional_4_corregir_orden),
    11: ("Condicional", ejecutar_condicional_5_operador_ternario),
    12: ("Condicional", ejecutar_condicional_6_año_bisiesto),
}

def mostrar_menu():
    """Muestra el menú y obtiene la selección del usuario."""
    limpiar_pantalla()
    print("=" * 60)
    print("EJERCICIOS RESUELTOS - ESTRUCTURAS DE CONTROL Y CONDICIONALES".center(60))
    print("=" * 60)
    
    print("\n--- ESTRUCTURAS DE CONTROL (BUCLES) ---")
    print("1. Corregir iteración y modificación de lista (Comprensión)")
    print("2. Tabla de multiplicar con bucles anidados")
    print("3. Corregir bucle while infinito")
    print("4. Uso de break y continue")
    print("5. Convertir bucle a comprensión de lista")
    print("6. Combinaciones con bucles anidados")
    
    print("\n--- ESTRUCTURAS CONDICIONALES ---")
    print("7. Evaluar positivo, negativo o cero (if/elif/else)")
    print("8. Corregir errores de sintaxis en condiciones (== y :)")
    print("9. Simplificar condicionales anidados (and/or)")
    print("10. Corregir orden de condiciones (De más estricta a menos)")
    print("11. Usar operador ternario (Simplificación if-else)")
    print("12. Determinar si un año es bisiesto (Regla compleja)")

    print("\n0. Salir")
    
    try:
        opcion = int(input("\nIngresa el número del ejercicio (0-12): "))
        return opcion
    except ValueError:
        print("Entrada inválida. Ingresa un número del 0 al 12.")
        return -1

def main():
    """Función principal para ejecutar los ejercicios."""
    while True:
        opcion = mostrar_menu()
        
        if opcion == 0:
            print("\n¡Hasta luego! Has practicado con éxito las estructuras de control y condicionales.")
            break
        elif opcion in MENU_OPS:
            _, func = MENU_OPS[opcion]
            print(f"\nEJECUTANDO EJERCICIO {opcion}...")
            func()
            esperar_enter()
        else:
            print("Opción inválida. Intenta de nuevo.")
            esperar_enter()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n¡Programa terminado por el usuario!")
        sys.exit(0)