import os
import customtkinter as ctk
from tkinter import messagebox

# Configuración general
ctk.set_appearance_mode("dark")  # "dark" o "light"
ctk.set_default_color_theme("blue")  # También: "green", "dark-blue"

def programar_apagado():
    try:
        horas = int(entry_horas.get() or 0)
        minutos = int(entry_minutos.get() or 0)
        segundos = int(entry_segundos.get() or 0)
        total_segundos = horas * 3600 + minutos * 60 + segundos

        if total_segundos <= 0:
            messagebox.showwarning("Tiempo inválido", "Debes ingresar al menos 1 segundo.")
            return

        os.system(f"shutdown /s /t {total_segundos}")
        messagebox.showinfo("Apagado programado", f"La PC se apagará en {horas}h {minutos}m {segundos}s.")
    except ValueError:
        messagebox.showerror("Error", "Ingresa valores numéricos válidos.")

def cancelar_apagado():
    os.system("shutdown /a")
    messagebox.showinfo("Cancelado", "El apagado ha sido cancelado.")

# Interfaz
app = ctk.CTk()
app.title("Temporizador de Apagado")
app.geometry("400x250")

titulo = ctk.CTkLabel(app, text="⏳ Programar Apagado", font=("Arial", 20, "bold"))
titulo.pack(pady=15)

frame = ctk.CTkFrame(app)
frame.pack(pady=10)

# Entradas de tiempo
entry_horas = ctk.CTkEntry(frame, placeholder_text="Horas", width=80, justify="center")
entry_horas.grid(row=0, column=0, padx=5, pady=10)

entry_minutos = ctk.CTkEntry(frame, placeholder_text="Minutos", width=80, justify="center")
entry_minutos.grid(row=0, column=1, padx=5, pady=10)

entry_segundos = ctk.CTkEntry(frame, placeholder_text="Segundos", width=80, justify="center")
entry_segundos.grid(row=0, column=2, padx=5, pady=10)

# Botones
btn_apagar = ctk.CTkButton(app, text="⚡ Programar Apagado", command=programar_apagado, fg_color="#3b82f6")
btn_apagar.pack(pady=10)

btn_cancelar = ctk.CTkButton(app, text="❌ Cancelar Apagado", command=cancelar_apagado, fg_color="#ef4444")
btn_cancelar.pack()

app.mainloop()
