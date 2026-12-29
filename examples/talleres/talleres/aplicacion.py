"""La aplicación necesita actualizar un taller de forma indivisible."""

from collections.abc import Callable
from typing import Protocol

from .dominio import Taller


class TallerInexistente(Exception):
    """La referencia no identifica un taller disponible."""


Cambio = Callable[[Taller], Taller]


class Talleres(Protocol):
    def actualizar(self, codigo: str, cambio: Cambio) -> None:
        """Aplica el cambio sobre el estado actual de forma atómica.

        Si el taller no existe lanza TallerInexistente. Si la operación falla,
        conserva el estado anterior y propaga el error.
        """
        ...


def inscribir(talleres: Talleres, codigo: str, participante: str) -> None:
    """Terminar sin error confirma la inscripción, incluso si es un reintento."""
    talleres.actualizar(codigo, lambda taller: taller.inscribir(participante))
