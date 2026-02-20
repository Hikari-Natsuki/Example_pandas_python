import pandas as pd

df = pd.read_csv('pandas/fechas.csv')
# new_df = df.dropna()
# print(new_df.to_string())

#Notice in the result that some rows have been removed (row 18, 22 and 28).
#These rows had cells with empty values.

print("------------------------------------------------------")
#---------------------------------------------
#ELIMINA LAS FILAS CUYOS VALORES SON NULL
# df.dropna(inplace = True)
# print(df.to_string())

print("------------------------------------------------------")
# Reemplace los valores NULL con el número 130:
# df.fillna(130, inplace = True)
# print(df)

print("------------------------------------------------------")
# Una forma común de reemplazar las celdas vacías es calcular el valor medio, mediano o de modo de la columna.
# Pandas usa el mean() median() y mode() métodos para calcule los valores respectivos para una columna especificada:
x = df["Calories"].mean()
df.fillna({"Calories": x}, inplace=True) #Devuelve el promedio de los valores numéricos columna por columna.
print(df)

print("------------------------------------------------------")
# Calcula el valor que más veces se repíte
x = df["Calories"].mode()[0]
df.fillna({"Calories": x}, inplace=True)

