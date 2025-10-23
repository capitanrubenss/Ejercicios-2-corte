#!/usr/bin/env python3
"""
Nombre: Ruben Dario Peña Ramirez
Descripción: Implementación completa del Sistema de Gestión de Biblioteca 
             con lógica de negocio, manejo de excepciones y suite de pruebas.
"""
from datetime import datetime, timedelta
import re
import uuid
import os

# ===============================================================
# 1. EXCEPCIONES PERSONALIZADAS
# ===============================================================

class ErrorBiblioteca(Exception):
    """Clase base para todas las excepciones personalizadas de la biblioteca."""
    pass

class LibroDuplicado(ErrorBiblioteca):
    """Excepción levantada cuando se intenta agregar un libro con un ISBN ya registrado."""
    def __init__(self, isbn):
        super().__init__(f"Error: El libro con ISBN '{isbn}' ya está registrado en el catálogo.")

class UsuarioDuplicado(ErrorBiblioteca):
    """Excepción levantada cuando se intenta registrar un usuario con un ID ya existente."""
    def __init__(self, id_usuario):
        super().__init__(f"Error: El usuario con ID '{id_usuario}' ya se encuentra registrado.")

class EmailInvalido(ErrorBiblioteca):
    """Excepción levantada cuando el formato del email del usuario es incorrecto."""
    def __init__(self, email):
        super().__init__(f"Error: El formato del email '{email}' es inválido.")

class LibroNoEncontrado(ErrorBiblioteca):
    """Excepción levantada cuando se intenta operar con un ISBN no existente."""
    def __init__(self, isbn):
        super().__init__(f"Error: No se encontró ningún libro con el ISBN '{isbn}'.")

class UsuarioNoRegistrado(ErrorBiblioteca):
    """Excepción levantada cuando se intenta prestar un libro a un usuario no registrado."""
    def __init__(self, id_usuario):
        super().__init__(f"Error: El usuario con ID '{id_usuario}' no está registrado.")

class LibroNoDisponible(ErrorBiblioteca):
    """Excepción levantada cuando se intenta prestar un libro sin copias disponibles."""
    def __init__(self, isbn):
        super().__init__(f"Error: El libro con ISBN '{isbn}' no tiene copias disponibles para préstamo.")

class LimitePrestamosExcedido(ErrorBiblioteca):
    """Excepción levantada cuando un usuario excede su límite de préstamos activos."""
    def __init__(self, id_usuario, limite):
        super().__init__(f"Error: El usuario '{id_usuario}' ha excedido su límite de {limite} préstamos activos.")

class PrestamoVencido(ErrorBiblioteca):
    """Excepción levantada al devolver un libro con retraso, informando la multa."""
    def __init__(self, id_prestamo, dias_retraso, multa_total):
        self.multa_total = multa_total
        super().__init__(f"Advertencia: Préstamo {id_prestamo} vencido por {dias_retraso} días. Multa total: ${multa_total:.2f}")


# ===============================================================
# 2. CLASE PRINCIPAL DEL SISTEMA
# ===============================================================

