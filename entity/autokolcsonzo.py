class Autokolcsonzo:

    def __init__(self, nev: str):
        self._nev = nev
        self._autok = []

    @property
    def nev(self):
        return self._nev

    @property
    def autok(self):
        return self._autok
