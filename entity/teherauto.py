from .auto import Auto

class Teherauto(Auto):

    def __init__(self, kategoria, rendszam: str, tipus: str, berleti_dij: int, max_teher_kg: int):
        super().__init__(kategoria, rendszam, tipus, berleti_dij)
        self._max_teher_kg = max_teher_kg

    # ---- getter ----
    @property
    def max_teher_kg(self):
        return self._max_teher_kg

    # ---- setter ----
    @max_teher_kg.setter
    def max_teher_kg(self, value):
        if value < 1:
            raise ValueError("A maximális teher legalább 1 kg legyen!")
        self._max_teher_kg = value

    def info(self):
        return (
            f"Teherautó - Rendszám: {self.rendszam}, "
            f"Típus: {self.tipus}, "
            f"Bérleti díj: {self.berleti_dij} Ft/nap, "
        )