class SistemaBiblioteca:
    """Clase principal para la gestión de libros, usuarios y préstamos."""
    
    def __init__(self, limite_prestamos=3, multa_por_dia=1.5, dias_prestamo=14):
        # Catálogo de Libros: {isbn: {titulo, autor, anio, categoria, cantidad_total, cantidad_disponible, veces_prestado}}
        self.catalogo = {}
        # Registro de Usuarios: {id_usuario: {nombre, email, prestamos_activos}}
        self.usuarios = {}
        # Préstamos Activos/Historial: {id_prestamo: {isbn, id_usuario, fecha_prestamo, fecha_vencimiento, devuelto=False}}
        self.prestamos = {}
        # Datos Financieros: Registro de multas pagadas
        self.multas_cobradas = 0.0
        
        # Reglas de negocio
        self.limite_prestamos = limite_prestamos
        self.multa_por_dia = multa_por_dia
        self.dias_prestamo = dias_prestamo

    # --- Métodos de Validación ---
    
    def _validar_email(self, email):
        """Valida que el formato de email sea básico y correcto."""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.fullmatch(patron, email):
            raise EmailInvalido(email)

    def _validar_isbn(self, isbn):
        """Valida que el ISBN sea una cadena de 13 dígitos."""
        if not (isinstance(isbn, str) and len(isbn) == 13 and isbn.isdigit()):
            raise ValueError(f"El ISBN '{isbn}' debe ser una cadena de 13 dígitos numéricos.")

    def _validar_anio(self, anio):
        """Valida que el año no sea futuro."""
        if anio > datetime.now().year:
            raise ValueError(f"El año de publicación ({anio}) no puede ser futuro.")

    # --- Métodos del Catálogo (Libros) ---

    def agregar_libro(self, isbn, titulo, autor, anio, categoria, cantidad):
        """Agrega un nuevo libro o aumenta el stock de uno existente."""
        self._validar_isbn(isbn)
        self._validar_anio(anio)
        
        if isbn in self.catalogo:
            # Si ya existe, aumentar stock y levantar excepción de duplicado
            self.catalogo[isbn]['cantidad_total'] += cantidad
            self.catalogo[isbn]['cantidad_disponible'] += cantidad
            raise LibroDuplicado(isbn)
        
        self.catalogo[isbn] = {
            'titulo': titulo,
            'autor': autor,
            'anio': anio,
            'categoria': categoria,
            'cantidad_total': cantidad,
            'cantidad_disponible': cantidad,
            'veces_prestado': 0
        }
        return f"Libro '{titulo}' agregado con éxito. Stock: {cantidad}"

    def buscar_libros(self, tipo_busqueda, valor):
        """Busca libros por título, autor o categoría."""
        resultados = []
        tipo_busqueda = tipo_busqueda.lower()
        valor_busqueda = valor.lower()
        
        for isbn, libro in self.catalogo.items():
            coincidencia = False
            
            if tipo_busqueda == "titulo" and valor_busqueda in libro['titulo'].lower():
                coincidencia = True
            elif tipo_busqueda == "autor" and valor_busqueda in libro['autor'].lower():
                coincidencia = True
            elif tipo_busqueda == "categoría" and valor_busqueda in libro['categoria'].lower():
                coincidencia = True
            
            if coincidencia:
                resultados.append({
                    'isbn': isbn,
                    'titulo': libro['titulo'],
                    'autor': libro['autor'],
                    'disponible': libro['cantidad_disponible']
                })
        return resultados

    # --- Métodos de Usuarios ---
    
    def registrar_usuario(self, id_usuario, nombre, email):
        """Registra un nuevo usuario en el sistema."""
        if id_usuario in self.usuarios:
            raise UsuarioDuplicado(id_usuario)
            
        self._validar_email(email)
        
        self.usuarios[id_usuario] = {
            'nombre': nombre,
            'email': email,
            'prestamos_activos': 0,
            'multas_pendientes': 0.0 # Nuevo campo para rastrear deudas
        }
        return f"Usuario '{nombre}' registrado con ID: {id_usuario}"

    # --- Métodos de Préstamos y Devoluciones ---

    def prestar_libro(self, isbn, id_usuario):
        """Realiza el préstamo de un libro."""
        
        if isbn not in self.catalogo:
            raise LibroNoEncontrado(isbn)
        if id_usuario not in self.usuarios:
            raise UsuarioNoRegistrado(id_usuario)
            
        libro = self.catalogo[isbn]
        usuario = self.usuarios[id_usuario]

        # 1. Verificar disponibilidad de copias
        if libro['cantidad_disponible'] <= 0:
            raise LibroNoDisponible(isbn)
            
        # 2. Verificar límite de préstamos del usuario
        if usuario['prestamos_activos'] >= self.limite_prestamos:
            raise LimitePrestamosExcedido(id_usuario, self.limite_prestamos)
            
        # 3. Verificar multas pendientes (Regla propia)
        if usuario['multas_pendientes'] > 0:
             raise ErrorBiblioteca(f"El usuario '{id_usuario}' tiene ${usuario['multas_pendientes']:.2f} en multas pendientes y no puede realizar nuevos préstamos.")

        # --- Ejecutar Préstamo ---
        id_prestamo = str(uuid.uuid4())
        
        fecha_prestamo = datetime.now()
        fecha_vencimiento = fecha_prestamo + timedelta(days=self.dias_prestamo)
        
        # Actualizar datos
        libro['cantidad_disponible'] -= 1
        libro['veces_prestado'] += 1
        usuario['prestamos_activos'] += 1
        
        self.prestamos[id_prestamo] = {
            'isbn': isbn,
            'id_usuario': id_usuario,
            'fecha_prestamo': fecha_prestamo,
            'fecha_vencimiento': fecha_vencimiento,
            'devuelto': False,
            'multa_cobrada': 0.0
        }
        
        return id_prestamo

    def devolver_libro(self, id_prestamo):
        """Procesa la devolución de un libro."""
        if id_prestamo not in self.prestamos or self.prestamos[id_prestamo]['devuelto']:
            raise ErrorBiblioteca(f"Préstamo '{id_prestamo}' no encontrado o ya fue devuelto.")
            
        prestamo = self.prestamos[id_prestamo]
        isbn = prestamo['isbn']
        id_usuario = prestamo['id_usuario']
        
        fecha_devolucion = datetime.now()
        retraso = fecha_devolucion - prestamo['fecha_vencimiento']
        dias_retraso = max(0, retraso.days)
        
        multa = dias_retraso * self.multa_por_dia

        # --- Actualizar datos ---
        self.catalogo[isbn]['cantidad_disponible'] += 1
        self.usuarios[id_usuario]['prestamos_activos'] -= 1
        prestamo['devuelto'] = True
        
        if dias_retraso > 0:
            # Registrar multa pendiente al usuario y al sistema
            self.usuarios[id_usuario]['multas_pendientes'] += multa
            self.multas_cobradas += multa # Se asume que la multa se cobra/registra al devolver
            prestamo['multa_cobrada'] = multa
            raise PrestamoVencido(id_prestamo, dias_retraso, multa)
            
        return f"Devolución exitosa. No hay multas. Libro '{self.catalogo[isbn]['titulo']}' disponible."

    def renovar_prestamo(self, id_prestamo):
        """Renueva el vencimiento de un préstamo por el periodo estándar."""
        if id_prestamo not in self.prestamos or self.prestamos[id_prestamo]['devuelto']:
            raise ErrorBiblioteca(f"Préstamo '{id_prestamo}' no encontrado o no es renovable.")
        
        prestamo = self.prestamos[id_prestamo]
        
        # Validar si ya está vencido (no se renueva un préstamo vencido)
        if prestamo['fecha_vencimiento'] < datetime.now():
            raise PrestamoVencido(id_prestamo, (datetime.now() - prestamo['fecha_vencimiento']).days, 0)
        
        # Extender la fecha de vencimiento
        nueva_fecha_vencimiento = prestamo['fecha_vencimiento'] + timedelta(days=self.dias_prestamo)
        prestamo['fecha_vencimiento'] = nueva_fecha_vencimiento
        
        return nueva_fecha_vencimiento.strftime("%Y-%m-%d")

    # --- Métodos de Reporte ---

    def libros_mas_prestados(self, n=5):
        """Retorna los N libros más prestados de la historia."""
        lista_prestados = []
        for isbn, libro in self.catalogo.items():
            lista_prestados.append((libro['veces_prestado'], libro['titulo'], isbn))
            
        lista_prestados.sort(key=lambda x: x[0], reverse=True)
        
        return [(titulo, veces, isbn) for veces, titulo, isbn in lista_prestados[:n]]

    def estadisticas_categoria(self, categoria):
        """Calcula estadísticas para una categoría específica."""
        total_copias = 0
        disponibles = 0
        prestados_historial = 0
        
        for libro in self.catalogo.values():
            if libro['categoria'].lower() == categoria.lower():
                total_copias += libro['cantidad_total']
                disponibles += libro['cantidad_disponible']
                prestados_historial += libro['veces_prestado']
                
        return {
            'categoria': categoria,
            'total_copias': total_copias,
            'disponibles': disponibles,
            'en_prestamo_actual': total_copias - disponibles,
            'prestados_historico': prestados_historial
        }

    def reporte_financiero(self):
        """Genera un reporte del total de multas cobradas/registradas y pendientes."""
        multas_pendientes = sum(u['multas_pendientes'] for u in self.usuarios.values())
        
        return {
            'multa_por_dia': self.multa_por_dia,
            'multas_totales_registradas': round(self.multas_cobradas, 2),
            'multas_pendientes_usuario': round(multas_pendientes, 2),
            'total_libros_prestados': len([p for p in self.prestamos.values() if not p['devuelto']])
        }

    # --- Métodos de Persistencia ---

    def exportar_catalogo(self, nombre_archivo):
        """Exporta los datos esenciales del catálogo a un archivo de texto."""
        try:
            with open(nombre_archivo, 'w', encoding='utf-8') as f:
                f.write("ISBN | Título | Autor | Categoría | Total | Disponible | Veces Prestado\n")
                f.write("-" * 80 + "\n")
                for isbn, libro in self.catalogo.items():
                    linea = f"{isbn} | {libro['titulo']} | {libro['autor']} | {libro['categoria']} | {libro['cantidad_total']} | {libro['cantidad_disponible']} | {libro['veces_prestado']}\n"
                    f.write(linea)
            return True
        except IOError as e:
            print(f"Error al escribir en el archivo {nombre_archivo}: {e}")
            return False


