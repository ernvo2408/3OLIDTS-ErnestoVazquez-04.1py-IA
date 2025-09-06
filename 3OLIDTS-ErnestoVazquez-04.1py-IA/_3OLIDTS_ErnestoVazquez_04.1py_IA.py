import tkinter as tk
from tkinter import messagebox

def limpiar_campos():
    """Limpia todos los campos."""
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)


def guardar_valores():
    """Guarda los valores en un archivo y limpia el formulario."""
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    # Validación de campos
    if not (nombres and apellidos and edad and estatura and telefono):
        messagebox.showwarning("Advertencia", "Por favor, completa todos los campos.")
        return

    genero = "Hombre" if var_genero.get() == 1 else "Mujer" if var_genero.get() == 2 else "No especificado"

    # Datos formateados
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anos\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
        )

    # Guardar en archivo txt
    with open("20250906.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)

    # Limpiar formulario
    limpiar_campos()

def crear_ventana():
    #"""Crea la ventana principal y componentes."""
    global tbNombre, tbApellidos, tbEdad, tbEstatura, tbTelefono, var_genero

    ventana = tk.Tk()
    ventana.geometry("400x400")
    ventana.title("Formulario v2.0")

    var_genero = tk.IntVar()

    # Etiquetas y cajas de texto
    etiquetas = ["Nombres:", "Apellidos:", "Telefono:", "Edad:", "Estatura:"]
    entradas = []

    for i, texto in enumerate(etiquetas):
        tk.Label(ventana, text=texto).grid(row=i, column=0, sticky="w", padx=10, pady=5)
        entry = tk.Entry(ventana)
        entry.grid(row=i, column=1, padx=10, pady=5)
        entradas.append(entry)

    # Asignar variables
    tbNombre, tbApellidos, tbTelefono, tbEdad, tbEstatura = entradas

    # Género
    tk.Label(ventana, text="Genero:").grid(row=5, column=0, sticky="w", padx=10, pady=5)
    tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1).grid(row=5, column=1, sticky="w")
    tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2).grid(row=6, column=1, sticky="w")

    # Botones
    tk.Button(ventana, text="Borrar valores", command=limpiar_campos).grid(row=7, column=0, pady=15)
    tk.Button(ventana, text="Guardar", command=guardar_valores).grid(row=7, column=1, pady=15)

    ventana.mainloop()

if __name__ == "__main__":
    crear_ventana()