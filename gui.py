import tkinter as tk
from tkinter import ttk, messagebox

from entity.szemelyauto import Szemelyauto


class AutokolcsonzoGUI:
    def __init__(self, jarmuvek, foglalt_jarmuvek, title: str):
        self.jarmuvek = jarmuvek
        self.foglalt_jarmuvek = foglalt_jarmuvek

        self.root = tk.Tk()
        self.root.title(title)

        self._build_main_window()

    def _build_main_window(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill="both", expand=True)

        foglalasaim_button = ttk.Button(frame, text="Foglalásaim", command=self._mutasd_foglalasaim)
        foglalasaim_button.grid(row=0, column=0, sticky="w", pady=(0, 10))

        # elérhető járművek táblázat
        columns = ("kategoria", "rendszam", "tipus", "berleti_dij", "extra", "foglalas")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        tree.heading("kategoria", text="Kategória")
        tree.heading("rendszam", text="Rendszám")
        tree.heading("tipus", text="Modell")
        tree.heading("berleti_dij", text="Bérleti díj (Ft/nap)")
        tree.heading("extra", text="Extra")
        tree.heading("foglalas", text="Művelet")

        tree.column("kategoria", width=130)
        tree.column("rendszam", width=100)
        tree.column("tipus", width=150)
        tree.column("berleti_dij", width=120)
        tree.column("extra", width=160)
        tree.column("foglalas", width=100, anchor="center")

        tree.grid(row=1, column=0, columnspan=3, sticky="nsew")

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=1, column=3, sticky="ns")

        frame.grid_rowconfigure(1, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        self.main_frame = frame
        self.tree = tree
        self.id_to_auto = {}

        self.tree.bind("<Button-1>", self._on_fo_table_click)

        self._frissit_fo_tabla()

    def _frissit_fo_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.id_to_auto.clear()

        for auto in self.jarmuvek:
            kategoria = auto.kategoria
            if isinstance(auto, Szemelyauto):
                extra = f"Ülések: {auto.ulohelyek}"
            else:
                extra = f"Max. teher: {auto.max_teher_kg} kg"

            row_id = self.tree.insert(
                "",
                "end",
                values=(kategoria, auto.rendszam, auto.tipus, auto.berleti_dij, extra, "Foglalás")
            )
            self.id_to_auto[row_id] = auto

    def _on_fo_table_click(self, event):
        region = self.tree.identify_region(event.x, event.y)
        if region != "cell":
            return

        row_id = self.tree.identify_row(event.y)
        col_id = self.tree.identify_column(event.x)

        if col_id == "#6" and row_id in self.id_to_auto:
            auto = self.id_to_auto[row_id]

            messagebox.showinfo(
                "Foglalás",
                f"A jármű foglalásra került:\n\n{auto.info()}\n\nBérleti díj: {auto.berleti_dij}"
            )

            if auto not in self.foglalt_jarmuvek:
                self.foglalt_jarmuvek.append(auto)

            if auto in self.jarmuvek:
                self.jarmuvek.remove(auto)

            self._frissit_fo_tabla()

    # foglalásaink táblázat

    def _mutasd_foglalasaim(self):
        if not self.foglalt_jarmuvek:
            messagebox.showinfo("Foglalásaim", "Nincs foglalt járműved.")
            return

        win = tk.Toplevel(self.root)
        win.title("Foglalásaim")

        inner = ttk.Frame(win, padding=10)
        inner.pack(fill="both", expand=True)

        cols = ("kategoria", "rendszam", "tipus", "berleti_dij", "extra", "lemondas")
        foglalas_tree = ttk.Treeview(inner, columns=cols, show="headings", height=10)

        foglalas_tree.heading("kategoria", text="Kategória")
        foglalas_tree.heading("rendszam", text="Rendszám")
        foglalas_tree.heading("tipus", text="Modell")
        foglalas_tree.heading("berleti_dij", text="Bérleti díj (Ft/nap)")
        foglalas_tree.heading("extra", text="Extra")
        foglalas_tree.heading("lemondas", text="Művelet")

        foglalas_tree.column("kategoria", width=130)
        foglalas_tree.column("rendszam", width=100)
        foglalas_tree.column("tipus", width=150)
        foglalas_tree.column("berleti_dij", width=120)
        foglalas_tree.column("extra", width=160)
        foglalas_tree.column("lemondas", width=100, anchor="center")

        foglalas_tree.pack(side="left", fill="both", expand=True)

        sb = ttk.Scrollbar(inner, orient="vertical", command=foglalas_tree.yview)
        foglalas_tree.configure(yscroll=sb.set)
        sb.pack(side="right", fill="y")

        foglalas_id_to_auto = {}

        def frissit_foglalas_tabla():
            for item in foglalas_tree.get_children():
                foglalas_tree.delete(item)
            foglalas_id_to_auto.clear()

            for auto in self.foglalt_jarmuvek:
                kategoria = auto.kategoria
                if isinstance(auto, Szemelyauto):
                    extra = f"Ülések: {auto.ulohelyek}"
                else:
                    extra = f"Max. teher: {auto.max_teher_kg} kg"

                rid = foglalas_tree.insert(
                    "",
                    "end",
                    values=(kategoria, auto.rendszam, auto.tipus, auto.berleti_dij, extra, "Lemondás")
                )
                foglalas_id_to_auto[rid] = auto

        def on_foglalas_tree_click(event):
            region = foglalas_tree.identify_region(event.x, event.y)
            if region != "cell":
                return

            row_id = foglalas_tree.identify_row(event.y)
            col_id = foglalas_tree.identify_column(event.x)

            if col_id == "#6" and row_id in foglalas_id_to_auto:
                auto = foglalas_id_to_auto[row_id]

                messagebox.showinfo(
                    "Lemondás",
                    f"A foglalás lemondásra került erre a járműre:\n\n{auto.info()}"
                )

                if auto in self.foglalt_jarmuvek:
                    self.foglalt_jarmuvek.remove(auto)

                if auto not in self.jarmuvek:
                    self.jarmuvek.append(auto)

                frissit_foglalas_tabla()
                self._frissit_fo_tabla()

        foglalas_tree.bind("<Button-1>", on_foglalas_tree_click)

        frissit_foglalas_tabla()

        win.transient(self.root)
        win.grab_set()

    def run(self):
        self.root.mainloop()
