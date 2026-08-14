# Gestion de Inventario - Nivelacion de Logica de Programacion

## Descripcion

Sistema de gestion de inventario desarrollado como proyecto de nivelacion de logica de programacion. La aplicacion permite administrar productos de un pequeno inventario con operaciones CRUD completas, validaciones de entrada, calculos automaticos de estado y valor del inventario, y persistencia de datos en SQLite.

## Objetivos

- Aplicar conceptos fundamentales de logica de programacion en Python.
- Desarrollar una interfaz grafica de usuario funcional y organizada.
- Implementar operaciones CRUD (Crear, Leer, Actualizar, Eliminar).
- Validar datos de entrada de forma robusta.
- Calcular automaticamente el estado del inventario y el valor total.
- Utilizar SQLite para la persistencia de datos.
- Aplicar buenas practicas de organizacion y modularidad del codigo.
- Documentar el proyecto con Git y GitHub.

## Tecnologias

- **Python 3.12** - Lenguaje de programacion principal.
- **Tkinter** - Biblioteca estandar para interfaces graficas.
- **SQLite** - Base de datos embebida para persistencia de datos.
- **Git** - Control de versiones.
- **GitHub** - Repositorio remoto.
- **OpenCode** - Herramienta de desarrollo asistido por agentes de IA.

## Funcionalidades

### Operaciones CRUD

- **Registrar** nuevo producto con validaciones.
- **Consultar** productos en una tabla interactiva.
- **Modificar** datos de un producto seleccionado.
- **Eliminar** producto con confirmacion de seguridad.

### Validaciones

- Campos obligatorios (ID, nombre, categoria, cantidad, precio).
- ID numerico entero y positivo.
- Cantidad entera no negativa.
- Precio numerico no negativo.
- Proteccion contra IDs duplicados.

### Logica de Negocio

- **Estado automatico:**
  - Cantidad = 0 -> "Agotado"
  - Cantidad <= 5 -> "Stock bajo"
  - Cantidad > 5 -> "Disponible"
- **Resumen del inventario:**
  - Total de productos.
  - Total de unidades.
  - Valor total del inventario (cantidad x precio).
  - Productos con stock bajo.
  - Productos agotados.

### Persistencia

- Base de datos SQLite automatica (`inventario.db`).
- Creacion automatica de tabla al iniciar la aplicacion.
- Los datos persisten entre sesiones.

## Estructura del Proyecto

```
Nivelacion-Logica-Melissa/
|
|-- main.py            # Punto de entrada de la aplicacion
|-- database.py        # Conexion y operaciones con SQLite
|-- inventory.py       # Logica de negocio y validaciones
|-- gui.py             # Interfaz grafica con Tkinter
|-- requirements.txt   # Dependencias del proyecto
|-- .gitignore         # Archivos ignorados por Git
|-- README.md          # Documentacion del proyecto
|-- SUSTENTACION.md    # Guia para la sustentacion
|
|-- tests/
|   |-- inventory_tests.py   # Pruebas unitarias
|
|-- assets/            # Recursos graficos (si se necesitan)
```

### Archivos principales

| Archivo | Responsabilidad |
|---------|-----------------|
| `main.py` | Punto de entrada. Ejecuta la aplicacion. |
| `database.py` | Maneja la conexion a SQLite y operaciones CRUD directas. |
| `inventory.py` | Contiene la logica de negocio, validaciones y calculos. |
| `gui.py` | Implementa la interfaz grafica con Tkinter. |
| `tests/inventory_tests.py` | Pruebas unitarias de la logica de negocio. |

## Instalacion

### Requisitos previos

- Python 3.8 o superior instalado.
- Git instalado (opcional, para control de versiones).

### Pasos

1. Clonar o descargar el repositorio:

```bash
git clone https://github.com/Melissa/Nivelacion-Logica-Melissa.git
cd Nivelacion-Logica-Melissa
```

2. Ejecutar la aplicacion:

