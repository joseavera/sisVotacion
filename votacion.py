import concurrent.futures
import threading

# Diccionario para almacenar votos
candidatos = {
    "Candidato_1": 0,
    "Candidato_2": 0,
    "Candidato_3": 0
}

# Lista para llevar el registro de los votantes que ya votaron
votantes = []

# Bloqueo para asegurar que solo un hilo modifique el diccionario de candidatos a la vez
lock = threading.Lock()

def votar(candidato, votante):
    """
    Función que simula una votación para un candidato. Verifica si el votante ya votó
    y asegura que el acceso al diccionario de candidatos sea seguro en entornos concurrentes.
    """
    with lock:  # Adquiere el bloqueo para proteger el acceso a recursos compartidos
        if votante in votantes:
            print(f"{votante} ya ha emitido su voto.")
        elif candidato in candidatos:
            candidatos[candidato] += 1
            votantes.append(votante)
            print(f"Voto registrado para {candidato} por {votante}.")
        else:
            print("Candidato no válido.")

def mostrar_resultados():
    """
    Función que muestra los resultados finales de la votación.
    """
    print("\nResultados finales de la votación:")
    for candidato, votos in candidatos.items():
        print(f"{candidato}: {votos} votos")

# Lista de votos simulados
votos_simulados = [
    ("Candidato_1", "Votante_1"),
    ("Candidato_2", "Votante_2"),
    ("Candidato_1", "Votante_3"),
    ("Candidato_1", "Votante_4"),
    ("Candidato_2", "Votante_1"),  # Votante_1 ya ha votado, debería ser ignorado
    ("Candidato_3", "Votante_5"),
    ("Candidato_3", "Votante_6")
]

# Ejecución concurrente de votos
with concurrent.futures.ThreadPoolExecutor() as executor:
    # Ejecuta cada voto en un hilo diferente
    futures = [executor.submit(votar, candidato, votante) for candidato, votante in votos_simulados]
    concurrent.futures.wait(futures)  # Espera a que todas las tareas terminen

# Mostrar resultados finales
mostrar_resultados()
