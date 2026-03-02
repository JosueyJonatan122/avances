from cliente import Usuario
from numeros import Numero
from resultados import Calcularoda  # usa el nombre exacto de tu clase


    
# Crear usuario
usuario = Usuario("Carlos", "12345678")

# Crear numeros
num1 = Numero(5)
num2 = Numero(10)

# Crear calculadora
obj_calc = Calcularoda("suma", 0, "17/02/2026")

# Realizar operacion
dato = obj_calc.realizar_operacion(usuario, num1, num2)

print("Resultado final:", dato)

# Imprimir tabla
obj_calc.imprimir_tabla()