```bash
python main.py
```

3. La base de datos `inventario.db` se creara automaticamente al primer inicio.

### Ejecutar pruebas

```bash
python -m unittest tests.inventory_tests -v
```

## Uso

### Registrar un producto

1. Completar todos los campos del formulario (ID, Nombre, Categoria, Cantidad, Precio).
2. Hacer clic en "Registrar".
3. El sistema validara los datos y mostrara un mensaje de confirmacion.

### Consultar productos

1. Los productos aparecen en la tabla automaticamente.
2. La tabla muestra: ID, Nombre, Categoria, Cantidad, Precio y Estado.
3. El resumen inferior muestra estadisticas actualizadas.

### Modificar un producto

1. Seleccionar un producto de la tabla haciendo clic en el.
2. Los datos se cargaran en el formulario.
3. Modificar los campos deseados.
4. Hacer clic en "Modificar".

### Eliminar un producto

1. Seleccionar un producto de la tabla.
2. Hacer clic en "Eliminar".
3. Confirmar la eliminacion en el dialogo de confirmacion.

### Limpiar formulario

- Hacer clic en "Limpiar" para borrar todos los campos del formulario.

### Actualizar tabla

- Hacer clic en "Actualizar" para recargar la tabla con los datos mas recientes.

## Flujo de Trabajo con OpenCode

### 1. Analisis de requisitos

OpenCode ayudo a interpretar y organizar los requisitos del proyecto, identificando las funcionalidades principales: CRUD, validaciones, calculos de inventario, GUI y persistencia.

### 2. Diseno de la estructura

Se definio la arquitectura modular del proyecto separando responsabilidades: base de datos, logica de negocio, interfaz grafica y punto de entrada.

### 3. Generacion de codigo

OpenCode genero el codigo fuente de cada modulo de forma incremental, priorizando la funcionalidad sobre las caracteristicas adicionales.

### 4. Revision y mejora del codigo

Se reviso el codigo generado para asegurar que fuera claro, entendible y facil de explicar academicamente.

### 5. Deteccion y correccion de errores

OpenCode detecto problemas como caracteres acentuados incompatibles con la consola de Windows y los corrigio cambiando a texto ASCII.

### 6. Pruebas

Se crearon 18 pruebas unitarias que verifican el registro, validaciones, modificaciones, eliminacion, calculos de estado y resumen del inventario.

### 7. Preparacion de commits

Se sugirieron mensajes de commit descriptivos para cada paso del desarrollo.

### 8. Sincronizacion con GitHub

Se proporcionaron instrucciones para subir el proyecto a GitHub de forma organizada.

## Git y GitHub

### Flujo de control de versiones

El proyecto se desarrollo con commits pequenos y descriptivos:

```
Initial project structure
Add SQLite database module
Add inventory business logic
Add Tkinter GUI
Add input validation
Add inventory summary calculations
Add unit tests
Fix character encoding for Windows console
Add README documentation
Add sustentacion guide
```

### Comandos utilizados

```bash
git init
git add .
git commit -m "mensaje descriptivo"
git remote add origin https://github.com/Melissa/Nivelacion-Logica-Melissa.git
git push -u origin main
```

## Aprendizajes

- **Logica de programacion:** Uso de condicionales, ciclos, funciones, listas, diccionarios y validaciones.
- **Python:** Modularidad, manejo de excepciones, tipos de datos y operadores.
- **Tkinter:** Construccion de interfaces graficas con frames, entries, buttons y treeview.
- **SQLite:** Creacion de bases de datos, tablas, insercion, consulta, actualizacion y eliminacion.
- **Validaciones:** Validacion robusta de datos de entrada con mensajes claros al usuario.
- **Git:** Control de versiones con commits descriptivos y organizacion del historial.
- **Documentacion:** Elaboracion de documentacion tecnica y guias de uso.
- **OpenCode:** Uso de herramientas de IA para asistir en el desarrollo de software.
