import tkinter as tk
from interfaz import VentanaLogin


def main() -> None:
    """Arranca la ventana y el ciclo principal del programa."""
    raiz = tk.Tk()
    VentanaLogin(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
