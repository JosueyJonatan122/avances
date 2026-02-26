from usuario import Usuario
from carro import Carro
from parqueadero import Parqueadero
import tkinter as formulario

# =========================
# FUNCIONES
# =========================

def tomar_datos():
    # Usuario
    obj_usuario.set_nombre(entry_nombre.get())
    obj_usuario.set_cedula(entry_cedula.get())
    obj_usuario.set_tipo_usuario(entry_tipo.get())

    # Carro
    obj_carro.set_placa(entry_placa.get())
    obj_carro.set_marca(entry_marca.get())
    obj_carro.set_color(entry_color.get())

    # Parqueadero
    obj_parqueadero.set_puesto(entry_puesto.get())
    obj_parqueadero.set_fecha(entry_fecha.get())
    obj_parqueadero.set_hora_entrada(entry_hora_entrada.get())
    obj_parqueadero.set_estado("Ocupado")

    # Mostrar información
    lbl_resultado.config(
        text=obj_usuario.mostrar_info() + "\n\n" +
             obj_carro.mostrar_info() + "\n\n" +
             obj_parqueadero.mostrar_info()
    )


def salida():
    obj_parqueadero.registrar_salida(entry_hora_salida.get())

    lbl_resultado.config(
        text=obj_parqueadero.mostrar_info()
    )


# =========================
# OBJETOS VACÍOS
# =========================

obj_usuario = Usuario("", "", "")
obj_carro = Carro("", "", "")
obj_parqueadero = Parqueadero("", "", "", "")


# =========================
# VENTANA
# =========================

ventana = Tk()
ventana.title("Sistema Parqueadero")
ventana.geometry("500x600")

frame_principal = Frame(ventana)
frame_principal.pack(pady=10)


# =========================
# CAMPOS
# =========================

Label(frame_principal, text="Nombre").pack()
entry_nombre = Entry(frame_principal)
entry_nombre.pack()

Label(frame_principal, text="Cedula").pack()
entry_cedula = Entry(frame_principal)
entry_cedula.pack()

Label(frame_principal, text="Tipo Usuario").pack()
entry_tipo = Entry(frame_principal)
entry_tipo.pack()

Label(frame_principal, text="Placa").pack()
entry_placa = Entry(frame_principal)
entry_placa.pack()

Label(frame_principal, text="Marca").pack()
entry_marca = Entry(frame_principal)
entry_marca.pack()

Label(frame_principal, text="Color").pack()
entry_color = Entry(frame_principal)
entry_color.pack()

Label(frame_principal, text="Puesto").pack()
entry_puesto = Entry(frame_principal)
entry_puesto.pack()

Label(frame_principal, text="Fecha").pack()
entry_fecha = Entry(frame_principal)
entry_fecha.pack()

Label(frame_principal, text="Hora Entrada").pack()
entry_hora_entrada = Entry(frame_principal)
entry_hora_entrada.pack()

Label(frame_principal, text="Hora Salida").pack()
entry_hora_salida = Entry(frame_principal)
entry_hora_salida.pack()


# =========================
# BOTONES
# =========================

Button(frame_principal, text="Registrar Entrada",
       command=tomar_datos).pack(pady=5)

Button(frame_principal, text="Registrar Salida",
       command=salida).pack(pady=5)


# =========================
# RESULTADO
# =========================

lbl_resultado = Label(frame_principal, text="", justify=LEFT)
lbl_resultado.pack(pady=10)


ventana.mainloop()