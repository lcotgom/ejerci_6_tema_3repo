import random
import math

def main():
    # Pedir al usuario la cantidad de números
    n = int(input("Introduce la cantidad de números decimales (mínimo 1000): "))
    
    if n < 1000:
        print("El número debe ser al menos 1000.")
        return
    
    # Generar lista de números aleatorios entre 0 y 1
    numeros = [random.random() for _ in range(n)]
    
    # Calcular media
    media = sum(numeros) / n
    
    # Calcular varianza (fórmula: sum((x - media)^2)/ (n-1))
    varianza = sum((x - media) ** 2 for x in numeros) / (n - 1)
    
    # Calcular desviación estándar
    desviacion = math.sqrt(varianza)
    
    # Mostrar resultados
    print(f"Se generaron {n} números aleatorios entre 0 y 1.")
    print(f"Media: {media}")
    print(f"Varianza: {varianza}")
    print(f"Desviación estándar: {desviacion}")

if __name__ == "__main__":
    main()