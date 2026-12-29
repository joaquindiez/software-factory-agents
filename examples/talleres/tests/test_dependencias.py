"""Regresión de los límites de este ejemplo, con importaciones estáticas."""

import ast
import unittest
from pathlib import Path


class Dependencias(unittest.TestCase):
    def test_las_capas_internas_solo_importan_lo_que_necesitan(self):
        raiz = Path(__file__).resolve().parents[1] / "talleres"
        permitidos = {
            "dominio.py": {"dataclasses"},
            "aplicacion.py": {"collections.abc", "typing", ".dominio"},
        }
        for archivo, modulos in permitidos.items():
            arbol = ast.parse((raiz / archivo).read_text(encoding="utf-8"))
            for nodo in ast.walk(arbol):
                if isinstance(nodo, ast.Import):
                    usados = {item.name for item in nodo.names}
                elif isinstance(nodo, ast.ImportFrom):
                    usados = {"." * nodo.level + (nodo.module or "")}
                else:
                    continue
                self.assertFalse(usados - modulos, (archivo, usados - modulos))
