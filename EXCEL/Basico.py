import pandas as pd

#Leer el archivo
archivo = "C:/Users/migpl/Downloads/Programación/Repasos y guías/Python/Pandas/EXCEL/Numeros.xlsx"
df = pd.read_excel(archivo)
print(df)

print("\nMostrar las primeras filas")
print(df.head())

#CREAR EXCEL
data = {
    "Nombre": ["Ana", "Luis", "Miguel"],
    "Edad": [25, 30, 22],
    "Ciudad": ["Bogotá", "Medellín", "Cali"]
}

df = pd.DataFrame(data)
df.to_excel("personas.xlsx", index=False)

#FILTRAR DATOS 

# Traer solo las edades y guardarlas en una lista
edades = df["Edad"].tolist()
print(edades)

# Mostrar solo los mayores de 25 años
print(df[df["Edad"] > 25])

# Calcular promedio
print(df["Edad"].mean())
