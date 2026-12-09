# Entrada
transporte = float(input("Costo del transporte en colones: "))
hospedaje = float(input("Costo del hospedaje en colones: "))
alimentacion = float(input("Costo de la alimentación en colones: "))
participantes = int(input("Cantidad de participantes (mayor que 0): "))
dias = int(input("Cantidad de días del viaje (mayor que 0): "))

# Proceso
costo_total = transporte + hospedaje + alimentacion
costo_por_persona = costo_total / participantes
costo_diario_grupo = costo_total / dias
costo_diario_persona = costo_diario_grupo / participantes

# Salida
print(f"Costo total del viaje: ₡{costo_total:.2f}")
print(f"Costo del viaje por persona: ₡{costo_por_persona:.2f}")
print(f"Costo diario del grupo: ₡{costo_diario_grupo:.2f}")
print(f"Costo diario por persona: ₡{costo_diario_persona:.2f}")
