# Captura de datos
nombre = input("Ingresa tu nombre (s): ")
apellido_paterno = input("Ingresa tu apellido paterno: ")
apellido_materno = input("Ingresa tu apellido materno: ")
edad = int(input("Ingresa tu edad: "))
peso = float(input("Ingresa tu peso en kg: "))
estatura = float(input("Ingresa tu estatura en metros: "))

# Procesamiento de datos (Formateo de texto y cálculo)
nombre_completo = f"{nombre} {apellido_paterno} {apellido_materno}".title()
imc = peso / (estatura ** 2)

# Despliegue de resultados con f-strings
print("\n" + "=" * 40)
print("        REPORTE DE SALUD / IMC")
print("=" * 40)
print(f"Nombre del usuario : {nombre_completo}")
print(f"Edad               : {edad} años")
print(f"Peso               : {peso} kg")
print(f"Estatura           : {estatura} m")
print(f"IMC Calculado      : {imc:.2f}")
print("=" * 40)
