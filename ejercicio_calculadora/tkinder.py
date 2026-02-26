from Usuario import Usuario
from Numero import Numero
from Calculadora import Calculadora
import tkinter as ventana
from tkinter import messagebox

obj_usuario1 = Usuario("121314", "Jordan")
obj_numero1 = Numero(0)
obj_numero2 = Numero(0)
calculadora = Calculadora("2026-02-23")

obj_ventana = ventana.Tk()
obj_ventana.title("Calculadora - Registro y Operaciones")
obj_ventana.geometry("600x550")
obj_ventana.config(bg="#ff8c00", padx=12, pady=12)
obj_ventana.resizable(False, False)


titulo_label = ventana.Label(obj_ventana, text="Calculadora", bg="#ff8c00", fg="white", font=("Arial", 20))
titulo_label.pack(side="top", pady=6)


seccion_usuario = ventana.LabelFrame(obj_ventana, text="Usuario", bg="#ff8c00", fg="white", font=("Arial", 12))
seccion_usuario.pack(fill="x", pady=6)

label_usuario = ventana.Label(seccion_usuario, text=obj_usuario1.mostrar_info(), bg="#ff8c00", fg="white", font=("Arial", 11))
label_usuario.pack(anchor="w", padx=8, pady=4)

usuario_frame_edit = ventana.Frame(seccion_usuario, bg="#ff8c00")
usuario_frame_edit.pack(fill="x", padx=8, pady=4)
ventana.Label(usuario_frame_edit, text="Nombre:", bg="#ff8c00", fg="white").grid(row=0, column=0, sticky="w")
entry_usuario_nombre = ventana.Entry(usuario_frame_edit)
entry_usuario_nombre.grid(row=0, column=1, padx=6)
ventana.Label(usuario_frame_edit, text="Cédula:", bg="#ff8c00", fg="white").grid(row=0, column=2, sticky="w", padx=(10,0))
entry_usuario_cedula = ventana.Entry(usuario_frame_edit)
entry_usuario_cedula.grid(row=0, column=3, padx=6)

def actualizar_usuario():
    nombre = entry_usuario_nombre.get().strip()
    cedula = entry_usuario_cedula.get().strip()
    if nombre:
        obj_usuario1.set_nombre(nombre)
    if cedula:
        obj_usuario1.set_cedula(cedula)
    label_usuario.config(text=obj_usuario1.mostrar_info())

boton_actualizar_usuario = ventana.Button(usuario_frame_edit, text="Actualizar", command=actualizar_usuario)
boton_actualizar_usuario.grid(row=0, column=4, padx=6)


seccion_operaciones = ventana.LabelFrame(obj_ventana, text="Operaciones", bg="#ff8c00", fg="white", font=("Arial", 12))
seccion_operaciones.pack(fill="x", pady=6)

ventana.Label(seccion_operaciones, text="Número 1:", bg="#ff8c00", fg="white").grid(row=0, column=0, padx=8, pady=6)
entry_num1 = ventana.Entry(seccion_operaciones, width=12)
entry_num1.grid(row=0, column=1, padx=6)

ventana.Label(seccion_operaciones, text="Número 2:", bg="#ff8c00", fg="white").grid(row=0, column=2, padx=8)
entry_num2 = ventana.Entry(seccion_operaciones, width=12)
entry_num2.grid(row=0, column=3, padx=6)

OPERACIONES = {
    "Suma": ("+", "Suma dos números"),
    "Resta": ("-", "Resta segundo al primero"),
    "Multiplicación": ("×", "Multiplica ambos números"),
    "División": ("÷", "Divide primero entre segundo")
}

operacion_var = ventana.StringVar(value="Suma")
operacion_menu = ventana.OptionMenu(seccion_operaciones, operacion_var, *OPERACIONES.keys())
operacion_menu.config(width=14)
operacion_menu.grid(row=1, column=0, columnspan=2, pady=6, padx=8, sticky="w")

label_descripcion = ventana.Label(seccion_operaciones, text="", bg="#ff8c00", fg="white")
label_descripcion.grid(row=1, column=2, columnspan=2, sticky="w")

