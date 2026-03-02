class Numero:
    def __init__(self, numero):
        self.numero = numero

    def get_num(self):
        return self.numero
    
    def set_num(self, nuevo_numero):
        self.numero = nuevo_numero

    def imprimir_numero(self):
        print(f"numero es: {self.numero}")