# Guia de Sustentacion - Gestion de Inventario

## Preguntas y Respuestas para la Sustentacion

---

### 1. Cual es el objetivo del programa?

El programa es un **Sistema de Gestion de Inventario** que permite administrar productos de un pequeno inventario. Su objetivo es demostrar conceptos de logica de programacion como variables, condicionales, funciones, validaciones, operaciones CRUD y persistencia de datos, aplicados en un caso de uso practico y real.

---

### 2. Como esta organizado el proyecto?

El proyecto sigue una arquitectura modular con 4 archivos principales:

| Archivo | Funcion |
|---------|---------|
| `main.py` | Punto de entrada. Solo ejecuta la interfaz grafica. |
| `database.py` | Maneja la conexion a SQLite y las operaciones CRUD basicas (insertar, consultar, actualizar, eliminar). |
| `inventory.py` | Contiene la logica de negocio: validaciones, calculo de estado, calculo de valor total, y funciones que conectan la interfaz con la base de datos. |
| `gui.py` | Implementa toda la interfaz grafica con Tkinter: formulario, botones, tabla y resumen. |

Esta separacion permite que cada archivo tenga una **responsabilidad clara** y sea facil de mantener.

---

### 3. Como funciona el CRUD?

**C - Create (Crear):**
- El usuario llena el formulario (ID, nombre, categoria, cantidad, precio).
- Hace clic en "Registrar".
- El sistema valida los datos, verifica que el ID no exista, y lo inserta en la base de datos.

**R - Read (Leer):**
- Los productos se muestran en una tabla (Treeview) al iniciar la aplicacion.
- El boton "Actualizar" recarga la tabla con los datos mas recientes de SQLite.

**U - Update (Actualizar):**
- El usuario selecciona un producto de la tabla.
- Los datos se cargan en el formulario.
- El usuario modifica los campos y hace clic en "Modificar".
- El sistema actualiza el registro en la base de datos.

**D - Delete (Eliminar):**
- El usuario selecciona un producto y hace clic en "Eliminar".
- Aparece un dialogo de confirmacion.
- Si confirma, el producto se elimina de la base de datos.

---

### 4. Como se realizan las validaciones?

Las validaciones se encuentran en la funcion `validate_product()` en `inventory.py`. Verifican:

- **Campos obligatorios:** ID, nombre, categoria, cantidad y precio no pueden estar vacios.
- **ID numerico:** El ID debe ser un numero entero positivo.
- **ID duplicado:** Se consulta la base de datos para verificar si el ID ya existe.
- **Cantidad:** Debe ser un entero no negativo.
- **Precio:** Debe ser un numero valido (puede incluir decimales) y no negativo.

Si alguna validacion falla, se retorna un mensaje de error claro que se muestra al usuario mediante un `messagebox`.

---

### 5. Como se calcula el valor del inventario?

El valor total se calcula en la funcion `calculate_inventory_summary()`:

```python
valor_total = sum(p["cantidad"] * p["precio"] for p in products)
```

Para cada producto, se multiplica su cantidad por su precio, y se suman todos los resultados. El resultado se redondea a 2 decimales.

Ejemplo:
- Producto A: 10 unidades x $100 = $1,000
- Producto B: 3 unidades x $25 = $75
- **Valor total: $1,075.00**

---

### 6. Como se determina el estado del stock?

La funcion `determine_status()` aplica condicionales simples:

```python
def determine_status(cantidad):
    if cantidad == 0:
        return "Agotado"
    elif cantidad <= 5:
        return "Stock bajo"
    else:
        return "Disponible"
```

- Si la cantidad es **0**: el producto esta **Agotado**.
- Si la cantidad es **menor o igual a 5** (pero mayor a 0): **Stock bajo**.
- Si la cantidad es **mayor a 5**: **Disponible**.

Este estado se calcula automaticamente cada vez que se registra, modifica o consulta un producto.

---

### 7. Por que se utilizo SQLite?

SQLite se eligio porque:

1. **Es estandar de Python:** Viene incluido en la distribucion estandar de Python con el modulo `sqlite3`.
2. **No requiere servidor:** A diferencia de MySQL o PostgreSQL, SQLite no necesita un servidor corriendo.
3. **Embebida:** La base de datos se guarda en un archivo (`inventario.db`) en la misma carpeta del proyecto.
4. **Automatica:** La tabla se crea automaticamente al iniciar la aplicacion si no existe.
5. **Apropiada para el nivel:** Es ideal para aplicaciones de escritorio pequenas y proyectos academicos.

---

### 8. Como funciona la interfaz grafica?

La interfaz se construyo con **Tkinter** (biblioteca estandar de Python) y utiliza:

- **LabelFrame** para organizar secciones (formulario, tabla, resumen).
- **Entry** para los campos de entrada del formulario.
- **Button** para las acciones (Registrar, Modificar, Eliminar, Limpiar, Actualizar).
- **Treeview** para mostrar los productos en una tabla con columnas.
- **Scrollbar** para desplazarse cuando hay muchos productos.
- **Label** para el resumen de inventario en la parte inferior.