def actualizar_descripcion(*_):
    key = operacion_var.get()
    simbolo, descripcion = OPERACIONES.get(key, ("", ""))
    label_descripcion.config(text=f"Operación: {key} ({simbolo}) - {descripcion}")

operacion_var.trace_add("write", actualizar_descripcion)
actualizar_descripcion()


seccion_resultado = ventana.LabelFrame(obj_ventana, text="Resultado / Controles", bg="#ff8c00", fg="white", font=("Arial", 12))
seccion_resultado.pack(fill="both", expand=True, pady=6)

label_resultado = ventana.Label(seccion_resultado, text="Resultado: ", bg="#ff8c00", fg="white", font=("Arial", 20, "bold"))
label_resultado.pack(anchor="w", padx=8, pady=20)


def mostrar_resultado():
    calcular()
    current = label_resultado.cget("text")
    
    messagebox.showinfo("Resultado", current)

equals_button = ventana.Button(seccion_resultado, text="=", command=mostrar_resultado)
equals_button.pack(anchor="e", padx=8, pady=(0,8))


historial = []


def mostrar_historial():
    win = ventana.Toplevel(obj_ventana)
    win.title("Historial de operaciones")
    win.geometry("1000x600")
    win.resizable(True, True)
    
    
    scrollbar = ventana.Scrollbar(win)
    scrollbar.pack(side="right", fill="y")
    

    txt = ventana.Text(win, yscrollcommand=scrollbar.set, font=("Courier", 12), height=25, width=110, bg="white", fg="black")
    txt.pack(side="left", fill="both", expand=True, padx=10, pady=10)
    scrollbar.config(command=txt.yview)
    

    if historial:
        encabezado = "REGISTRO DE OPERACIONES\n" + "="*100 + "\n"
        contenido = encabezado + "\n".join(historial)
    else:
        contenido = "No hay registros aún. Realiza cálculos para ver el historial aquí."
    
    txt.insert("1.0", contenido)
    txt.config(state="normal") 



controls_frame = ventana.Frame(seccion_resultado, bg="#ff8c00")
controls_frame.pack(fill="x", padx=8, pady=6)

def calcular():
    n1 = entry_num1.get().strip()
    n2 = entry_num2.get().strip()
    if not n1 or not n2:
        label_resultado.config(text="Resultado: Debes ingresar ambos números")
        return
    try:
        a = float(n1)
        b = float(n2)
    except ValueError:
        label_resultado.config(text="Resultado: Entrada no numérica")
        return
    op = operacion_var.get()
    
    obj_numero1.set_numero(a)
    obj_numero2.set_numero(b)
    try:
        res = calculadora.hacer_operacion(obj_numero1, obj_numero2, op)
    except ZeroDivisionError:
        label_resultado.config(text="Resultado: Error - División por cero")
        return
    except Exception as e:
        label_resultado.config(text=f"Resultado: Error - {e}")
        return
    label_resultado.config(text=f"Resultado: {res}")
    simbolo = OPERACIONES.get(op, ("",""))[0]
    entrada = f"Nombre: {obj_usuario1.nombre}, ID: {obj_usuario1.cedula}, Operación: {op}, Resultado: {res}"
    historial.append(entrada)

def limpiar():
    entry_num1.delete(0, "end")
    entry_num2.delete(0, "end")
    label_resultado.config(text="Resultado: ")

boton_calcular = ventana.Button(controls_frame, text="Calcular", command=calcular)
boton_calcular.pack(side="left", padx=8, pady=6)
boton_limpiar = ventana.Button(controls_frame, text="Limpiar", command=limpiar)
boton_limpiar.pack(side="left", padx=8, pady=6)

boton_historial = ventana.Button(controls_frame, text="Ver historial", command=mostrar_historial)
boton_historial.pack(side="left", padx=8, pady=6)

boton_mostrar = ventana.Button(controls_frame, text="Mostrar resultado", command=mostrar_resultado)
boton_mostrar.pack(side="left", padx=8, pady=6)

boton_salir = ventana.Button(controls_frame, text="Salir", command=obj_ventana.destroy)
boton_salir.pack(side="right", padx=8, pady=6)

obj_ventana.mainloop()
