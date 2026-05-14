import multiprocessing
import time

def calcular_cuadrado(numero):
    """
    Función que simula una carga de trabajo pesada.
    Calcula el cuadrado de un número y pausa la ejecución.
    """
    resultado = numero * numero
    time.sleep(0.5) # Simula un proceso pesado que toma medio segundo
    print(f"Número {numero} procesado. Resultado: {resultado}")
    return resultado

if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 6, 7, 8]

    print("Iniciando procesamiento paralelo...")
    inicio = time.time()

    # Se crea un 'Pool' de procesos que utilizará los núcleos disponibles en la CPU
    with multiprocessing.Pool() as pool:
        # map reparte la lista de números entre los diferentes procesos
        pool.map(calcular_cuadrado, numeros)

    fin = time.time()
    print(f"\nTiempo total de ejecución: {fin - inicio:.2f} segundos")