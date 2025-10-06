import numpy as np
import matplotlib.pyplot as plt

# ector de size = 720, con valores aleatorios
vector = np.random.rand(720)

matriz = vector.reshape((120, 6))

# transpuesta de la matriz en dos formatos
matriz_F = matriz.T.copy(order="F")
matriz_C = matriz.T.copy(order="C")

matriz_para_graficar = matriz_F  # o matriz_C

# subplot con 6 paneles
fig, axs = plt.subplots(2, 3, figsize=(15, 8)) 
axs = axs.flatten()  # Para recorrerlos 


tipos_graficos = [
    ("Línea", "plot"),
    ("Scatter", "scatter"),
    ("Barras", "bar"),
    ("Histograma", "hist"),
    ("Área", "fill_between"),
    ("Torta", "pie")
]

for i, (titulo, tipo) in enumerate(tipos_graficos):
    ax = axs[i]
    datos = matriz_para_graficar[i]  
    if tipo == "plot":
        ax.plot(datos, label='Datos')
    elif tipo == "scatter":
        ax.scatter(range(len(datos)), datos, label='Datos')
    elif tipo == "bar":
        ax.bar(range(len(datos)), datos, label='Datos')
    elif tipo == "hist":
        ax.hist(datos, bins=10, label='Datos')
    elif tipo == "fill_between":
        ax.fill_between(range(len(datos)), datos, alpha=0.6, label='Datos')
    elif tipo == "pie":
        ax.pie(datos, autopct='%1.1f%%')
    
    ax.set_title(titulo)
    if tipo != "pie":  
        ax.set_xlabel('Índice')
        ax.set_ylabel('Valor')
        ax.legend()
        ax.grid(True)

plt.tight_layout()
plt.show()