La ventana usa layout `grid` para el formulario y `pack` para la disposicion general de las secciones.

---

### 9. Como se utilizo OpenCode?

OpenCode se utilizo como herramienta de desarrollo asistido por IA para:

1. **Analizar requisitos:** Interpretar y organizar los requerimientos del proyecto.
2. **Disenar la estructura:** Definir la arquitectura modular del proyecto.
3. **Generar codigo:** Crear el codigo fuente de cada modulo.
4. **Revisar codigo:** Identificar y corregir problemas como caracteres incompatibles con Windows.
5. **Crear pruebas:** Generar pruebas unitarias para verificar la logica.
6. **Documentar:** Elaborar el README y esta guia de sustentacion.
7. **Git:** Sugerir mensajes de commit y organizar el historial de versiones.

---

### 10. Como ayudo la IA durante la depuracion?

La IA detecto un problema especifico: los **caracteres acentuados** en los mensajes de validacion (como "categoria" con tilde) no se mostraban correctamente en la consola de Windows, causando fallos en las pruebas.

La solucion fue cambiar los mensajes a texto **ASCII compatible** (sin acentos), por ejemplo:
- "La categoria es obligatoria." en lugar de "La categoria es obligatoria."
- "No se encontro un producto" en lugar de "No se encontro un producto"

Tambien se corrigio un problema con las pruebas unitarias que usaban bases de datos en memoria (`:memory:`), que no funcionaban porque SQLite crea una base de datos diferente por cada conexion. La solucion fue usar archivos temporales en disco para las pruebas.

---

### 11. Como se utilizaron Git y GitHub?

**Git** se uso para:
- Inicializar el repositorio con `git init`.
- Realizar commits pequenos y descriptivos.
- Organizar el historial de desarrollo.

**GitHub** se usa para:
- Almacenar el repositorio de forma remota.
- Compartir el proyecto con el tutor.
- Mantener un respaldo en la nube.

**Flujo de commits sugerido:**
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

---

### 12. Que problemas aparecieron durante el desarrollo y como fueron solucionados?

| Problema | Solucion |
|----------|----------|
| Caracteres acentuados no se mostraban en Windows | Se cambiaron los mensajes a texto sin acentos (ASCII). |
| Pruebas con `:memory:` fallaban | Se usaron archivos temporales en disco para las pruebas. |
| El campo ID no se deshabilitaba al modificar | Se agrego `config(state="disabled")` al cargar datos en el formulario. |
| El resumen no se actualizaba | Se llamo `update_summary()` despues de cada operacion CRUD. |

---

### 13. Que conceptos de logica de programacion se aplicaron?

- **Variables:** Almacenamiento de datos del formulario y resultados.
- **Tipos de datos:** Strings, enteros, floats, booleanos.
- **Operadores:** Aritmeticos (`*`, `+`), comparacion (`==`, `<=`, `>`), logicos (`and`, `or`, `not`).
- **Condicionales:** `if/elif/else` para validaciones y logica de estado.
- **Ciclos:** `for` para recorrer productos y calcular totales.
- **Funciones:** Modularizacion en `inventory.py` y `database.py`.
- **Parametros y retornos:** Funciones que reciben datos y retornan resultados o mensajes.
- **Listas y diccionarios:** Estructuras para almacenar productos y datos del formulario.
- **Validaciones:** Verificacion de datos antes de procesarlos.
- **Manejo de excepciones:** `try/except` para capturar errores de conversion de datos.
- **Separacion de responsabilidades:** Interfaz separada de logica, logica separada de datos.

---

## Preguntas Frecuentes del Tutor

### "Por que usaste SQLite en lugar de un CSV?"

SQLite es una base de datos real que permite consultas SQL, integridad referencial y manejo eficiente de datos. Un CSV es un archivo de texto plano que requiere parseo manual y es propenso a errores de formato.

### "Que pasa si borro el archivo inventario.db?"

La aplicacion lo creara automaticamente al iniciar, pero se perderan todos los datos registrados. Por eso el `.gitignore` excluye este archivo del repositorio.

### "Como se manejan los errores?"

Cada operacion valida los datos antes de procesarlos. Si hay un error, se muestra un `messagebox.showerror()` con un mensaje descriptivo. Las excepciones se manejan con `try/except` en las operaciones de conversion de datos.

### "La aplicacion soporta multiples usuarios?"

No. Esta disenada para uso local y single-user, lo cual es apropiado para un proyecto de nivelacion. SQLite permite acceso concurrente limitado, pero la interfaz Grafica es de una sola ventana.

### "Que mejoras se le podrian hacer?"

- Agregar busqueda de productos por nombre o categoria.
- Exportar inventario a CSV o PDF.
- Agregar graficas de inventario.
- Soporte para multiples usuarios con autenticacion.
- Alertas de stock bajo al iniciar la aplicacion.
