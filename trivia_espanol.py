#!/usr/bin/env python3
"""
Juego de Trivia Simple en Español
Simple Trivia Game in Spanish
"""

import random

def mostrar_bienvenida():
    """Muestra el mensaje de bienvenida del juego."""
    print("=" * 50)
    print("¡BIENVENIDO AL JUEGO DE TRIVIA!")
    print("=" * 50)
    print("Responde las preguntas correctamente para ganar puntos.")
    print("Cada pregunta vale 10 puntos.")
    print("=" * 50)
    print()

def obtener_preguntas():
    """Retorna una lista de preguntas de trivia en español."""
    preguntas = [
        {
            "pregunta": "¿Cuál es la capital de España?",
            "opciones": ["A) Barcelona", "B) Madrid", "C) Sevilla", "D) Valencia"],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Quién escribió 'Don Quijote de la Mancha'?",
            "opciones": ["A) Gabriel García Márquez", "B) Pablo Neruda", "C) Miguel de Cervantes", "D) Jorge Luis Borges"],
            "respuesta": "C"
        },
        {
            "pregunta": "¿Cuál es el río más largo del mundo?",
            "opciones": ["A) Nilo", "B) Yangtsé", "C) Misisipi", "D) Amazonas"],
            "respuesta": "D"
        },
        {
            "pregunta": "¿En qué año llegó Cristóbal Colón a América?",
            "opciones": ["A) 1492", "B) 1500", "C) 1485", "D) 1510"],
            "respuesta": "A"
        },
        {
            "pregunta": "¿Cuál es el planeta más grande del sistema solar?",
            "opciones": ["A) Marte", "B) Saturno", "C) Júpiter", "D) Urano"],
            "respuesta": "C"
        },
        {
            "pregunta": "¿Qué instrumento toca un guitarrista?",
            "opciones": ["A) Piano", "B) Violín", "C) Guitarra", "D) Flauta"],
            "respuesta": "C"
        },
        {
            "pregunta": "¿Cuál es el animal terrestre más rápido?",
            "opciones": ["A) León", "B) Guepardo", "C) Tigre", "D) Caballo"],
            "respuesta": "B"
        },
        {
            "pregunta": "¿Cuántos colores tiene el arcoíris?",
            "opciones": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "respuesta": "C"
        },
        {
            "pregunta": "¿Cuál es el país más grande del mundo?",
            "opciones": ["A) China", "B) Estados Unidos", "C) Canadá", "D) Rusia"],
            "respuesta": "D"
        },
        {
            "pregunta": "¿Qué elemento químico tiene el símbolo 'O'?",
            "opciones": ["A) Oro", "B) Oxígeno", "C) Osmio", "D) Olivo"],
            "respuesta": "B"
        }
    ]
    return preguntas

def jugar_trivia():
    """Función principal del juego de trivia."""
    mostrar_bienvenida()
    
    preguntas = obtener_preguntas()
    random.shuffle(preguntas)
    
    puntaje = 0
    total_preguntas = len(preguntas)
    
    for i, pregunta in enumerate(preguntas, 1):
        print(f"\nPregunta {i}/{total_preguntas}:")
        print(pregunta["pregunta"])
        print()
        
        for opcion in pregunta["opciones"]:
            print(opcion)
        
        print()
        
        # Obtener respuesta del usuario
        while True:
            respuesta_usuario = input("Tu respuesta (A/B/C/D): ").strip().upper()
            if respuesta_usuario in ["A", "B", "C", "D"]:
                break
            print("Por favor, ingresa una opción válida (A, B, C o D).")
        
        # Verificar respuesta
        if respuesta_usuario == pregunta["respuesta"]:
            print("¡Correcto! 🎉")
            puntaje += 10
        else:
            print(f"Incorrecto. La respuesta correcta era: {pregunta['respuesta']}")
        
        print(f"Puntaje actual: {puntaje}")
        print("-" * 50)
    
    # Mostrar resultado final
    print("\n" + "=" * 50)
    print("¡JUEGO TERMINADO!")
    print("=" * 50)
    print(f"Puntaje final: {puntaje}/{total_preguntas * 10}")
    
    porcentaje = (puntaje / (total_preguntas * 10)) * 100
    
    if porcentaje == 100:
        print("¡Excelente! ¡Perfecto! 🏆")
    elif porcentaje >= 70:
        print("¡Muy bien! 👏")
    elif porcentaje >= 50:
        print("Bien hecho! 👍")
    else:
        print("Sigue practicando! 💪")
    
    print("=" * 50)

if __name__ == "__main__":
    jugar_trivia()
