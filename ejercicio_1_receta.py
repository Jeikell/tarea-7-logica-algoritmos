# Entrada
personas = int(input("¿Para cuántas personas se cocinará? "))
arroz_original = float(input("Gramos de arroz para 4 personas: "))
carne_original = float(input("Gramos de carne para 4 personas: "))
salsa_original = float(input("Mililitros de salsa para 4 personas: "))

# Proceso
factor_ajuste = personas / 4
arroz_necesario = arroz_original * factor_ajuste
carne_necesaria = carne_original * factor_ajuste
salsa_necesaria = salsa_original * factor_ajuste

# Salida
print(f"Arroz necesario: {arroz_necesario:.2f} g")
print(f"Carne necesaria: {carne_necesaria:.2f} g")
print(f"Salsa necesaria: {salsa_necesaria:.2f} mL")
