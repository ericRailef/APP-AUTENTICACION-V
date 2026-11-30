import hashlib
import secrets
import hmac


class Usuario:
    """
    Representa a un usuario registrado.
    La contraseña nunca se guarda en texto plano:
    se almacena un Salt y el hash derivado de la contraseña.
    """

    # Número de iteraciones de PBKDF2.
    # Es un valor de referencia para este ejercicio académico.
    ITERACIONES = 600_000

    def __init__(self, nombre, correo, password):
        self.nombre = nombre
        self.correo = correo

        # Salt aleatorio y único para este usuario.
        # Secreto no es la contraseña: se almacena junto al hash.
        self.__salt = secrets.token_bytes(16)

        # Guardamos únicamente el resultado derivado.
        self.__password_hash = self.generar_hash(password)

    def generar_hash(self, password):
        """
        Deriva un hash usando PBKDF2-HMAC-SHA256.
        La contraseña se convierte a bytes antes del cálculo.
        """
        password_bytes = password.encode("utf-8")

        return hashlib.pbkdf2_hmac(
            "sha256",              # Función hash subyacente
            password_bytes,        # Contraseña en bytes
            self.__salt,           # Salt único del usuario
            self.ITERACIONES       # Costo computacional
        )

    def verificar_password(self, password):
        """
        Calcula el hash de la contraseña ingresada y lo compara
        con el hash almacenado. No intenta recuperar la original.
        """
        nuevo_hash = self.generar_hash(password)

        # Comparación diseñada para reducir filtraciones por tiempo.
        return hmac.compare_digest(
            self.__password_hash,
            nuevo_hash
        )

    def cambiar_password(self, nueva_password):
        """
        Al cambiar la contraseña se genera un Salt nuevo
        y se deriva un hash nuevo.
        """
        self.__salt = secrets.token_bytes(16)
        self.__password_hash = self.generar_hash(nueva_password)

    def mostrar_datos(self):
        """Muestra información pública, nunca la contraseña ni el hash."""
        print("\n--- DATOS DEL USUARIO ---")
        print("Nombre:", self.nombre)
        print("Correo:", self.correo)
        print("Contraseña: ********")
