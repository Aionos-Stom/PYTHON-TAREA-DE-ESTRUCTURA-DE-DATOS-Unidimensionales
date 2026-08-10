# PYTHON-TAREA-DE-ESTRUCTURA-DE-DATOS-Unidimensionales

## Descripción del proyecto
Este repositorio contiene ejercicios prácticos en Python enfocados en **estructuras de datos unidimensionales** (listas/arreglos) y procesamiento básico de datos ingresados por consola.

El objetivo es reforzar habilidades fundamentales de programación, como lectura de datos, validación, recorridos, cálculos estadísticos simples y presentación de resultados.

---

## Resumen general
El proyecto está compuesto por 3 scripts independientes:

1. **`Inversion de Arreglo.py`**
   - Solicita 6 valores numéricos.
   - Invierte el arreglo con **slicing** (`[::-1]`).
   - Muestra también una alternativa de inversión manual con recorrido inverso.
   - Imprime el arreglo original y el invertido.

2. **`Temperaturas.py`**
   - Solicita 10 temperaturas diarias.
   - Calcula temperatura máxima, mínima, promedio y cantidad de días con más de 30°C.
   - Se ejecuta automáticamente al correr el archivo.

3. **`Ventas Diarias.py`**
   - Solicita ventas de los 7 días de la semana.
   - Valida que cada entrada sea numérica y no negativa.
   - Calcula total semanal, promedio diario y día con mayor venta.
   - Se ejecuta automáticamente al correr el archivo.

---

## Estructura del repositorio
```text
PYTHON-TAREA-DE-ESTRUCTURA-DE-DATOS-Unidimensionales/
├── Inversion de Arreglo.py
├── Temperaturas.py
├── Ventas Diarias.py
└── README.md
```

---

## Requisitos / prerrequisitos
- **Python 3.8+** (recomendado)
- Terminal o consola (CMD, PowerShell, Bash, etc.)
- Conocimientos básicos de ejecución de scripts en Python

No se requieren librerías externas.

---

## Instalación
1. Clona el repositorio:
   ```bash
   git clone https://github.com/Aionos-Stom/PYTHON-TAREA-DE-ESTRUCTURA-DE-DATOS-Unidimensionales.git
   ```
2. Entra en la carpeta del proyecto:
   ```bash
   cd PYTHON-TAREA-DE-ESTRUCTURA-DE-DATOS-Unidimensionales
   ```

---

## Ejecución de scripts
Puedes ejecutar cada archivo por separado:

```bash
python "Inversion de Arreglo.py"
python "Temperaturas.py"
python "Ventas Diarias.py"
```

> En algunos sistemas puede ser necesario usar `python3` en lugar de `python`.

---

## Comportamiento de entrada/salida por script

### 1) `Inversion de Arreglo.py`
**Entrada:**
- 6 números (admite enteros y decimales).

**Proceso principal:**
- Guarda los números en una lista.
- Invierte la lista con slicing.
- Repite la inversión con un ciclo manual para mostrar otra técnica.

**Salida:**
- Lista original.
- Lista invertida con slicing.
- Lista invertida manualmente.

**Ejemplo de uso:**
```text
Ingrese 6 numeros:
Numero 1: 10
Numero 2: 20
Numero 3: 30
Numero 4: 40
Numero 5: 50
Numero 6: 60

--- ARREGLO INVERTIDO ---
Original: [10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
Invertido: [60.0, 50.0, 40.0, 30.0, 20.0, 10.0]

--- INVERSION MANUAL ---
Invertido (manual): [60.0, 50.0, 40.0, 30.0, 20.0, 10.0]
```

---

### 2) `Temperaturas.py`
**Entrada:**
- 10 temperaturas diarias (números).

**Proceso principal:**
- Obtiene el máximo con `max()`.
- Obtiene el mínimo con `min()`.
- Calcula promedio con `sum()/len()`.
- Cuenta cuántas temperaturas son mayores a 30°C.

**Salida:**
- Temperatura más alta.
- Temperatura más baja.
- Promedio de temperaturas.
- Número de días con más de 30°C.

**Ejemplo de uso:**
```text
Ingrese las temperaturas de 10 dias:
Dia 1: 28
Dia 2: 31
Dia 3: 30
Dia 4: 29
Dia 5: 33
Dia 6: 35
Dia 7: 27
Dia 8: 32
Dia 9: 26
Dia 10: 30

--- ANALISIS DE TEMPERATURAS ---
Temperatura mas alta: 35.0°C
Temperatura mas baja: 26.0°C
Promedio: 30.10°C
Dias sobre 30°C: 4
```

---

### 3) `Ventas Diarias.py`
**Entrada:**
- 7 ventas, una por cada día de la semana.
- Solo acepta números no negativos.

**Validación:**
- Si la entrada no es numérica, muestra error y vuelve a pedir el dato.
- Si la venta es negativa, también muestra error y vuelve a pedir el dato.

**Proceso principal:**
- Suma total semanal (`sum`).
- Calcula promedio diario.
- Encuentra venta máxima y su día asociado.

**Salida:**
- Total vendido en la semana.
- Promedio diario.
- Día de mayor venta y monto.

**Ejemplo de uso:**
```text
Ingrese las ventas de la semana:
Lunes: $100
Martes: $120
Miércoles: $90
Jueves: $130
Viernes: $150
Sábado: $110
Domingo: $80

RESULTADOS

Total vendido en la semana: $780.00
Promedio diario: $111.43
Día con venta máxima: Viernes ($150.00)
==================================================
```

> Nota: en la versión actual del script, la línea impresa de “Día con venta máxima” tiene un detalle menor de formato (falta un paréntesis de cierre en el `print`). Esto no afecta los cálculos, pero sí la presentación visual del texto.

---

## Contexto educativo: conceptos que se practican
Este repositorio es útil para practicar:

- Uso de **listas** (estructuras unidimensionales)
- **Lectura de datos** por consola con `input()`
- Conversión de tipos (`float`)
- **Validación de entradas** con `try/except` y condiciones
- Uso de **ciclos** `for` y `while`
- Uso de **funciones** para encapsular lógica
- Inversión con **slicing** (`[::-1]`)
- Cálculos con `min()`, `max()`, `sum()`, `len()`
- Búsqueda de índice y relación dato-etiqueta (`index` + día)
- Formateo básico de salida con `f-strings`

---

## Solución de problemas comunes
1. **`ValueError: could not convert string to float`**
   - Ocurre cuando se escribe texto en lugar de número.
   - Solución: ingresar solo valores numéricos (ejemplo: `25`, `19.5`).

2. **Ventas negativas en `Ventas Diarias.py`**
   - El programa no acepta números menores a 0.
   - Solución: ingresar montos válidos (`0` o positivos).

3. **Comando `python` no reconocido**
   - En algunos entornos, el comando es `python3`.
   - Solución:
     ```bash
     python3 "Temperaturas.py"
     ```

4. **Nombres de archivo con espacios**
   - Si no pones comillas, la terminal puede interpretar mal la ruta.
   - Solución: ejecutar con comillas dobles:
     ```bash
     python "Ventas Diarias.py"
     ```

---

## Conclusión
Este proyecto es una base sólida para estudiantes que están iniciando en Python y desean dominar operaciones esenciales con listas y procesamiento de datos. A través de ejercicios simples pero representativos, se refuerzan buenas prácticas de programación estructurada, validación de entradas y análisis básico de información.

Si deseas ampliar el proyecto, puedes agregar validaciones adicionales, manejo de excepciones más completo, reportes con más métricas o integración con archivos para guardar resultados.
