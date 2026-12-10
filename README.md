# Registro de Horas de Trabajo (Programa Personal Evolutivo)

**Curso:** TESI 2105 - Programación Orientada a Objetos (Python)
**Estudiante:** Yadiel J. Rivera Ojeda
**Versión final:** v5.0

## Propósito

Programa de consola que registra las horas trabajadas por un empleado de lunes a viernes y calcula su pago semanal. Distingue dos tipos de empleado: el regular, que cobra tiempo y medio después de 40 horas, y el de contrato, que cobra todas las horas a tarifa normal. Permite corregir las horas de un día y guardar un resumen en un archivo de texto.

## Requisitos

- Python 3.10 o superior
- No usa librerías externas, no hay nada que instalar.

## Cómo ejecutarlo

```
python3 Programa_Personal_Evolutivo.py
```

## Opciones del programa

1. **Tipo de empleado:** 1 = Regular, 2 = Por contrato.
2. **Datos del empleado:** nombre y pago por hora (mínimo $8.50).
3. **Horas por día:** de lunes a viernes, entre 0 y 24 horas.
4. **Corrección opcional:** cambiar las horas de un día (0 = Lunes ... 4 = Viernes).
5. **Guardar resumen:** crea el archivo `resumen_semanal.txt`.

## Ejemplo de ejecución (datos ficticios)

```
Tipo de empleado (1=Regular, 2=Por contrato): 1
Nombre del empleado: Ana
Pago por hora ($): 12.50
Horas trabajadas el Lunes: 10
Horas trabajadas el Martes: 10
Horas trabajadas el Miercoles: 10
Horas trabajadas el Jueves: 10
Horas trabajadas el Viernes: 10
¿Deseas corregir las horas de algún día? (s/n): n


----- RESUMEN SEMANAL -----
Empleado: Ana
Pago por hora: $12.5

Horas por día:
Lunes: 6.0 horas
Martes: 6.0 horas
Miercoles: 6.0 horas
Jueves: 6.0 horas
Viernes: 6.0 horas

Total de horas: 30.0
No se alcanzaron las 40 horas regulares.
Pago por horas extra: $0
Pago total de la semana: $375.0
```

## Dónde está cada componente

| Archivo | Contenido |
|---|---|
| `Programa_Personal_Evolutivo.py` | Programa principal: `main()`, menú y presentación de resultados |
| `empleado.py` | Clases `Empleado` (base), `EmpleadoRegular` y `EmpleadoPorContrato`. Encapsulación con atributos privados y `@property`, herencia y polimorfismo en `calcular_pago()` |
| `registro_semanal.py` | Clase `RegistroSemanal`: encapsula la lista de horas por día (colección) |
| `validaciones.py` | Funciones de entrada segura con `try/except` |
| `archivos.py` | Guardado del resumen en archivo de texto |

## Seguridad y confiabilidad

| Riesgo | Medida |
|---|---|
| El usuario escribe letras o valores vacíos | `validaciones.py` repite la pregunta hasta recibir un dato válido |
| Horas negativas o mayores de 24, pago menor al mínimo | Validación en `RegistroSemanal` y en los setters de `Empleado` |
| Modificar datos internos sin control | Atributos privados y la lista de horas se entrega como copia |
| Falla al escribir el archivo | `try/except OSError` en `archivos.py`; el programa avisa y sigue |
| Datos sensibles en el repositorio | Solo datos ficticios, sin contraseñas ni claves; el archivo generado está en `.gitignore` |