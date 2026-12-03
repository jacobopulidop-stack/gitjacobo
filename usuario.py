class Usuario:
    """Representa los datos de un usuario."""

    def __init__(self, correo: str, contrasenia: str) -> None:
        self.__correo = correo
        self.__contrasenia = contrasenia

    @property
    def correo(self) -> str:
        """Devuelve el correo del usuario."""
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        """Actualiza el correo del usuario."""
        self.__correo = nuevo_correo

    @property
    def contrasenia(self) -> str:
        """Devuelve la contraseña del usuario."""
        return self.__contrasenia

    @contrasenia.setter
    def contrasenia(self, nueva_contrasenia: str) -> None:
        """Actualiza la contraseña del usuario."""
        self.__contrasenia = nueva_contrasenia

    def __str__(self) -> str:
        """Retorna una representación de texto amigable."""
        return f"Usuario: {self.__correo}"
