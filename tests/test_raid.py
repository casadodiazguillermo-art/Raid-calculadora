"""Pruebas con los numeros del Problema 1 del examen (6 discos de 10 TB, 200 MB/s)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import raid  # noqa: E402


class TablaDelExamen(unittest.TestCase):
    def test_tb_utiles(self):
        self.assertEqual(raid.capacidad_util(0, 6, 10), 60)
        self.assertEqual(raid.capacidad_util(5, 6, 10), 50)
        self.assertEqual(raid.capacidad_util(6, 6, 10), 40)
        self.assertEqual(raid.capacidad_util(10, 6, 10), 30)

    def test_roturas_seguras(self):
        self.assertEqual(raid.roturas_seguras(0, 6), 0)
        self.assertEqual(raid.roturas_seguras(5, 6), 1)
        self.assertEqual(raid.roturas_seguras(6, 6), 2)
        self.assertEqual(raid.roturas_seguras(10, 6), 1)

    def test_raid10_hasta_tres_si_caen_en_parejas_distintas(self):
        self.assertEqual(raid.roturas_maximas(10, 6), 3)


class Reconstruccion(unittest.TestCase):
    def test_diez_tb_a_200_mb_s_son_unas_14_horas(self):
        # 10.000.000 MB / 200 = 50.000 s / 3.600 = 13,9 h
        self.assertAlmostEqual(raid.horas_reconstruccion(10, 200), 13.89, places=2)

    def test_velocidad_cero_no_vale(self):
        with self.assertRaises(ValueError):
            raid.horas_reconstruccion(10, 0)


class CombinacionesImposibles(unittest.TestCase):
    def test_raid5_necesita_tres_discos(self):
        with self.assertRaises(ValueError):
            raid.capacidad_util(5, 2, 10)

    def test_raid10_necesita_numero_par(self):
        with self.assertRaises(ValueError):
            raid.capacidad_util(10, 5, 10)


class Formato(unittest.TestCase):
    def test_numeros_en_formato_espanol(self):
        self.assertEqual(raid._num(10_000_000), "10.000.000")
        self.assertEqual(raid._num(13.888), "13,9")


if __name__ == "__main__":
    unittest.main()
