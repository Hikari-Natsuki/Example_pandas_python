import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('pandas/grafica.csv')
df["Duration"].plot(kind='hist')

plt.title("Histograma de Duración")
plt.xlabel("Duración")
plt.ylabel("Frecuencia")
plt.grid(True)

# Mostrar en pantalla (si tienes interfaz gráfica)
plt.show()

# O guardar como imagen
plt.savefig("histograma_duracion.png")

