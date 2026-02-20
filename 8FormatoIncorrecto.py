import pandas as pd

df = pd.read_csv('pandas/fechaDefectuosa.csv')
df['Date'] = pd.to_datetime(df['Date'], format='mixed')

print(df.to_string())
# Intentemos convertir todas las celdas de la columna 'Date' en fechas.

# El resultado de la conversión en el ejemplo anterior nos dio un valor NaT, que se puede manejar como un valor NULL, y podemos eliminar la fila utilizando el dropna() método.

# Ejemplo
# Eliminar filas con un valor NULL en la columna "Fecha":

df.dropna(subset=['Date'], inplace = True)