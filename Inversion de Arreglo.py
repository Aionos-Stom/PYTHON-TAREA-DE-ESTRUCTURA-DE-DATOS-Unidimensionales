def invertir_arreglo():
 
 

    numeros = []
    
    # Lectura de datos
    print("Ingrese 6 numeros:")
    for i in range(6):
        num = float(input(f"Numero {i+1}: "))
        numeros.append(num)
    
    # Proceso: Inversion
    numeros_invertidos = numeros[::-1] 
    
    # Salidas
    print(f"\n--- ARREGLO INVERTIDO ---")
    print(f"Original: {numeros}")
    print(f"Invertido: {numeros_invertidos}")
    
    # Alternativa manual 
    print(f"\n--- INVERSION MANUAL ---")
    invertido_manual = []
    for i in range(len(numeros)-1, -1, -1):
        invertido_manual.append(numeros[i])
    print(f"Invertido (manual): {invertido_manual}")
    
    return numeros, numeros_invertidos

# Ejecutar
invertir_arreglo()