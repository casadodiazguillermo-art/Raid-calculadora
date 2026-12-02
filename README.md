# raid-calculadora

[![Pruebas](https://github.com/casadodiazguillermo-art/Raid-calculadora/actions/workflows/tests.yml/badge.svg)](https://github.com/casadodiazguillermo-art/Raid-calculadora/actions/workflows/tests.yml)

Calculadora en Python para el **Problema 1: ¿Cuánto cabe y cuánto aguanta?** del modelo de examen de *Herramientas de Almacenamiento Big Data* (2026-27).

Dado un número de discos, su tamaño y la velocidad de escritura, calcula:

- los **TB útiles** de cada nivel de RAID;
- los **discos rotos que aguanta** con seguridad (y en el mejor caso);
- las **horas que tarda en rehacerse** un disco roto, con la cuenta escrita paso a paso.

## Enunciado

Una oficina compra un NAS con **6 discos de 10 TB**.

- **a)** Para RAID 0, RAID 5, RAID 6 y RAID 10, ¿cuántos TB útiles quedan y cuántos discos rotos aguanta con seguridad?
- **b)** Se rompe un disco. Rehacerlo exige escribir 10 TB a 200 MB/s. ¿Cuántas horas tarda, como mínimo?
- **c)** ¿Por qué con discos tan grandes se prefiere RAID 6 a RAID 5?

## Un poco de teoría

Con `n` discos de `d` TB cada uno:

| Nivel | Cómo junta los discos | TB útiles | Roturas que aguanta seguro |
|---|---|---|---|
| RAID 0 | Reparte los datos sin copia | `n x d` | 0 |
| RAID 1 | Todos los discos en espejo | `d` | `n - 1` |
| RAID 5 | Reparte y añade una suma (paridad) | `(n - 1) x d` | 1 |
| RAID 6 | Reparte y añade dos sumas | `(n - 2) x d` | 2 |
| RAID 10 | Parejas en espejo, repartidas | `n x d / 2` | 1 (hasta `n / 2` si caen en parejas distintas) |

**Tiempo de reconstrucción:** `horas = tamaño del disco en MB / velocidad en MB/s / 3.600`

**¿Por qué RAID 6 con discos grandes?** Rehacer un disco de 10 TB tarda horas. Durante ese tiempo RAID 5 no aguanta ninguna otra rotura, y además hay que leer enteros todos los demás discos, así que un error de lectura deja de ser raro. La segunda suma de RAID 6 cubre los dos riesgos.

> **Importante: RAID no es una copia de seguridad.** Si borras un fichero, el borrado también se copia en los demás discos. Para protegerte de eso sigue la regla 3-2-1: 3 copias, en 2 soportes distintos y 1 fuera.

## Cómo usarlo

Necesitas Python 3.10 o superior. No hay que instalar nada más.

```bash
python raid.py
python raid.py --discos 4 --tamano 8 --velocidad 150
python raid.py --discos 6 --tamano 10 --nivel 5 --nivel 6
```

- El primero usa los datos del examen: 6 discos de 10 TB a 200 MB/s.
- El segundo usa tus propios números.
- El tercero muestra solo los niveles que elijas.

Salida con los datos del examen:

```text
RAID con 6 discos de 10 TB

Nivel     Cuenta             TB útiles  Aguanta seguro  Máximo
--------------------------------------------------------------
RAID 0    6 x 10                    60               0       0
RAID 5    (6 - 1) x 10              50               1       1
RAID 6    (6 - 2) x 10              40               2       2
RAID 10   6 x 10 / 2                30               1       3

Reconstruir un disco de 10 TB a 200 MB/s:
  Paso 1 - misma unidad: 10 TB = 10.000.000 MB
  Paso 2 - tamaño / velocidad: 10.000.000 / 200 = 50.000 s
  Paso 3 - a horas: 50.000 / 3.600 = 13,9 horas

Mientras se reconstruye, RAID 5 no aguanta otra rotura; RAID 6 sí (segunda suma).
```

## Pruebas

Las pruebas comprueban que el programa da los mismos resultados que la solución del examen:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions las ejecuta automáticamente cada vez que se sube un cambio, con Python 3.10 y 3.13. La insignia de arriba muestra el resultado de la última ejecución.

## Estructura

- `raid.py`: funciones de cálculo y programa de línea de comandos.
- `tests/test_raid.py`: pruebas con los números del examen.
- `.github/workflows/tests.yml`: ejecución automática de las pruebas en GitHub.
- `requirements.txt`: vacío, porque solo usa la librería estándar.
- `LICENSE`: licencia MIT.
- `README.md`: este documento.

Equivalencias usadas (las del examen): 1 TB = 1.000 GB = 1.000.000 MB y 1 hora = 3.600 segundos.

## Licencia

Este proyecto se distribuye bajo la licencia MIT. Consulta el fichero [LICENSE](LICENSE).

## Autor

**Guillermo Casado Díaz**, estudiante de Herramientas de Almacenamiento Big Data (2026-27)

[LinkedIn](https://www.linkedin.com/in/guillermocasadodiaz)
