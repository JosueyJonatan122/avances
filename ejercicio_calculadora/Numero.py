class Numero:
    def __init__(self, numero):
        self.numero = numero
    def get_numero(self):
        return self.numero

    def set_numero(self, nuevo_numero):
        self.numero = nuevo_numero

    def mostrar_info(self):
        return f"Numero: {self.numero}"

    def __str__(self):
        return str(self.numero)

