import random #Vamos a llamar a la libreira random para generar un numero aleatorio
        #importacion por funciones
datos = ["programacion", "codigo","python","computadora","programar", "editor", "compilador"]  #Lista de palabras para el juego
#palabra_random = random.choice(datos) #Seleccionamos una palabra al azar de la lista    

# Dibujos con sensación de profundidad y volumen
AHORCADO_3D = [
    """
       __________
      | /      | |
      |/       | |
      |        | |
     / \       | |   [ GAME OVER ]
    |   |      | |      
     \_/       | |     
     /|\\       | |    
    / | \\      | |   
     / \\       | |  
    /   \\      |_|
    """, # 0 vidas
    """
       __________
      | /      | |
      |/       | |
      |        | |
     / \       | |   
    |   |      | |      
     \_/       | |     
     /|\\       | |    
    / | \\      | |   
               | |  
               |_|
    """, # 1 vida
    """
       __________
      | /      | |
      |/       | |
      |        | |
     / \       | |   
    |   |      | |      
     \_/       | |     
               | |    
               | |   
               | |  
               |_|
    """, # 2 vidas
    """
       __________
      | /      | |
      |/       | |
      |        | |
               | |   
               | |      
               | |     
               | |    
               | |   
               | |  
               |_|
    """  # 3 vidas (Inicio)
]

from google import genai



client = genai.Client(api_key= "AIzaSyBc3QmWm21ejlMfSTYc5WAf-JZf5Ka5_sA")

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Eres un modelo que se utiiza para el juego del ahorcado, genera solo una palabra que tenga que ver con programación y devuelvela solita, sin ningún texto extr, cada vez que se te pregunte, genera una palabra diferente, no repitas palabras, solo devuelve la palabra generada sin ningún texto extra",
)

palabra_random = response.text.lower() #Convertimos la palabra generada por el modelo a minusculas para evitar problemas de mayusculas y minusculas al comparar las letras adivinadas por el usuario con la palabra random generada por el modelo

def dibujar_tablero(lista_de_letras_adivinadas):#Funcion para dibujar el tablero del juego
        
        for letra in palabra_random:#Recorremos cada letra de la palabra seleccionada
                
                if letra in lista_de_letras_adivinadas: #Si la letra esta en la lista de letras adivinadas
                        print(letra, end=" ") #Imprimimos la letra adivinada, sin saltar de linea
                else:
                        print("_", end=" ") #Imprimimos un guion bajo por cada letra de la palabra, sin saltar de linea
        
        print() #este print() es para hacer un salto de linea despues de imprimir los guiones bajos
     
     
 #Funcion para determinar si el jugador gana o pierde el juego    
def ganar (lista_de_letras_adivinadas):
       #por cada letra que exista en mi palabra_random, vamos a comparar
       #si esta en las letras que ya adivino el usuario
        for letra in palabra_random:
                
                if letra not in lista_de_letras_adivinadas: #Si la letra no esta en la lista de letras adivinadas
                        return False #Retornamos False, el jugador no ha ganado el juego                
        return True #Si todas las letras de la palabra han sido adivinadas, retornamos True, el jugador ha ganado el juego
                
                
                
                
                
                
letras_adivinadas = [] #Lista para almacenar las letras adivinadas por el usuario
vidas = 3 #Numero de vidas que tiene el jugador para adivinar la palabra


while vidas >= 0: #Bucle infinito para el juego
        
        print('\n'*30) 
        print(AHORCADO_3D[ vidas - 4]) #Imprimimos el dibujo del ahorcado correspondiente a las vidas restantes
        print('------------------------') #Imprimimos una linea para separar cada intento
        print(f"Vidas restantes: {vidas}") #Mostramos las vidas restantes al jugador
        print('------------------------') #Imprimimos una linea para separar cada intento
        
        
        dibujar_tablero(letras_adivinadas) #Llamamos a la funcion para dibujar el tablero
        ganado = ganar(letras_adivinadas) #Llamamos a la funcion para determinar si el jugador ha ganado el juego
        
        
        if ganado == True:      #Si el jugador ha ganado el juego
                print("¡Felicidades! Has adivinado la palabra.") #Informamos al jugador que ha ganado el juego
                break #Salimos del bucle del juego      
        
        letra = input("Ingresa una letra: ") #Solicitamos al usuario que ingrese una letra
        
        if letra not in palabra_random or letra in letras_adivinadas:
            vidas -= 1 #Si la letra ingresada ya ha sido adivinada, restamos una vida al jugador
            print("Ya adivinaste esa letra. Pierdes una vida.") #Informamos al jugador que la letra ya fue adivinada y que pierde una vida
        
        
        letras_adivinadas.append(letra) #Agregamos la letra ingresada a la lista de letras adivinadas
        
if vidas <= 0: #Si el jugador se queda sin vidas
        print("¡Has perdido! La palabra era:", palabra_random) #Informamos al jugador que ha perdido el juego y mostramos la palabra correcta
         
        