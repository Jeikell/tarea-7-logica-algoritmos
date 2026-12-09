# Entrada
cantidad_afiches = int(input("Cantidad de afiches: "))
precio_afiche = float(input("Precio por afiche en colones: "))
cantidad_volantes = int(input("Cantidad de volantes: "))
precio_volante = float(input("Precio por volante en colones: "))
porcentaje_impuesto = float(input("Porcentaje de impuesto: "))

# Proceso
costo_afiches = cantidad_afiches * precio_afiche
costo_volantes = cantidad_volantes * precio_volante
subtotal = costo_afiches + costo_volantes
impuesto = subtotal * (porcentaje_impuesto / 100)
total = subtotal + impuesto

# Salida
print(f"Costo de los afiches: ₡{costo_afiches:.2f}")
print(f"Costo de los volantes: ₡{costo_volantes:.2f}")
print(f"Subtotal de impresión: ₡{subtotal:.2f}")
print(f"Monto del impuesto: ₡{impuesto:.2f}")
print(f"Total por pagar: ₡{total:.2f}")
