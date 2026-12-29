"""Adaptador de demostración. Cada instancia vive en un solo proceso."""

from threading import Lock

from .aplicacion import Cambio, TallerInexistente
from .dominio import Taller


class TalleresEnMemoria:
    def __init__(self, inicial: Taller) -> None:
        self._talleres = {inicial.codigo: inicial}
        self._lock = Lock()

    def actualizar(self, codigo: str, cambio: Cambio) -> None:
        with self._lock:
            actual = self._talleres.get(codigo)
            if actual is None:
                raise TallerInexistente(codigo)
            nuevo = cambio(actual)
            if nuevo.codigo != codigo:
                raise ValueError("El cambio debe conservar la identidad del taller")
            self._talleres[codigo] = nuevo

    def consultar(self, codigo: str) -> Taller:
        with self._lock:
            return self._talleres[codigo]
