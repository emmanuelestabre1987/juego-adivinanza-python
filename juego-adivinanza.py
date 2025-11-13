
import random

from numpy import True_


'''numero_secreto = random.randint(1, 100)
cant_intentos = 0
cant_max_intentos = 5

adivinado= False

print("Bienvenido al juego de adivinar el numero secreto!")

while not adivinado and cant_intentos < cant_max_intentos:
    entrada = input("Introduce un numero del 1 al 99: ") #TODO: Convertir a numero
    numero= int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones has adivinado el numero secreto!")
        adivinado= True
    elif numero < numero_secreto:
        print("El numero secreto es mayor")
    else:
        print("El numero secreto es menor")

    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print("Game over!")'''

numero_secreto = random.randint(1, 100)
cant_intentos = 0
cant_max_intentos = 5

adivinado= False

print("Bienvenido al juego de adivinar el numero secreto!")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
      print("Game over!")
      break
    entrada = input("Introduce un numero del 1 al 99: ") #TODO: Convertir a numero
    numero= int(entrada)

    if numero == numero_secreto:
        print("Felicitaciones has adivinado el numero secreto!")
        adivinado= True
    elif numero < numero_secreto:
        print("El numero secreto es mayor")
    else:
        print("El numero secreto es menor")

    cant_intentos += 1

