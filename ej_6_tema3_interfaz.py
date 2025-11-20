import tkinter as tk
from tkinter import messagebox
import random
import math
import matplotlib.pyplot as plt

def generar_numeros():
    try:
        n = int(entry.get())
        if n < 1000:
            messagebox.showerror("Error", "Debes introducir al menos 1000 números.")
            return
        
        # Generar números aleatorios entre 0 y 1
        numeros = [random.random() for _ in range(n)]
        
        # Calcular media
        media = sum(numeros) / n
        
        # Calcular varianza
        varianza = sum((x - media) ** 2 for x in numeros) / (n - 1)
        
        # Calcular desviación estándar
        desviacion = math.sqrt(varianza)
        
        # Mostrar resultados en la interfaz
        lbl_resultados.config(
            text=f"Media: {media:.4f}\nVarianza: {varianza:.4f}\nDesviación estándar: {desviacion:.4f}"
        )
        
        # Graficar los números y la media
        plt.figure(figsize=(10,5))
        plt.plot(numeros, label="Valores generados", alpha=0.7)
        plt.axhline(y=media, color='r', linestyle='--', label=f"Media = {media:.4f}")
        plt.title("Gráfico de números aleatorios y su media")
        plt.xlabel("Índice")
        plt.ylabel("Valor")
        plt.legend()
        plt.show()
        
    except ValueError:
        messagebox.showerror("Error", "Introduce un número válido.")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Generador de números aleatorios")

lbl = tk.Label(ventana, text="Introduce la cantidad de números (mínimo 1000):")
lbl.pack(pady=5)

entry = tk.Entry(ventana)
entry.pack(pady=5)

btn = tk.Button(ventana, text="Generar y calcular", command=generar_numeros)
btn.pack(pady=10)

lbl_resultados = tk.Label(ventana, text="", font=("Arial", 12))
lbl_resultados.pack(pady=10)

ventana.mainloop()
