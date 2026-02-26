class Calculadora:
    def __init__(self, fecha):
        self.fecha = fecha

    def _hacer_suma(self, a, b):
        return a + b

    def _hacer_resta(self, a, b):
        return a - b

    def _hacer_multiplicacion(self, a, b):
        return a * b

    def _hacer_division(self, a, b):
        return a / b

    def hacer_operacion(self, numero1, numero2, operacion):
        
        if hasattr(numero1, 'get_numero'):
            a = numero1.get_numero()
        else:
            a = numero1
        if hasattr(numero2, 'get_numero'):
            b = numero2.get_numero()
        else:
            b = numero2

        op = operacion.lower()
        if op in ("suma", "+"):
            return self._hacer_suma(a, b)
        if op in ("resta", "-"):
            return self._hacer_resta(a, b)
        if op in ("multiplicación", "multiplicacion", "*", "x", "×"):
            return self._hacer_multiplicacion(a, b)
        if op in ("división", "division", "/", "÷"):
            return self._hacer_division(a, b)
        raise ValueError("Operación desconocida")

    def guardar(self, obj_usuario, obj_numero):
        # Método simple que devuelve una representación para registro
        return f"{obj_usuario.mostrar_info()} - {obj_numero.mostrar_info()}"
                  
        
    