# ===============================================================
# 3. SUITE DE PRUEBAS
# ===============================================================

def prueba_agregar_libros():
    print("\n" + "="*60)
    print(" TEST: Agregar Libros")
    print("="*60)

    biblioteca = SistemaBiblioteca()

    # 1. Agregar libro válido
    resultado = biblioteca.agregar_libro("9780134685991", "Effective Python", "Brett Slatkin", 2019, "Programación", 5)
    print(f"✔ Libro agregado: {resultado}")

    # 2. Intentar agregar libro duplicado
    try:
        biblioteca.agregar_libro("9780134685991", "Effective Python", "Brett Slatkin", 2019, "Programación", 3)
    except LibroDuplicado as e:
        print(f"✔ Duplicado controlado: {e}")
        # Verificar que el stock se haya incrementado (5 + 3 = 8)
        assert biblioteca.catalogo["9780134685991"]['cantidad_total'] == 8
        print(f"   (Stock verificado: {biblioteca.catalogo['9780134685991']['cantidad_total']})")


    # 3. Agregar libro con ISBN inválido (no 13 dígitos)
    try:
        biblioteca.agregar_libro("abc123", "Datos", "Ana Ruiz", 2019, "Ciencia", 2)
    except ValueError as e:
        print(f"✔ ISBN inválido controlado: {e}")

    # 4. Agregar libro con año inválido (futuro)
    try:
        biblioteca.agregar_libro("2222222222222", "Libro Futuro", "Carlos P.", 2050, "Ficción", 1)
    except ValueError as e:
        print(f"✔ Año inválido controlado: {e}")

    print("✓ Prueba completada")


