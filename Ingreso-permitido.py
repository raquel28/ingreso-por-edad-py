
edad = int(input ("Por favor, ingrese la edad del cliente: "))

permitido = True if edad >= 18 else False

if permitido: 
    print("¡Puedes ingresar a la discoteca!")
else:
    print("No puedes ingresar a la discoteca por ser menor de edad")