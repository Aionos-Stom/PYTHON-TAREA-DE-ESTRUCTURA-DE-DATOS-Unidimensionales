def analisis_temperaturas():
    # Entradas
    temperaturas = []
    
    # Proceso: Lectura de datos
    print("Ingrese las temperaturas de 10 dias:")
    for i in range(10):
        temp = float(input(f"Dia {i+1}: "))
        temperaturas.append(temp)
    
    # Proceso: Calculos
    temp_maxima = max(temperaturas)
    temp_minima = min(temperaturas)
    promedio = sum(temperaturas) / len(temperaturas)
    dias_sobre_30 = sum(1 for temp in temperaturas if temp > 30)
    
    # Salidas
    print(f"\n--- ANALISIS DE TEMPERATURAS ---")
    print(f"Temperatura mas alta: {temp_maxima}°C")
    print(f"Temperatura mas baja: {temp_minima}°C")
    print(f"Promedio: {promedio:.2f}°C")
    print(f"Dias sobre 30°C: {dias_sobre_30}")
    
    return temperaturas, temp_maxima, temp_minima, promedio, dias_sobre_30

# Ejecutar funcion
analisis_temperaturas()