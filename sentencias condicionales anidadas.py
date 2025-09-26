print("====================")
print("     conversor         ")
print("====================\n")  

print("Menu de opciones\n")

print("Presione 1 para convertir numero a palabra.")
print("Presione 2 para concertit palabra a numero")

operacion = int(input ("¿Cual es tu opcion deseada:"))
if operacion == 1:
    print("CONVERSOR NUMERO A PALABRA")
numero = int(input("¿Cual es el numero que desea convertir?:"))
if numero==1:
    print("El numero que desea convertir es uno")
if numero==2:
    print("El numero que desea convertir es dos")
if numero==3:
    print("El numero que desea convertir es tres")
if numero==4:
    print("El numero que desea convertir es cuatro")
if numero==5:
    print("El numero que desea convertir es cinco")
print("FIN")
if operacion == 2:
    print("CONVERSOR PALABRA A NUMERO")
palabra=input("¿Cual es la palabra que desea convertir?:")
if palabra == "uno":
    print("El numero que desea convertir es 1")
elif palabra=="dos":
    print("El numero que desea convertir es 2")
if palabra=="tres":
    print("El numero que desea convertir es 3")
if palabra=="cuatro":
    print("El numero que desea convertir es 4")
if palabra=="cinco":
    print("El numero que desea convertir es 5")
print("FIN")
if operacion != 1 or 2:
    print("Establezca un valor valido")