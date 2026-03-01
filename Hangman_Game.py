import random

# 🎨 GALERÍA DE ARTE
banco_palabras = ["GATO", "PERRO", "PYTHON", "PROGRAMACION", "AVION", "MURCIELAGO", "RAPTOR"]
dibujos_ahorcado = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========
    """
]

# 🔄 BUCLE PRINCIPAL DE LA APLICACIÓN
while True:
    
    # FASE 1: Inicialización
    palabra_secreta = random.choice(banco_palabras)
    oculto = ["_"] * len(palabra_secreta)
    intentos_maximos = 6
    errores = 0
    letras_acertadas = 0
    
    # NUEVO: Creamos una lista vacía para guardar las letras que el jugador vaya tecleando
    letras_usadas = [] 

    print("\n" + "="*40)
    print("🎮 ¡NUEVA PARTIDA DEL AHORCADO! 🎮")
    print(dibujos_ahorcado[0])
    print("Palabra: " + " ".join(oculto))

    # FASE 2: El Ciclo de la Partida
    while errores < intentos_maximos and letras_acertadas < len(palabra_secreta):
        
        # FASE 3: Pedir letra
        letra_jugador = input("\nAdivina una letra: ").upper()
        
        # NUEVO: Verificamos si la letra ya está en nuestra lista de letras usadas
        if letra_jugador in letras_usadas:
            print("⚠️ ¡Ya intentaste con la letra '" + letra_jugador + "'! Intenta con otra.")
            continue # Esto hace que el ciclo vuelva al inicio sin castigar al jugador
        
        # NUEVO: Si la letra es nueva, la agregamos a la lista de usadas
        letras_usadas.append(letra_jugador)
        
        hubo_acierto = 0
        
        # FASE 4: Comprobar letra
        for indice in range(len(palabra_secreta)):
            if letra_jugador == palabra_secreta[indice]:
                # Como ya validamos las repetidas arriba, aquí siempre será un "_"
                oculto[indice] = letra_jugador
                hubo_acierto = 1
                letras_acertadas += 1
                    
        # FASE 5: Mostrar Progreso
        if hubo_acierto == 0:
            errores += 1
            print("\n❌ ¡Letra incorrecta!")
        else:
            print("\n✅ ¡Bien hecho!")
            
        print(dibujos_ahorcado[errores])
        print("Palabra: " + " ".join(oculto))
        
        # NUEVO: Le mostramos al jugador su historial de letras para ayudarlo
        print("Letras usadas: " + "-".join(letras_usadas))
        print("Te quedan " + str(intentos_maximos - errores) + " intentos.")

    # FASE 6: Resultado
    print("\n" + "="*40)
    if letras_acertadas == len(palabra_secreta):
        print("🏆 ¡FELICIDADES! Has salvado al monigote.")
        print("La palabra era: " + palabra_secreta)
    else:
        print("💀 FIN DEL JUEGO. Te has ahorcado.")
        print("La palabra secreta era: " + palabra_secreta)

    # FASE 7: ¿Jugar de nuevo?
    respuesta = input("\n¿Quieres jugar de nuevo? (S/N): ").upper()
    if respuesta != "S":
        print("¡Gracias por jugar! Hasta la próxima. 👋")
        break