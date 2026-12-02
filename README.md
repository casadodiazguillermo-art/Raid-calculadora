# raid-calculadora

Calculadora en Python para el **Problema 1: Cuanto cabe y cuanto aguanta?** del modelo de examen de *Herramientas de Almacenamiento Big Data* (2026-27).

Dado un numero de discos, su tamano y la velocidad de escritura, calcula:

- los **TB utiles** de cada nivel de RAID;
- los **discos rotos que aguanta** con seguridad (y en el mejor caso);
- las **horas que tarda en rehacerse** un disco roto, con la cuenta escrita paso a paso.

## Un poco de teoria

Con `n` discos de `d` TB cada uno:

| Nivel | Como junta los discos | TB utiles | Roturas que aguanta seguro |
|---|---|---|---|
| RAID 0 | Reparte los datos sin copia | `n x d` | 0 |
| RAID 1 | Todos los discos en espejo | `d` | `n - 1` |
| RAID 5 | Reparte y anade una suma (paridad) | `(n - 1) x d` | 1 |
| RAID 6 | Reparte y anade dos sumas | `(n - 2) x d` | 2 |
| RAID 10 | Parejas en espejo, repartidas | `n x d / 2` | 1 (hasta `n / 2` si caen en parejas distintas) |

**Tiempo de reconstruccion:** `horas = tamano del disco en MB / velocidad en MB/s / 3.600`

**Por que RAID 6 con discos grandes?** Rehacer un disco de 10 TB tarda horas. Durante ese tiempo RAID 5 no aguanta ninguna otra rotura, y ademas hay que leer enteros todos los demas discos, asi que un error de lectura deja de ser raro. La segunda suma de RAID 6 cubre los dos riesgos.

> **Importante: RAID no es una copia de seguridad.** Si borras un fichero, el borrado tambien se copia en los demas discos. Para protegerte de eso sigue la regla 3-2-1: 3 copias, en 2 soportes distintos y 1 fuera.

## Como usarlo

Necesitas Python 3.9 o superior. No hay que instalar nada mas.

```bash
python raid.py
python raid.py --discos 4 --tamano 8 --velocidad 150
python raid.py --discos 6 --tamano 10 --nivel 5 --nivel 6
```

- El primero usa los datos del examen: 6 discos de 10 TB a 200 MB/s.
- El segundo usa tus propios numeros.
- El tercero muestra solo los niveles que elijas.

Salida con los datos del examen:

```text
RAID con 6 discos de 10 TB

Nivel     Cuenta             TB utiles  Aguanta seguro  Maximo
--------------------------------------------------------------
RAID 0    6 x 10                    60               0       0
RAID 5    (6 - 1) x 10              50               1       1
RAID 6    (6 - 2) x 10              40               2       2
RAID 10   6 x 10 / 2                30               1       3

Reconstruir un disco de 10 TB a 200 MB/s:
  Paso 1 - misma unidad: 10 TB = 10.000.000 MB
  Paso 2 - tamano / velocidad: 10.000.000 / 200 = 50.000 s
  Paso 3 - a horas: 50.000 / 3.600 = 13,9 horas

Mientras se reconstruye, RAID 5 no aguanta otra rotura; RAID 6 si (segunda suma).
```

## Pruebas

Las pruebas comprueban que el programa da los mismos resultados que la solucion del examen:

```bash
python -m unittest discover -s tests -v
```

## Estructura

- `raid.py`: funciones de calculo y programa de linea de comandos.
- `tests/test_raid.py`: pruebas con los numeros del examen.
- `requirements.txt`: vacio, porque solo usa la libreria estandar.
- `README.md`: este documento.

Equivalencias usadas (las del examen): 1 TB = 1.000 GB = 1.000.000 MB y 1 hora = 3.600 segundos.

## Autor

**Guillermo Casado Diaz**, estudiante de Herramientas de Almacenamiento Big Data (2026-27)

[LinkedIn](https://www.linkedin.com/in/guillermocasadodiaz)
