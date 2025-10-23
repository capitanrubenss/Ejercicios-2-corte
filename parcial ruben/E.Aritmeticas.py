"""
EXPRESIONES ARITMÉTICAS CONFUSAS - Actividad 1
Este código demuestra errores comunes y confusión con expresiones aritméticas.
Los estudiantes deben identificar los problemas y entender la precedencia de operadores.
"""

print("=" * 60)
print("EXPRESIONES ARITMÉTICAS - Errores Comunes")
print("=" * 60)
print()

# Problema 1: No entender la precedencia de operadores
print("Problema 1: Confusión con Precedencia de Operadores")
print("-" * 40)

result1 = 5 + 3 * 2
print(f"5 + 3 * 2 = {result1}")
print("¿Es (5 + 3) * 2 = 16?")
print("¿O es 5 + (3 * 2) = 11?")
"""
SOLUCIÓN: 11. La multiplicación tiene mayor precedencia (jerarquía) que la suma, así que se calcula primero 3 * 2 = 6, y luego 5 + 6 = 11.
"""
print()

# Otro ejemplo confuso
result2 = 10 - 2 + 3
print(f"10 - 2 + 3 = {result2}")
print("¿Es 10 - (2 + 3) = 5?")
print("¿O es (10 - 2) + 3 = 11?")
"""
SOLUCIÓN: 11. La suma y la resta tienen la misma precedencia; se evalúan de izquierda a derecha: 10 - 2 = 8, y luego 8 + 3 = 11.
"""
print()

# Problema 2: Confusión con división
print("Problema 2: Tipos de División")
print("-" * 40)

result3 = 7 / 2
result4 = 7 // 2
result5 = 7 % 2

print(f"7 / 2 = {result3}    (División estándar: float)")
print(f"7 // 2 = {result4}   (División entera: trunca los decimales)")
print(f"7 % 2 = {result5}    (Operador Módulo: devuelve el residuo)")
"""
EXPLICACIÓN:
- /: Devuelve el cociente exacto (3.5, un float).
- //: Devuelve la parte entera del cociente (3, un int).
- %: Devuelve el residuo de la división (1).
"""
print()

# Problema 3: Confusión con operador de potencia
print("Problema 3: Operador de Potencia")
print("-" * 40)

result6 = 2 ** 3
result7 = 2 * 3
result8 = 2 ^ 3

print(f"2 ** 3 = {result6}  (Potencia: 2³) -> ** es el operador correcto.")
print(f"2 * 3 = {result7}    (Multiplicación)")
print(f"2 ^ 3 = {result8}    (Bitwise XOR)")
print("¡Advertencia: ^ NO es potencia en Python!")
"""
EXPLICACIÓN: En Python, ** es el operador de potencia. ^ es un operador de manipulación de bits (XOR).
"""
print()

# Problema 4: Expresión compleja sin paréntesis
print("Problema 4: Expresión Compleja")
print("-" * 40)

result9 = 2 + 3 * 4 - 5 / 2
print(f"2 + 3 * 4 - 5 / 2 = {result9}")
print("¿Cómo se evalúa esto?")
"""
SOLUCIÓN: 11.5.
ORDEN: 1. Multiplicación (3 * 4 = 12) y División (5 / 2 = 2.5). 2. Suma y Resta de izquierda a derecha (2 + 12 - 2.5 = 11.5).
"""
print()

# Problema 5: Confusión con mezcla de tipos
print("Problema 5: Mezcla de Tipos")
print("-" * 40)

result10 = 5 + 3.0
result11 = 10 / 2
result12 = 10 // 2

print(f"5 + 3.0 = {result10}  (tipo: {type(result10).__name__})")
print(f"10 / 2 = {result11}    (tipo: {type(result11).__name__})")
print(f"10 // 2 = {result12}  (tipo: {type(result12).__name__})")
"""
EXPLICACIÓN:
- 5 + 3.0 -> float (8.0): El resultado es float si un operando es float.
- 10 / 2 -> float (5.0): El operador / siempre devuelve un float.
- 10 // 2 -> int (5): El operador // siempre devuelve un int (división entera).
"""
print()

# Problema 6: Números negativos y operadores
print("Problema 6: Números Negativos")
print("-" * 40)

result13 = -5 + 3
result14 = 5 + -3
result15 = 5 - -3
result16 = -5 * -3

