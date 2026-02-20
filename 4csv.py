import pandas as pd
df = pd.read_csv('pandas/data.csv')
print(df.to_string()) #Consejo: usar to_string() para imprimir todo DataFrame.

print("-------------------------------------------------------")
# El número de filas devueltas se define en la configuración de la opción Pandas.
print("Numero de filas: ", pd.options.display.max_rows) 

# Aumente el numero de filas
pd.options.display.max_rows = 9999
df = pd.read_csv('pandas/data.csv')
print(df) 
# Numero de filas:  60
#      Duration  Pulse  Maxpulse  Calories
# 0          60    110       130     409.1
# 1          60    117       145     479.0
# 2          60    103       135     340.0
# 3          45    109       175     282.4
# 4          45    117       148     406.0
# ..        ...    ...       ...       ...
# 164        60    105       140     290.8
# 165        60    110       145     300.4
# 166        60    115       145     310.2
# 167        75    120       150     320.4
# 168        75    125       150     330.4

# [169 rows x 4 columns]

# Con el pd.options.display.max_rows = 9999 imrpime todo, sin eso solo imprime las 4 últimas 
print(df) 