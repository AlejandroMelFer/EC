import math
import tkinter as tk
from tkinter import ttk


class Ventana:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Calculadora de descuento")
        self.ventana.geometry("520x400")

        self.opciones = {
            "General (21%)": 21,
            "Reducido (10%)": 10,
            "Superreducido (4%)": 4,
            "Exento (0%)": 0,
        }

        self.frame1 = ttk.Frame(self.ventana)
        self.frame1.pack(padx=10, pady=10)

        ttk.Label(self.frame1, text="IVA:").grid(
            row=0, column=0, padx=5, pady=5, sticky="w"
        )
        self.combo_box = ttk.Combobox(
            self.frame1, values=list(self.opciones.keys()), state="readonly"
        )
        self.combo_box.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.frame1, text="Precio en euros:").grid(
            row=1, column=0, padx=5, pady=5, sticky="w"
        )
        self.entrada_eur = ttk.Entry(self.frame1)
        self.entrada_eur.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.frame1, text="Porcentaje de descuento:").grid(
            row=2, column=0, padx=5, pady=5, sticky="w"
        )
        self.spinbox = tk.Spinbox(
            self.frame1, from_=0, to=100, increment=5, width=18
        )
        self.spinbox.grid(row=2, column=1, padx=5, pady=5)

        self.inc_iva = tk.BooleanVar()
        self.checkbutton = ttk.Checkbutton(
            self.frame1,
            text="El precio ya incluye IVA",
            variable=self.inc_iva,
        )
        self.checkbutton.grid(
            row=3, column=0, columnspan=2, padx=5, pady=5, sticky="w"
        )

        self.frame2 = ttk.Frame(self.ventana)
        self.frame2.pack(fill="x", padx=10, pady=(10, 0))
        self.frame2.columnconfigure((0, 1), weight=1, uniform="botones")

        self.boton_calcular = ttk.Button(
            self.frame2, text="Calcular", command=self.calcular
        )
        self.boton_calcular.grid(
            row=0, column=0, sticky="ew", padx=(0, 5)
        )

        self.boton_limpiar = ttk.Button(
            self.frame2, text="Limpiar", command=self.limpiar
        )
        self.boton_limpiar.grid(
            row=0, column=1, sticky="ew", padx=(5, 0)
        )

        ttk.Separator(self.frame2, orient="horizontal").grid(
            row=1, column=0, columnspan=2, sticky="ew", padx=5, pady=10
        )

        self.resultado = tk.StringVar()
        self.etiqueta_resultado = ttk.Label(
            self.frame2,
            textvariable=self.resultado,
            font="TkFixedFont",
            justify="left",
        )
        self.etiqueta_resultado.grid(
            row=2, column=0, columnspan=2, sticky="w", padx=5, pady=5
        )

        ttk.Sizegrip(self.ventana).pack(
            side="bottom", anchor="se", padx=3, pady=3
        )

    @staticmethod
    def _leer_numero(texto):
        return float(texto.strip().replace(",", "."))

    def calcular(self):
        texto_iva = self.combo_box.get()
        if texto_iva not in self.opciones:
            self._mostrar_error("No se ha seleccionado el tipo de IVA")
            return
        try:
            precio = self._leer_numero(self.entrada_eur.get())
        except ValueError:
            self._mostrar_error("El precio debe ser un número")
            return

        if not math.isfinite(precio):
            self._mostrar_error("El precio debe ser un número finito")
            return
        if precio < 0:
            self._mostrar_error("El precio no puede ser negativo")
            return

        try:
            descuento = self._leer_numero(self.spinbox.get())
        except ValueError:
            self._mostrar_error("El descuento debe ser un número")
            return

        if not math.isfinite(descuento):
            self._mostrar_error("El descuento debe ser un número finito")
            return
        if not 0 <= descuento <= 100:
            self._mostrar_error("El descuento debe estar entre 0 y 100")
            return

        porcentaje_iva = self.opciones[texto_iva]
        tipo_iva = porcentaje_iva / 100
        base = precio / (1 + tipo_iva) if self.inc_iva.get() else precio
        importe_descuento = base * descuento / 100
        base_con_descuento = base - importe_descuento
        importe_iva = base_con_descuento * tipo_iva
        total = base_con_descuento + importe_iva

        lineas = (
            ("Base imponible:", base),
            (f"Descuento aplicado ({descuento:g}%):", importe_descuento),
            ("Base con descuento:", base_con_descuento),
            (f"IVA ({porcentaje_iva}%):", importe_iva),
            ("TOTAL:", total),
        )
        self.resultado.set(
            "\n".join(
                f"{etiqueta:<32}{importe:>10.2f} €"
                for etiqueta, importe in lineas
            )
        )
        self.etiqueta_resultado.configure(foreground="black")

    def _mostrar_error(self, mensaje):
        self.resultado.set(mensaje)
        self.etiqueta_resultado.configure(foreground="red")

    def limpiar(self):
        self.combo_box.set("")
        self.entrada_eur.delete(0, tk.END)
        self.spinbox.delete(0, tk.END)
        self.spinbox.insert(0, "0")
        self.inc_iva.set(False)
        self.resultado.set("")
        self.etiqueta_resultado.configure(foreground="black")


if __name__ == "__main__":
    aplicacion = Ventana()
    aplicacion.ventana.mainloop()
