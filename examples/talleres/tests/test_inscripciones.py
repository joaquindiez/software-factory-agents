import unittest
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from talleres.aplicacion import TallerInexistente, inscribir
from talleres.dominio import SinPlazas, Taller
from talleres.memoria import TalleresEnMemoria


class ReglasDelTaller(unittest.TestCase):
    def test_ac1_una_plaza_libre_admite_una_inscripcion(self):
        inicial = Taller("A", 2)
        actualizado = inicial.inscribir("p1")
        self.assertEqual(actualizado.inscritos, {"p1"})
        self.assertEqual(inicial.inscritos, set())

    def test_ac2_repetir_con_aforo_completo_conserva_la_plaza(self):
        completo = Taller("A", 1).inscribir("p1")
        self.assertEqual(completo.inscribir("p1"), completo)

    def test_ac3_otra_persona_no_puede_superar_el_aforo(self):
        completo = Taller("A", 1).inscribir("p1")
        with self.assertRaises(SinPlazas):
            completo.inscribir("p2")

    def test_no_se_puede_construir_un_taller_invalido(self):
        for aforo in (0, -1, 2.5, True):
            with self.subTest(aforo=aforo), self.assertRaises(ValueError):
                Taller("A", aforo)
        with self.assertRaises(ValueError):
            Taller("A", 1, frozenset({"p1", "p2"}))


class InscripcionesEnMemoria(unittest.TestCase):
    def setUp(self):
        self.talleres = TalleresEnMemoria(Taller("A", 1))

    def test_ac2_dos_peticiones_de_la_misma_persona_confirman_una_plaza(self):
        inscribir(self.talleres, "A", "p1")
        inscribir(self.talleres, "A", "p1")
        self.assertEqual(self.talleres.consultar("A").inscritos, {"p1"})

    def test_ac3_el_rechazo_no_cambia_el_estado(self):
        inscribir(self.talleres, "A", "p1")
        with self.assertRaises(SinPlazas):
            inscribir(self.talleres, "A", "p2")
        self.assertEqual(self.talleres.consultar("A").inscritos, {"p1"})

    def test_ac4_dos_personas_compiten_por_la_ultima_plaza(self):
        inicio = Barrier(2, timeout=5)

        def solicitar(persona):
            inicio.wait()
            try:
                inscribir(self.talleres, "A", persona)
                return persona
            except SinPlazas:
                return None

        with ThreadPoolExecutor(max_workers=2) as grupo:
            respuestas = list(grupo.map(solicitar, ["p1", "p2"]))

        self.assertEqual(respuestas.count(None), 1)
        ganadores = set(respuestas) - {None}
        self.assertEqual(self.talleres.consultar("A").inscritos, ganadores)

    def test_un_taller_desconocido_no_es_un_taller_lleno(self):
        with self.assertRaises(TallerInexistente):
            inscribir(self.talleres, "B", "p1")

    def test_no_se_puede_cambiar_la_identidad(self):
        with self.assertRaises(ValueError):
            self.talleres.actualizar("A", lambda actual: Taller("B", actual.aforo))
        self.assertEqual(self.talleres.consultar("A").codigo, "A")
