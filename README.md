# Autókölcsönző alkalmazás
Feladat: https://github.com/hipszkij/gde_oop_2025_tavoktatas_2/blob/main/Kotelezofeladat/A_feladat.md

### python verzió - 3.14

### Működés
main eljárást indítva megjelenik egy frame, ami 2 ui elemet tartalmaz:
- Foglalásaim button - rákattintva egy táblázat jelenik meg az aktuális foglalásaimmal. Műveletek oszlopában található "Lemondás" gombra kattintva, lemondásra kerül a bérelt jármű
- Táblázat - felsoroljuk benne azokat a járműveket amelyek bérelhetők. A művelet oszlopban található "Bérlés" gombra kattintva foglaljuk le a járművet
Minden esetben frissítésre kerülnek a táblázatok, tehát pl egy lemondást követően, frissül az aktuális foglalás és a bérelhető járművek táblázat is.

### Struktúra leírása
- main.py - tartalmazza a járművek létrehozását, majd eloszva az Autokolcsonzo és Berles osztály között, tesztelhető állapotba kerül az alkalmazás
- entity könyvtár: iparági standardnak megfelelően tartalmazza az alkalmazás során használt entitásokat, modelleket
- gui.py - felhasználói felülethez tartozó kompeneseket tartalmazza