# raid-calculadora

Calculadora en Python para el **Problema 1 · ¿Cuánto cabe y cuánto aguanta?** del modelo de examen de *Herramientas de Almacenamiento Big Data* (2026-27).

Dado un número de discos, su tamaño y la velocidad de escritura, calcula:

- los **TB útiles** de cada nivel de RAID;
- los **discos rotos que aguanta** con seguridad (y en el mejor caso);
- las **horas que tarda en rehacerse** un disco roto, con la cuenta escrita paso a paso.

## Un poco de teoría

| Nivel | Cómo junta los discos | TB útiles (n discos de d TB) | Roturas que aguanta seguro |
|---|---|---|---|
| RAID 0 | Reparte los datos sin copia | n · d | 0 |
| RAID 1 | Todos los discos en espejo | d | n − 1 |
| RAID 5 | Reparte + una suma (paridad) | (n − 1) · d | 1 |
| RAID 6 | Reparte + dos sumas | (n − 2) · d | 2 |
| RAID 10 | Parejas en espejo, repartidas | n · d ÷ 2 | 1 (hasta n ÷ 2 si caen en parejas distintas) |

**Tiempo de reconstrucción** = tamaño del disco (MB) ÷ velocidad (MB/s) ÷ 3.600 → horas.

**¿Por qué RAID 6 con discos grandes?** Rehacer un disco de 10 TB tarda horas. Durante ese tiempo RAID 5 no aguanta ninguna otra rotura, y además hay que leer enteros todos los demás discos, así que un error de lectura deja de ser raro. La segunda suma de RAID 6 cubre los dos riesgos.

> ⚠️ **RAID no es una copia de seguridad.** Si borras un fichero, el borrado también se copia en los demás discos. Para protegerte de eso sigue la regla 3-2-1: 3 copias, en 2 soportes distintos y 1 fuera.

## Cómo usarlo

Necesitas Python 3.9 o superior. No hay que instalar nada más.

```bash
python raid.py                                   # los datos del examen: 6 discos de 10 TB a 200 MB/s
python raid.py --discos 4 --tamano 8 --velocidad 150
python raid.py --discos 6 --tamano 10 --nivel 5 --nivel 6
```

Salida con los datos del examen:

```text
RAID con 6 discos de 10 TB

Nivel     Cuenta             TB útiles  Aguanta seguro  Máximo
--------------------------------------------------------------
RAID 0    6 × 10                    60               0       0
RAID 5    (6 − 1) × 10              50               1       1
RAID 6    (6 − 2) × 10              40               2       2
RAID 10   6 × 10 ÷ 2                30               1       3

Reconstruir un disco de 10 TB a 200 MB/s:
  Paso 1 · misma unidad: 10 TB = 10.000.000 MB
  Paso 2 · tamaño ÷ velocidad: 10.000.000 ÷ 200 = 50.000 s
  Paso 3 · a horas: 50.000 ÷ 3.600 = 13,9 horas

Mientras se reconstruye, RAID 5 no aguanta otra rotura; RAID 6 sí (segunda suma).
```

## Pruebas

Las pruebas comprueban que el programa da los mismos resultados que la solución del examen:

```bash
python -m unittest discover -s tests -v
```

## Estructura

```text
raid-calculadora/
├── raid.py            # funciones de cálculo y programa de línea de comandos
├── tests/
│   └── test_raid.py   # pruebas con los números del examen
├── requirements.txt   # vacío: solo usa la librería estándar
└── README.md
```

Equivalencias usadas (las del examen): 1 TB = 1.000 GB = 1.000.000 MB y 1 hora = 3.600 segundos.

## Autor

**Guillermo Casado Diaz**, estudiante de Herramientas de Almacenamiento Big Data (2026-27)  
[LinkedIn](https://www.linkedin.com/in/guillermocasadodiaz)
