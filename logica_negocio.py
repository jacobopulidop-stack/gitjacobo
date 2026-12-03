import csv
from pathlib import Path
from usuario import Usuario


class LogicaNegocio:
    """Comprueba las credenciales usando el archivo usuarios.csv."""

    def __init__(self) -> None:
        # El CSV se busca en la misma carpeta de este archivo.
        self.ruta_usuarios = Path(__file__).resolve().parent / "usuarios.csv"

    def verificar_credenciales(self, usuario_ingresado: Usuario) -> bool:
        """Lee usuarios.csv de forma segura y compara las credenciales."""
        if not self.ruta_usuarios.exists():
            return False

        try:
            # Gestor de contexto: el archivo se cierra automáticamente.
            with self.ruta_usuarios.open(
                mode="r", newline="", encoding="utf-8"
            ) as archivo:
                lector = csv.DictReader(archivo)

                # Comprobar que el CSV tenga las columnas esperadas.
                if not lector.fieldnames:
                    return False

                encabezados = [campo.strip().lower() for campo in lector.fieldnames]
                if "correo" not in encabezados or "contrasena" not in encabezados:
                    return False

                for fila in lector:
                    datos = {
                        (clave or "").strip().lower(): (valor or "").strip()
                        for clave, valor in fila.items()
                    }

                    correo_guardado = datos.get("correo", "")
                    contrasena_guardada = datos.get("contrasena", "")

                    if (
                        correo_guardado.lower() == usuario_ingresado.correo.strip().lower()
                        and contrasena_guardada == usuario_ingresado.contrasenia
                    ):
                        return True

        except (OSError, csv.Error, UnicodeError):
            return False

        return False