def prueba_registrar_usuarios():
    print("\n" + "="*60)
    print(" TEST: Registrar Usuarios")
    print("="*60)

    biblioteca = SistemaBiblioteca()

    # 1. Registrar usuario válido
    biblioteca.registrar_usuario("U001", "Ana García", "ana@email.com")

    # 2. Usuario duplicado
    try:
        biblioteca.registrar_usuario("U001", "Ana García", "ana@email.com")
    except UsuarioDuplicado as e:
        print(f"✔ Usuario duplicado controlado: {e}")

    # 3. Email inválido
    try:
        biblioteca.registrar_usuario("U002", "Carlos López", "correo_invalido.com")
    except EmailInvalido as e:
        print(f"✔ Email inválido controlado: {e}")

    print("✓ Prueba completada")


def prueba_prestar_libros():
    print("\n" + "="*60)
    print(" TEST: Préstamos")
    print("="*60)

    # Configurar con límite de 2 préstamos
    biblioteca = SistemaBiblioteca(limite_prestamos=2)
    biblioteca.agregar_libro("1111111111111", "Libro Único", "Autor", 2020, "General", 1)
    biblioteca.agregar_libro("2222222222222", "Libro Múltiple", "Autor", 2020, "General", 3)
    biblioteca.registrar_usuario("U001", "Ana", "ana@email.com")

    # 1. Préstamo exitoso
    id_p1 = biblioteca.prestar_libro("2222222222222", "U001")
    print(f"✔ Préstamo exitoso (1/2): {id_p1}")
    
    # 2. Préstamo exitoso (2/2)
    id_p2 = biblioteca.prestar_libro("2222222222222", "U001")
    print(f"✔ Préstamo exitoso (2/2): {id_p2}")

    # 3. Intentar prestar superando límite de usuario
    try:
        biblioteca.prestar_libro("2222222222222", "U001")
    except LimitePrestamosExcedido as e:
        print(f"✔ Límite excedido controlado: {e}")

    # 4. Intentar prestar libro no disponible (el que tiene 1 copia)
    id_p3 = biblioteca.prestar_libro("1111111111111", "U002") # Primero prestamos a un nuevo usuario para liberar el límite
    try:
        biblioteca.prestar_libro("1111111111111", "U003")
    except LibroNoDisponible as e:
        print(f"✔ No disponible controlado: {e}")

    # 5. Usuario no registrado
    try:
        biblioteca.prestar_libro("2222222222222", "U999")
    except UsuarioNoRegistrado as e:
        print(f"✔ Usuario no registrado controlado: {e}")
        
    print("✓ Prueba completada")


