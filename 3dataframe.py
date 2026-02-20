import pandas as pd
# Un DataFrame es una estructura de datos en forma de tabla, como una hoja de cálculo de Excel o una tabla en una base de datos. 
# Es el formato principal que usa Pandas para almacenar y manipular datos en Python.
data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df) 
#    calories  duration
# 0       420        50
# 1       380        40
# 2       390        45

print(df.loc[0])
# calories    420
# duration     50

print(df.loc[[0, 1]])
#    calories  duration
# 0       420        50
# 1       380        40

