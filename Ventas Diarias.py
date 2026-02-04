def ventas_semana():
    # Entradas
    ventas = []
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    
    # Proceso: Lectura de datos con validación
    print("Ingrese las ventas de la semana:")
    for i in range(7):
        while True:
            try:
                venta = float(input(f"{dias_semana[i]}: $"))
                if venta < 0:
                    print("Error: La venta no puede ser negativa.")
                    continue
                ventas.append(venta)
                break
            except ValueError:
                print("Error: Ingrese un número válido.")
    
    # Proceso: Calculos
    total_semana = sum(ventas)
    promedio_diario = total_semana / 7
    venta_maxima = max(ventas)
    dia_maximo = dias_semana[ventas.index(venta_maxima)]
    
    # Salidas

    print("RESULTADOS")

    print(f"\nTotal vendido en la semana: ${total_semana:,.2f}")
    print(f"Promedio diario: ${promedio_diario:,.2f}")
    print(f"Día con venta máxima: {dia_maximo} (${venta_maxima:,.2f}")
    print(f"{'='*50}")
    
    return ventas, total_semana, promedio_diario, dia_maximo, venta_maxima

# Ejecutar funcion
if __name__ == "__main__":
    ventas_semana()