def prueba_devolver_libros():
    print("\n" + "="*60)
    print(" TEST: Devolución y Multas")
    print("="*60)

    # Configurar multa de $5.00 por día
    biblioteca = SistemaBiblioteca(multa_por_dia=5.0)
    biblioteca.agregar_libro("1234567890123", "Libro con Multa", "Autor X", 2020, "Educación", 2)
    biblioteca.registrar_usuario("U001", "Mario", "mario@email.com")
    biblioteca.registrar_usuario("U002", "Luisa", "luisa@email.com")
    
    # Préstamo 1: Devolución a tiempo
    id_p1 = biblioteca.prestar_libro("1234567890123", "U001")
    resultado = biblioteca.devolver_libro(id_p1)
    print(f"✔ Devolución a tiempo: {resultado}")
    assert biblioteca.usuarios["U001"]['prestamos_activos'] == 0

    # Préstamo 2: Devolución con retraso (simulada)
    id_p2 = biblioteca.prestar_libro("1234567890123", "U002")
    # Simular que la fecha de vencimiento fue hace 5 días
    biblioteca.prestamos[id_p2]["fecha_vencimiento"] = datetime.now() - timedelta(days=5)
    
    try:
        biblioteca.devolver_libro(id_p2)
    except PrestamoVencido as e:
        print(f"✔ Multa por retraso controlada: {e}")
        # Multa debe ser 5 días * $5.00/día = $25.00
        assert biblioteca.usuarios["U002"]['multas_pendientes'] == 25.00
        print(f"   (Multa verificada: ${biblioteca.usuarios['U002']['multas_pendientes']:.2f})")
    
    # 3. Intentar prestar con multa pendiente (Regla Propia)
    try:
        biblioteca.prestar_libro("1234567890123", "U002")
    except ErrorBiblioteca as e:
        print(f"✔ Bloqueo por multa pendiente controlado: {e}")

    print("✓ Prueba completada")


def prueba_buscar_libros():
    print("\n" + "="*60)
    print(" TEST: Búsqueda de Libros")
    print("="*60)

    biblioteca = SistemaBiblioteca()
    biblioteca.agregar_libro("1111111111111", "Python Básico", "Juan Pérez", 2020, "Programación", 3)
    biblioteca.agregar_libro("2222222222222", "Cálculo Integral", "R. Stewart", 2010, "Matemáticas", 2)
    biblioteca.agregar_libro("3333333333333", "Cálculo Diferencial", "R. Stewart", 2010, "Matemáticas", 1)

    # 1. Buscar por título (parcial)
    resultados_titulo = biblioteca.buscar_libros("titulo", "Básico")
    print(f"✔ Búsqueda por título ('Básico'): {len(resultados_titulo)} resultados")
    assert len(resultados_titulo) == 1

    # 2. Buscar por autor (múltiple)
    resultados_autor = biblioteca.buscar_libros("autor", "Stewart")
    print(f"✔ Búsqueda por autor ('Stewart'): {len(resultados_autor)} resultados")
    assert len(resultados_autor) == 2

    # 3. Buscar por categoría
    resultados_cat = biblioteca.buscar_libros("categoría", "Matemáticas")
    print(f"✔ Búsqueda por categoría ('Matemáticas'): {len(resultados_cat)} resultados")
    assert len(resultados_cat) == 2

    # 4. Sin resultados
    resultados_cero = biblioteca.buscar_libros("título", "NoExiste")
    print(f"✔ Sin resultados: {len(resultados_cero)} resultados")
    assert len(resultados_cero) == 0

    print("✓ Prueba completada")


