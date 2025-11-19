from abc import ABC, abstractmethod

class Auto(ABC):

    def __init__(self, kategoria: str, rendszam: str, tipus: str, berleti_dij: int):
        self.kategoria = kategoria
        self.rendszam = rendszam
        self.tipus = tipus
        self.berleti_dij = berleti_dij

    @property
    def kategoria(self):
        return self._kategoria

    @kategoria.setter
    def kategoria(self, uj_ertek):
        self._kategoria = uj_ertek

    @property
    def rendszam(self):
        return self._rendszam

    @rendszam.setter
    def rendszam(self, uj_ertek):
        if len(uj_ertek) < 3:
            raise ValueError("A rendszám túl rövid!")
        self._rendszam = uj_ertek

    @property
    def tipus(self):
        return self._tipus

    @tipus.setter
    def tipus(self, uj_ertek):
        self._tipus = uj_ertek

    @property
    def berleti_dij(self):
        return self._berleti_dij

    @berleti_dij.setter
    def berleti_dij(self, value):
        if value < 0:
            raise ValueError("A bérleti díj nem lehet negatív!")
        self._berleti_dij = value

    @abstractmethod
    def info(self):
        pass