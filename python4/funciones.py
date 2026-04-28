from funciones2 import menu
     
menu()
opcion = int(input("ingrese una opcion: "))
    
while opcion != 7:
        if opcion == 1:
            print("sumando")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))
        
            resultado = num1 + num2

            print(f"elresultado es: {resultado}")
        elif opcion == 2:
            print("resotando")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))

            resultado = num1 - num2

            print(f"el resultado es: {resultado}")
        elif opcion == 3:
            print("multiplicando")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))

            resultado = num1 * num2

            print(f"el resultado es: {resultado}")
        elif opcion == 4:
            print("dividiendo")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))

            while num2 == 0:
                print("no se puede dividir por cero!!")

                num2 = int(input("corriga esto, vuelve a ingresar el segundo numero: "))

            resultado = num1 // num2

            print (f"el resultado es: {resultado}")
        elif opcion == 5:
            print("restante de la divison")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))

            while num2 == 0:
                print("no se puede dividir por cero!!")

                num2 = int(input("corriga esto, vuelve a ingresar el segundo numero: "))

            resultado = num1 %  num2

            print (f"el resultado es: {resultado}")
        elif opcion == 6:
            print("potencia")

            num1 = int(input("ingrese el primer numero: "))
            num2 = int(input("ingrese el segundo numero: "))

            resultado = num1 ** num2

            print (f"el resultado es: {resultado}")
        else:
           menu()