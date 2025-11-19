from .auto import Auto

class Szemelyauto(Auto):

    def __init__(self, kategoria: str, rendszam: str, tipus: str, berleti_dij: int, ulohelyek: int):
        super().__init__(kategoria, rendszam, tipus, berleti_dij)
        self.ulohelyek = ulohelyek

    @property
    def ulohelyek(self):
        return self._ulohelyek

    @ulohelyek.setter
    def ulohelyek(self, value):
        if value < 1:
            raise ValueError("Az ülések száma legalább 1 legyen!")
        self._ulohelyek = value

    def info(self):
        return (
            f"Személyautó - Rendszám: {self.rendszam}, "
            f"Típus: {self.tipus}, "
            f"Bérleti díj: {self.berleti_dij} Ft/nap, "
            f"Ülések száma: {self.ulohelyek}"
        )