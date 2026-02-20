import pandas as pd

df = pd.read_csv('pandas/DatosRepetidos.csv')

print(df.duplicated())

# Para eliminar duplicados, use el drop_duplicates() método.

# Ejemplo
# Eliminar todos los duplicados:

df.drop_duplicates(inplace = True)