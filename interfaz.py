import tkinter as tk
from tkinter import messagebox
from usuario import Usuario
from logica_negocio import LogicaNegocio


class VentanaLogin:
    """Ventana principal de la interfaz de inicio de sesión."""

    def __init__(self, raiz: tk.Tk) -> None:
        self.raiz = raiz
        self.logica = LogicaNegocio()

        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self.raiz.title("Inicio de sesión")
        self.raiz.geometry("400x300")
        self.raiz.resizable(False, False)
        self.raiz.configure(bg="#f1f4f8")

        self.construir_interfaz()

    def construir_interfaz(self) -> None:
        """Construye los controles de la ventana."""
        marco = tk.Frame(self.raiz, bg="white", padx=30, pady=25)
        marco.pack(expand=True, fill="both", padx=25, pady=25)

        titulo = tk.Label(
            marco, text="Iniciar sesión",
            font=("Arial", 20, "bold"), bg="white", fg="#17365d"
        )
        titulo.pack(pady=(0, 20))

        etiqueta_correo = tk.Label(
            marco, text="Correo electrónico",
            font=("Arial", 10), bg="white", anchor="w"
        )
        etiqueta_correo.pack(fill="x")

        self.txt_correo = tk.Entry(
            marco, textvariable=self.var_correo,
            font=("Arial", 11), relief="solid", bd=1
        )
        self.txt_correo.pack(fill="x", ipady=6, pady=(5, 12))

        etiqueta_contra = tk.Label(
            marco, text="Contraseña",
            font=("Arial", 10), bg="white", anchor="w"
        )
        etiqueta_contra.pack(fill="x")

        self.txt_contra = tk.Entry(
            marco, textvariable=self.var_contra,
            font=("Arial", 11), show="*", relief="solid", bd=1
        )
        self.txt_contra.pack(fill="x", ipady=6, pady=(5, 18))

        boton_ingresar = tk.Button(
            marco, text="Ingresar",
            font=("Arial", 11, "bold"),
            bg="#17365d", fg="white",
            activebackground="#244d7c", activeforeground="white",
            cursor="hand2", command=self.intentar_ingreso
        )
        boton_ingresar.pack(fill="x", ipady=7)

        self.raiz.bind("<Return>", lambda evento: self.intentar_ingreso())
        self.txt_correo.focus_set()

    def intentar_ingreso(self) -> None:
        """Captura los datos, valida los campos y consulta las credenciales."""
        correo = self.var_correo.get().strip()
        contrasenia = self.var_contra.get()

        if not correo or not contrasenia:
            messagebox.showwarning(
                "Campos incompletos",
                "Por favor, escribe el correo y la contraseña."
            )
            return

        if "@" not in correo or "." not in correo.split("@")[-1]:
            messagebox.showwarning(
                "Correo no válido",
                "Escribe un correo electrónico válido."
            )
            return

        usuario_ingresado = Usuario(correo, contrasenia)

        if self.logica.verificar_credenciales(usuario_ingresado):
            messagebox.showinfo(
                "Acceso correcto",
                f"¡Bienvenido!\n{usuario_ingresado.correo}"
            )
            self.var_contra.set("")
        else:
            messagebox.showerror(
                "Acceso denegado",
                "El correo o la contraseña son incorrectos."
            )
            self.var_contra.set("")
            self.txt_contra.focus_set()