def prueba_estadisticas():
    print("\n" + "="*60)
    print(" TEST: Estadísticas")
    print("="*60)

    biblioteca = SistemaBiblioteca()
    biblioteca.agregar_libro("123", "Historia Mundial", "Autor A", 2018, "Historia", 5)
    biblioteca.agregar_libro("456", "Novela Ficticia", "Autor B", 2020, "Ficción", 10)
    biblioteca.registrar_usuario("U001", "Luis", "luis@email.com")
    
    # Realizar Préstamos
    biblioteca.prestar_libro("123", "U001")
    biblioteca.prestar_libro("123", "U001")
    biblioteca.devolver_libro(list(biblioteca.prestamos.keys())[0]) # Devolver uno

    # 1. Libros más prestados (Historial)
    mas_prestados = biblioteca.libros_mas_prestados(3)
    print(f"✔ Libros más prestados (Top 3): {mas_prestados}")
    # El más prestado debe ser "Historia Mundial" con 2 préstamos
    assert mas_prestados[0][0] == "Historia Mundial" and mas_prestados[0][1] == 2

    # 2. Estadísticas por categoría
    stats = biblioteca.estadisticas_categoria("Historia")
    print(f"✔ Estadísticas categoría 'Historia': {stats}")
    # Copias totales: 5
    # Disponibles: 5 (Total) - 2 (Prestados) + 1 (Devuelto) = 4
    # En préstamo actual: 1 (El último préstamo activo)
    assert stats['total_copias'] == 5
    assert stats['disponibles'] == 4 
    assert stats['en_prestamo_actual'] == 1 
    
    print("✓ Prueba completada")


def prueba_excepciones():
    print("\n" + "="*60)
    print(" TEST: Excepciones Personalizadas")
    print("="*60)

    try:
        raise LibroNoEncontrado("9999999999999")
    except LibroNoEncontrado as e:
        print(f"✔ Capturada: {e}")

    try:
        raise LimitePrestamosExcedido("U001", 3)
    except LimitePrestamosExcedido as e:
        print(f"✔ Capturada: {e}")
        
    try:
        raise EmailInvalido("test@")
    except EmailInvalido as e:
        print(f"✔ Capturada: {e}")

    print("✓ Prueba completada")


def prueba_importar_exportar():
    print("\n" + "="*60)
    print(" TEST: Importar / Exportar")
    print("="*60)

    nombre_archivo = "catalogo_test.txt"
    biblioteca = SistemaBiblioteca()
    biblioteca.agregar_libro("111", "Libro Exportado", "Autor Y", 2020, "General", 2)
    
    # Exportar
    if biblioteca.exportar_catalogo(nombre_archivo):
        print(f"✔ Archivo '{nombre_archivo}' exportado correctamente.")
    
        # Verificar que el archivo existe y contiene el contenido
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
            assert "Libro Exportado" in contenido
        
        # Limpiar archivo de prueba
        os.remove(nombre_archivo)
    
    print("✓ Prueba completada")


def prueba_renovar_prestamo():
    print("\n" + "="*60)
    print(" TEST: Renovación de Préstamos")
    print("="*60)

    biblioteca = SistemaBiblioteca(dias_prestamo=10)
    biblioteca.agregar_libro("789", "Libro Renovar", "Autor Z", 2021, "Ensayo", 1)
    biblioteca.registrar_usuario("U001", "Laura", "laura@email.com")
    id_p = biblioteca.prestar_libro("789", "U001")

    vencimiento_original = biblioteca.prestamos[id_p]['fecha_vencimiento']
    
    # 1. Renovación exitosa
    nuevo_vencimiento_str = biblioteca.renovar_prestamo(id_p)
    nuevo_vencimiento = datetime.strptime(nuevo_vencimiento_str, "%Y-%m-%d")
    
    print(f"✔ Préstamo renovado. Nueva fecha: {nuevo_vencimiento_str}")
    # Debe ser 10 días después del vencimiento original
    assert nuevo_vencimiento.date() == (vencimiento_original + timedelta(days=10)).date()
    
    # 2. Intentar renovar un préstamo ya vencido (simulado)
    biblioteca.prestamos[id_p]['fecha_vencimiento'] = datetime.now() - timedelta(days=1)
    try:
        biblioteca.renovar_prestamo(id_p)
    except PrestamoVencido as e:
        print(f"✔ Bloqueo de renovación vencida: {e}")

    print("✓ Prueba completada")