print(f"-5 + 3 = {result13}")
print(f"5 + -3 = {result14}")
print(f"5 - -3 = {result15}  (¿Por qué es 8?)")
print(f"-5 * -3 = {result16}")
"""
EXPLICACIÓN:
- 5 - -3 es igual a 5 + 3 = 8 (Restar un negativo es sumar).
- -5 * -3 es igual a 15 (Negativo por negativo da positivo).
"""
print()

# Problema 7: Los paréntesis hacen la diferencia
print("Problema 7: Impacto de Paréntesis")
print("-" * 40)

result17 = 2 + 3 * 4
result18 = (2 + 3) * 4

print(f"2 + 3 * 4 = {result17}")
print(f"(2 + 3) * 4 = {result18}")
print("¡Mismos números, resultados diferentes!")
"""
EXPLICACIÓN: Los paréntesis fuerzan la operación interna a evaluarse primero.
- result17: 2 + (3 * 4) = 14.
- result18: (2 + 3) * 4 = 20.
"""
print()

# Problema 8: Múltiples Divisiones
print("Problema 8: Múltiples Divisiones")
print("-" * 40)

result20 = 20 / 4 / 2
result21 = 20 / (4 / 2)

print(f"20 / 4 / 2 = {result20}")
print(f"20 / (4 / 2) = {result21}")
print("¿De qué manera se evalúa?")
"""
EXPLICACIÓN:
- 20 / 4 / 2 = 2.5: Se evalúa de izquierda a derecha (20 / 4 = 5, luego 5 / 2 = 2.5).
- 20 / (4 / 2) = 10.0: Los paréntesis obligan a dividir 4 / 2 = 2 primero, luego 20 / 2 = 10.
"""
print()

# Problema 9: Confusión con operador módulo
print("Problema 9: Operador Módulo")
print("-" * 40)

result23 = 17 % 5
result24 = 17 / 5
result25 = 17 // 5

print(f"17 % 5 = {result23}    (El residuo es 2)")
print(f"17 / 5 = {result24}")
print(f"17 // 5 = {result25}")
"""
RELACIÓN: El módulo (17 % 5 = 2) es lo que sobra después de que la división entera (17 // 5 = 3) se ha realizado.
"""
print()

# Problema 10: Cálculo del mundo real que sale mal
print("Problema 10: Ejemplo del Mundo Real")
print("-" * 40)

wrong_tax = 100 + 50 * 0.15
correct_tax = (100 + 50) * 0.15

print("Calculando impuesto del 15% sobre $150:")
print(f"100 + 50 * 0.15 = ${wrong_tax}")
print(f"(100 + 50) * 0.15 = ${correct_tax}")
print("¿Cuál es correcto?")
"""
SOLUCIÓN: $22.5 (correct_tax).
RAZÓN: El impuesto debe aplicarse a la suma total (150). La precedencia sin paréntesis aplica el impuesto solo a 50 (50 * 0.15 = 7.5), sumando 100 después, lo que es incorrecto (107.5).
"""
print()

# Problema 11: Conversión de temperatura
print("Problema 11: Conversión de Temperatura")
print("-" * 40)

celsius = 25
# Fórmula F = C * 9/5 + 32
correct_fahrenheit = (celsius * 9 / 5) + 32

print(f"25°C a Fahrenheit:")
print(f"(celsius * 9 / 5) + 32 = {correct_fahrenheit}")
"""
SOLUCIÓN: 77.0. La multiplicación y división deben completarse antes de sumar 32. Los paréntesis aseguran esto, aunque la precedencia estándar ya lo haría correctamente.
"""
print()

# Problema 12: Cálculo de promedio
print("Problema 12: Cálculo de Promedio")
print("-" * 40)

a, b, c = 10, 20, 30
wrong_average = a + b + c / 3
correct_average = (a + b + c) / 3

print(f"Promedio de 10, 20, 30:")
print(f"a + b + c / 3 = {wrong_average}")
print(f"(a + b + c) / 3 = {correct_average}")
print("¿Por qué son diferentes?")
"""
SOLUCIÓN: 20.0 (correct_average).
RAZÓN: Sin paréntesis, la división tiene prioridad, así que solo se divide c / 3 (30 / 3 = 10), resultando en 10 + 20 + 10 = 40 (incorrecto). Los paréntesis son esenciales para sumar el total antes de dividir.
"""
print()

print("=" * 60)
print("FIN DEL ANÁLISIS: Uso de Paréntesis y Precedencia de Operadores")
print("=" * 60)