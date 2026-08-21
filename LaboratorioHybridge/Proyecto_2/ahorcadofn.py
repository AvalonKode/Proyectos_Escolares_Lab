
import unicodedata
import random
from google import genai

client = genai.Client(api_key="AIzaSyBc3QmWm21ejlMfSTYc5WAf-JZf5Ka5_sA")

# --- Configuración de la Generación ---
def obtener_palabra_ia():
    categorias = ["programacion", "tecnologia", "computadora", "software", "hardware", "desarrollo", "algoritmo", "codigo", "redes", "inteligencia"
                   "artificial", "datos", "sistema", "operativo", "aplicacion", "web", "movil", "juego", "base de datos", "seguridad"]
    tema = random.choice(categorias)
    
    
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview", # ¡Confirmado y corregido!
            config={
                'temperature': 1.2, # Elevamos la temperatura para variar las palabras
                'top_p': 0.95,
            },
            contents=f"Genera solo una palabra aleatoria corta relacionada con {tema} en español, sin acentos ni puntos ni texto adicional"
        )
        # .strip() elimina espacios o saltos de línea invisibles (\n)
        palabra = response.text.lower().strip()
        
        #--- proceso para quitar acentos ---
        # 1. Normalizamos a forma NFD (separa la letra de su tilde)
        # 2. Codificamos a ASCII ignorando los caracteres no ASCII (las tildes)
        # 3. Decodificamos de nuevo a UTF-8 para obtener la palabra sin acentos ES DECIR STRING NORMAL SIN ACENTOS
        palabra_limpia = unicodedata.normalize('NFD', palabra)
        palabra_sin_acentos = palabra_limpia.encode('ascii', 'ignore').decode('utf-8')
        return palabra_sin_acentos
    except Exception as e:
        return "teclado" # Palabra de respaldo por si falla la conexión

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
    

# --- DIBUJOS ---
AHORCADO_3D = [
    # 0 vidas (Game Over)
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
    """, 
    # 1 vida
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
    """, 
    # 2 vidas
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
    """, 
    # 3 vidas (Inicio)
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
    """
]

#Bucle principal del juego
while True:                
    palabra_random = obtener_palabra_ia()
    letras_adivinadas = [] #Lista para almacenar las letras adivinadas por el usuario
    vidas = 3 #Numero de vidas que tiene el jugador para adivinar la palabra

#Inicia Bucle de Juego


    # Cambiamos vidas >= 0 por vidas > 0 para que no pida letra cuando el juego terminó
    while vidas > 0:
        print('\n'*30)
        # Ajustamos el índice para que vidas 3 muestre el dibujo inicial
        print(AHORCADO_3D[vidas]) 
        print(f"Vidas restantes: {vidas}")
        print('------------------------')
        
        dibujar_tablero(letras_adivinadas)
        
        if ganar(letras_adivinadas):
            print(f"¡Felicidades! La palabra era: {palabra_random}")
            break
        
        letra = input("Ingresa una letra: ").lower()
        
        
        if len(letra) != 1 or not letra.isalpha():
            print('Por favor, ingrese solo una letra')
            continue # Salta al inicio del ciclo sin restar vida
        
        # Validamos si la letra ya se intentó o si no está en la palabra
        if letra in letras_adivinadas:
            print("Ya intentaste esa letra.")
            continue # Salta al inicio del ciclo sin restar vida
            
            
        #Logica de acierto o error    
        if letra not in palabra_random:
            vidas -= 1
            print("¡Error! Pierdes una vida.")
        
        letras_adivinadas.append(letra)

    if vidas == 0:
        print('\n'*30)
        print(AHORCADO_3D[0]) # Dibujo de Game Over
        print("¡Has perdido! La palabra era:", palabra_random) 
    
    jugar_nuevamente = input("¿Quieres jugar de nuevo? (si/no): ")
    if jugar_nuevamente.lower() != "si":
        print("¡Gracias por jugar! ¡Hasta la próxima!") 
        break