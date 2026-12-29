"""El taller decide si admite otra inscripción."""

from dataclasses import dataclass, replace


class SinPlazas(Exception):
    """Otra persona ocupa ya la última plaza."""


@dataclass(frozen=True)
class Taller:
    codigo: str
    aforo: int
    inscritos: frozenset[str] = frozenset()

    def __post_init__(self) -> None:
        if not isinstance(self.inscritos, frozenset):
            raise TypeError("El conjunto de inscritos debe ser inmutable")
        if type(self.aforo) is not int or self.aforo <= 0:
            raise ValueError("El aforo debe ser un entero positivo")
        if len(self.inscritos) > self.aforo:
            raise ValueError("Hay más inscripciones que plazas")

    def inscribir(self, participante: str) -> "Taller":
        # El reintento conserva la plaza incluso si el taller acaba de llenarse.
        if participante in self.inscritos:
            return self
        if len(self.inscritos) == self.aforo:
            raise SinPlazas(self.codigo)
        return replace(self, inscritos=self.inscritos | {participante})
