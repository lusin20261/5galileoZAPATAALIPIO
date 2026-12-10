print("=================================")
print("     MI      CALCULADORA         ")
print("=================================")

while True:
    print ("")
    print ("¿que operación desea realizar")
    print ("1. sumar")
    print ("2. restar ")
    print ("3. multiplicar")
    print ("4. division")
    print ("5. potencia")
    print ("6. raiz")
    
    print ("8. sair")
        
    print("--------------------------")
   

    opcion = input("elige una opción: ")

    if opcion == "1":
        num1 = input ("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input ("ingresa el segundo numero:")
        num2 = int(num2)
    
        print("el resultado de la suma es:",num1+num2 )
    
    elif opcion == "2":
        num1 = input("ingresa el primer numero:")
        num1= int(num1)
        num2= input("ingresa el segundo numero:")
        num2= int (num2)
        print("el resultado de la resta es", num1 - num2 )

    elif opcion == "3":
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la multiplicacion es",num1 * num2 )

    elif opcion == "4":
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la division es", num1/num2)

    elif opcion == "5":
        num1 = input("ingresa el primer numero:")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la potencia es", num1**num2)

    elif opcion == "6":
        num1 = input("ingresa el primer numero:")   
        num1 = int(num1)
        num2 = input("ingresa el segundo numero:")
        num2 = int(num2)
        print("el resultado de la raiz cuadrada es", num1**num2)

    
        
    elif opcion == "7":
        print("gracias por usar la calculadora")
        break

    else:
        print("opcion incorrecta.intentalo de nuevo")
    

print("===========================")
print("    ¡HASTA       PRONTO   ¡")
print("===========================") 


 
