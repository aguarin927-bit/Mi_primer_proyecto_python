print("SISTEMA PARA CALCULAR PROMEDIO")
nombre = input ("Para comenzar, Escribe tu nombre: ")
matematicas = int(input("introduce tu calificacion en matematicas: "))
biologia = int(input("introduce tu calificacion en biologia: "))
quimica = int(input("introduce tu calificacion en quimica: "))
promedio = (matematicas + biologia + quimica)/3
if promedio >= 5:
    print(f"Felicidades has aprobado tienes una media de {promedio}")
if promedio < 5:
    print(f"Lo siento,tienes una media de {promedio},has suspendido")