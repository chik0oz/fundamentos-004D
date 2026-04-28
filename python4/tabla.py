

numero_a_multiplicar = int(input("Ingrese el numero que desea multiplicar: "))

for numero in range(1,11):
    resultado =  numero_a_multiplicar * numero
    print(f"{numero_a_multiplicar} x {numero} = {resultado}")