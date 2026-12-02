"""Calculadora de RAID.

Responde a las dos preguntas del Problema 1 del examen:
  * ¿Cuánto cabe?      -> TB útiles según el nivel de RAID.
  * ¿Cuánto aguanta?   -> discos rotos que soporta con seguridad,
                          y cuántas horas tarda en rehacerse un disco.

Equivalencias del examen: 1 TB = 1.000.000 MB y 1 hora = 3.600 s.

Uso:
    python raid.py --discos 6 --tamano 10 --velocidad 200
    python raid.py --discos 4 --tamano 8 --nivel 5
"""

import argparse

MB_POR_TB = 1_000_000
SEGUNDOS_POR_HORA = 3_600

# nivel -> (descripción corta, mínimo de discos)
NIVELES = {
    0: ("repartidos, sin copia", 2),
    1: ("todos en espejo", 2),
    5: ("una suma (paridad)", 3),
    6: ("dos sumas (paridad doble)", 4),
    10: ("espejos repartidos", 4),
}


def comprobar(nivel: int, discos: int) -> None:
    """Lanza ValueError si la combinación nivel/discos no tiene sentido."""
    if nivel not in NIVELES:
        raise ValueError(f"Nivel de RAID no soportado: {nivel}. Usa uno de {sorted(NIVELES)}")
    minimo = NIVELES[nivel][1]
    if discos < minimo:
        raise ValueError(f"RAID {nivel} necesita al menos {minimo} discos (hay {discos})")
    if nivel == 10 and discos % 2 != 0:
        raise ValueError("RAID 10 necesita un número par de discos")


def capacidad_util(nivel: int, discos: int, tamano_tb: float) -> float:
    """TB que se pueden usar de verdad."""
    comprobar(nivel, discos)
    if nivel == 0:
        return discos * tamano_tb             # todo se aprovecha
    if nivel == 1:
        return tamano_tb                      # todos guardan lo mismo
    if nivel == 5:
        return (discos - 1) * tamano_tb       # un disco se gasta en la suma
    if nivel == 6:
        return (discos - 2) * tamano_tb       # dos discos se gastan en las sumas
    return discos * tamano_tb / 2             # RAID 10: la mitad son espejos


def cuenta_capacidad(nivel: int, discos: int, tamano_tb: float) -> str:
    """La cuenta escrita, tal como se pide en el examen."""
    t = _num(tamano_tb)
    return {
        0: f"{discos} x {t}",
        1: f"{t} (todos iguales)",
        5: f"({discos} - 1) x {t}",
        6: f"({discos} - 2) x {t}",
        10: f"{discos} x {t} / 2",
    }[nivel]


def roturas_seguras(nivel: int, discos: int) -> int:
    """Discos que pueden romperse SEGURO sin perder datos, caigan donde caigan."""
    comprobar(nivel, discos)
    return {0: 0, 1: discos - 1, 5: 1, 6: 2, 10: 1}[nivel]


def roturas_maximas(nivel: int, discos: int) -> int:
    """Mejor caso: en RAID 10 aguanta una rotura por pareja si caen en parejas distintas."""
    comprobar(nivel, discos)
    if nivel == 10:
        return discos // 2
    return roturas_seguras(nivel, discos)


def horas_reconstruccion(tamano_tb: float, velocidad_mb_s: float) -> float:
    """Horas mínimas para reescribir un disco entero a una velocidad dada."""
    if velocidad_mb_s <= 0:
        raise ValueError("La velocidad tiene que ser mayor que 0")
    segundos = tamano_tb * MB_POR_TB / velocidad_mb_s
    return segundos / SEGUNDOS_POR_HORA


def _num(x: float) -> str:
    """Formato español: 13.9 -> '13,9'; 10.0 -> '10'; 10000000 -> '10.000.000'."""
    if float(x).is_integer():
        return f"{int(x):,}".replace(",", ".")
    entero, dec = f"{x:,.1f}".split(".")
    return entero.replace(",", ".") + "," + dec


def informe(discos: int, tamano_tb: float, velocidad_mb_s: float, niveles=None) -> str:
    niveles = niveles or [0, 5, 6, 10]
    lineas = [f"RAID con {discos} discos de {_num(tamano_tb)} TB", ""]
    cab = f"{'Nivel':<10}{'Cuenta':<18}{'TB útiles':>10}{'Aguanta seguro':>16}{'Máximo':>8}"
    lineas += [cab, "-" * len(cab)]
    for n in niveles:
        try:
            util = capacidad_util(n, discos, tamano_tb)
        except ValueError as e:
            lineas.append(f"RAID {n:<5} no aplicable: {e}")
            continue
        lineas.append(
            f"RAID {n:<5}{cuenta_capacidad(n, discos, tamano_tb):<18}{_num(util):>10}"
            f"{roturas_seguras(n, discos):>16}{roturas_maximas(n, discos):>8}"
        )

    mb = tamano_tb * MB_POR_TB
    seg = mb / velocidad_mb_s
    horas = horas_reconstruccion(tamano_tb, velocidad_mb_s)
    lineas += [
        "",
        f"Reconstruir un disco de {_num(tamano_tb)} TB a {_num(velocidad_mb_s)} MB/s:",
        f"  Paso 1 - misma unidad: {_num(tamano_tb)} TB = {_num(mb)} MB",
        f"  Paso 2 - tamaño / velocidad: {_num(mb)} / {_num(velocidad_mb_s)} = {_num(seg)} s",
        f"  Paso 3 - a horas: {_num(seg)} / 3.600 = {_num(horas)} horas",
        "",
        "Mientras se reconstruye, RAID 5 no aguanta otra rotura; RAID 6 sí (segunda suma).",
    ]
    return "\n".join(lineas)


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description="Calculadora de capacidad y tolerancia de RAID")
    p.add_argument("--discos", type=int, default=6, help="número de discos (por defecto 6)")
    p.add_argument("--tamano", type=float, default=10, help="TB de cada disco (por defecto 10)")
    p.add_argument("--velocidad", type=float, default=200, help="MB/s al reconstruir (por defecto 200)")
    p.add_argument("--nivel", type=int, action="append", choices=sorted(NIVELES),
                   help="nivel de RAID a mostrar; se puede repetir. Por defecto 0, 5, 6 y 10")
    args = p.parse_args(argv)
    print(informe(args.discos, args.tamano, args.velocidad, args.nivel))


if __name__ == "__main__":
    main()