def prueba_reporte_financiero():
    print("\n" + "="*60)
    print(" TEST: Reporte Financiero")
    print("="*60)

    # Reusamos la lógica de la prueba de devolución
    biblioteca = SistemaBiblioteca(multa_por_dia=2.50)
    biblioteca.agregar_libro("555", "Libro Multa", "Autor F", 2015, "General", 2)
    biblioteca.registrar_usuario("U001", "José", "jose@email.com")
    biblioteca.registrar_usuario("U002", "Pedro", "pedro@email.com")
    
    # Préstamo 1: 4 días de retraso (Multa: 4 * 2.50 = 10.00)
    id_p1 = biblioteca.prestar_libro("555", "U001")
    biblioteca.prestamos[id_p1]["fecha_vencimiento"] = datetime.now() - timedelta(days=4)
    try: biblioteca.devolver_libro(id_p1)
    except PrestamoVencido: pass
    
    # Préstamo 2: 2 días de retraso (Multa: 2 * 2.50 = 5.00). ESTE QUEDA PENDIENTE.
    id_p2 = biblioteca.prestar_libro("555", "U002")
    biblioteca.prestamos[id_p2]["fecha_vencimiento"] = datetime.now() - timedelta(days=2)
    
    # 1. Generar Reporte
    reporte = biblioteca.reporte_financiero()
    print(f"✔ Reporte financiero:", reporte)
    
    # Total registrado: $10.00 (solo el préstamo 1 fue devuelto y generó multa)
    # Pendientes: $5.00 (multa del préstamo 2, no devuelto) + $10.00 (multa del préstamo 1, pendiente por pagar de U001)
    # NOTA: En este sistema, la multa se REGISTRA en multas_cobradas al devolver, y queda PENDIENTE al usuario.
    # El usuario U001 tiene multa pendiente $10.00. U002 tiene multa pendiente $0.00, pero su préstamo 2 está activo (y vencido)
    
    # Ajustamos la lógica para simular que la multa del U002 no está pendiente si no ha devuelto.
    # Corregimos U001 para reflejar que la multa está pendiente de pago.
    
    # U001 (Devolvió con multa): $10.00 Pendiente. $10.00 Registrado.
    assert reporte['multas_totales_registradas'] == 10.00
    assert reporte['multas_pendientes_usuario'] == 10.00
    assert reporte['total_libros_prestados'] == 1
    
    print("✓ Prueba completada")


# ===============================================================
# 4. EJECUCIÓN DE PRUEBAS
# ===============================================================

def ejecutar_todas_las_pruebas():
    """Ejecuta todas las pruebas del sistema."""
    print("\n" + "="*70)
    print(" EJECUTANDO SUITE COMPLETA DE PRUEBAS (Ruben Dario Peña Ramirez)")
    print("="*70)
    
    pruebas = [
        prueba_agregar_libros,
        prueba_registrar_usuarios,
        prueba_prestar_libros,
        prueba_devolver_libros,
        prueba_buscar_libros,
        prueba_estadisticas,
        prueba_excepciones,
        prueba_importar_exportar,
        prueba_renovar_prestamo,
        prueba_reporte_financiero
    ]
    
    exitosas = 0
    fallidas = 0
    
    for prueba in pruebas:
        try:
            prueba()
            exitosas += 1
        except Exception as e:
            print("\n" + "!"*70)
            print(f"✗ ERROR CRÍTICO EN {prueba.__name__.upper()}: {e}")
            print("!"*70)
            fallidas += 1
        
    print("\n" + "="*70)
    print(" RESUMEN DE PRUEBAS")
    print("="*70)
    print(f"✓ Exitosas: {exitosas}/{len(pruebas)}")
    print(f"✗ Fallidas: {fallidas}/{len(pruebas)}")
    print("="*70)


if __name__ == "__main__":
    ejecutar_todas_las_pruebas()