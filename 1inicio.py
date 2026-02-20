# Es útil para representar y trabajar con datos en forma tabular, 
# como lo harías en una hoja de cálculo o una base de datos.

import pandas as pd

mydataset = {
  'cars': ["BMW", "Volvo", "Ford"],
  'passings': [3, 7, 2]
}

myvar = pd.DataFrame(mydataset)
print(myvar)

print("---------------------------")
# --------------------------
a = [1, 7, 2]

myvar = pd.Series(a)

print(myvar)

print("---------------------------")

# Nombrar las etiquetas
a = [1, 7, 2]

myvar = pd.Series(a, index = ["x", "y", "z"])
print(myvar)

print("--------------------------------")
#Devuelve el valor de Y

print(myvar["y"])