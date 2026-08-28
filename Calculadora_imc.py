def obtener_dato_valido(promprt_texto, tipo_dato=float):
    """
    Solicita un dato al usuario, valida que no esté vacío y 
    que pueda convertirse al tipo de dato solicitado.
    """
    while True:
        entrada = input(promprt_texto).strip()
        
        # Validación de campo vacío
        if not entrada:
            print("Error: El campo no puede estar vacío. Por favor, intenta de nuevo.")
            continue
            
        # Validación de tipo de dato numérico
        try:
            valor = tipo_dato(entrada)
            if valor <= 0:
                print("Error: Por favor ingresa un número mayor a cero.")
                continue
            return valor
        except ValueError:
            print(f"Error: Debes ingresar un número válido (ej. 25 o 1.75), no letras ni caracteres especiales.")

def calcular_imc(peso, estatura):
    """Calcula el Índice de Masa Corporal (IMC)."""
    return peso / (estatura ** 2)

def clasificar_imc(imc):
    """Retorna la categoría según el valor del IMC."""
    if imc < 18.5:
        return "Bajo peso"
    elif 18.5 <= imc < 25:
        return "Peso normal (Saludable)"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

def main():
    print("=" * 45)
    print("      CALCULADORA DE ÍNDICE DE MASA CORPORAL     ")
    print("=" * 45)
    
    # Captura de datos validados
    nombre = input("Ingresa tu nombre completo: ").strip()
    while not nombre:
        print("Error: El nombre no puede estar vacío.")
        nombre = input("Ingresa tu nombre completo: ").strip()
        
    edad = obtener_dato_valido("Ingresa tu edad (años): ", tipo_dato=int)
    peso = obtener_dato_valido("Ingresa tu peso (kg): ", tipo_dato=float)
    estatura = obtener_dato_valido("Ingresa tu estatura (metros, ej. 1.75): ", tipo_dato=float)
    
    # Cálculo y presentación de resultados
    imc = calcular_imc(peso, estatura)
    categoria = clasificar_imc(imc)
    
    print("\n" + "=" * 45)
    print("              RESULTADOS DEL IMC             ")
    print("=" * 45)
    print(f"Usuario: {nombre}")
    print(f"Edad: {edad} años")
    print(f"Peso: {peso:.2f} kg")
    print(f"Estatura: {estatura:.2f} m")
    print(f"IMC Calculado: {imc:.2f}")
    print(f"Clasificación: {categoria}")
    print("=" * 45)

if __name__ == "__main__":
    main()
input ()