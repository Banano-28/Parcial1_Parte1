
tamaño = int(input("¿Cuántos nombres quieres ingresar? "))

nombres = []
longitudes = []

# Pedir los nombres uno por uno
for i in range(tamaño):
    nombre = input(f"Ingresa el nombre {i+1}: ")
    nombres.append(nombre)          # Guardamos el nombre
    longitudes.append(len(nombre))  # Guardamos la longitud

print("\nResultados:")
for i in range(tamaño):
    print(f"{nombres[i]} tiene {longitudes[i]} caracteres.")
