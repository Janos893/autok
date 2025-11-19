from entity.autokolcsonzo import Autokolcsonzo
from entity.berles import Berles
from entity.szemelyauto import Szemelyauto
from entity.teherauto import Teherauto

from gui import AutokolcsonzoGUI


def main():

    # létrehozzuk a kezdő adatokat
    s1 = Szemelyauto("Személyautó", "ABC-001", "Toyota Corolla", 12000, 5)
    s2 = Szemelyauto("Személyautó", "ABC-002", "Skoda Octavia", 18000, 5)
    s3 = Szemelyauto("Személyautó", "ABC-003", "Skoda SuperB", 20000, 5)
    s4 = Szemelyauto("Személyautó", "ABC-004", "Suzuki S-Cross", 13000, 5)
    t1 = Teherauto("Teherautó", "XYZ-001", "Volkswagen Caddy", 18000, 3500)
    t2 = Teherauto("Teherautó", "XYZ-002", "Citroen Berlingo", 19000, 3500)
    t3 = Teherauto("Teherautó", "XYZ-003", "Mercedes Sprinter", 20000, 3800)

    # eltároljuk a bérelhető listában a kezdő adataink egy részét
    autokolcsonzo = Autokolcsonzo("GDE Autókölcsönző")
    autokolcsonzo.autok.append(s1)
    autokolcsonzo.autok.append(s2)
    autokolcsonzo.autok.append(t1)

    # eltároljuk a folglásaink listában a kezdő adatok egy részét
    berelt_autok = Berles()
    berelt_autok.autok.append(s3)
    berelt_autok.autok.append(s4)
    berelt_autok.autok.append(t2)
    berelt_autok.autok.append(t3)

    gui = AutokolcsonzoGUI(autokolcsonzo.autok, berelt_autok.autok, autokolcsonzo.nev)
    gui.run()


if __name__ == "__main__":
    main()
