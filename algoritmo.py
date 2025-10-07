# Algoritmo: Planificación de actividades diarias según el clima
# Autor: Natalie Feria Díaz, Bairon Gonzalez, Jazmin Trujillo
# Descripción: Este programa sugiere actividades dependiendo del clima ingresado por el usuario.
# Incluye estructuras condicionales y ciclos para representar decisiones y repeticiones.

# Lista de climas posibles
climas = ["soleado", "lluvioso", "nublado", "frío", "ventoso"]

# Ciclo principal
while True:
    print("\n--- Planificador de Actividades Diarias ---")
    clima = input("Ingrese el clima actual (soleado, lluvioso, nublado, frío, ventoso): ").lower()

    if clima not in climas:
        print("⚠️ Clima no reconocido. Intente de nuevo.")
        continue  # Vuelve a pedir un clima válido

    # Condicionales de decisión según el clima
    if clima == "soleado":
        print("☀️ Hoy es un buen día para salir a correr o pasear con amigos.")
    elif clima == "lluvioso":
        print("🌧️ Mejor quedarse en casa, leer un libro o ver una película.")
    elif clima == "nublado":
        print("☁️ Un día tranquilo, ideal para estudiar o trabajar en tus proyectos.")
    elif clima == "frío":
        print("❄️ No olvides tu abrigo. Puedes disfrutar de una bebida caliente.")
    elif clima == "ventoso":
        print("💨 Evita salir en bicicleta. Es mejor realizar actividades bajo techo.")

    # Pregunta si desea continuar
    opcion = input("\n¿Desea consultar otro clima? (sí/no): ").lower()
    if opcion != "sí":
        print("👋 Gracias por usar el planificador. ¡Ten un excelente día!")
        break
