import random as rd

listaNombres = ["JUAN", "PEDRO", "MARIA", "LUIS", "ANA", "CARLOS", "LAURA", "JULIA", "DIEGO", "SARA", "MIGUEL"]
listaApellidos = ["PEREZ", "GARCIA", "RODRIGUEZ", "LOPEZ", "MARTINEZ", "HERNANDEZ", "GONZALEZ", "RAMIREZ", "TORO", "CASTAÑO"]
listaPaises = ["COLOMBIA", "ESTADOS UNIDOS"]
listaCorreos = []
nombre = ""
apellido = ""
pais = ""
direccionCorreo = ""
for i in range(10):
    nombre = rd.choice(listaNombres)
    apellido = rd.choice(listaApellidos)
    pais = rd.choice(listaPaises)

    if(pais == "COLOMBIA"):
        paisDireccion = "co"
    elif(pais == "ESTADOS UNIDOS"):
        paisDireccion = "us"

    direccionCorreo = nombre + "." + apellido + "@cidenet.com" + "." + paisDireccion 
    listaCorreos.append(direccionCorreo)

for i in range(len(listaCorreos)):
    print("Correos generados: " + listaCorreos[i])
