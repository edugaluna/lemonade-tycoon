# SESION 1: Comprar insumos (30 min - Sin IA)
# ===========================================
# Objetivo: El jugador empieza con $20 y compra insumos para el dia.

# ===========================================
# ARTE ASCII - Menu principal
# ===========================================
# Te voy a dejar el arte ASCII listo para que solo lo copies y pegues
# en tus print(). Rellena los datos donde veas los {}

puesto_ascii = """
     ________________
    |  LEMONADE      |
    |  STAND v1.0    |
    |  _________     |
    | |         |    |
    | |  🍋🥤   |    |
    | |_________|    |
    |________________|
    |   ||     ||    |
    |___||_____||____|
"""
# Para usarlo: print(puesto_ascii)

cartel_inventario = """
╔═══════════════════════════════╗
║         TU INVENTARIO         ║
╠═══════════════════════════════╣
║ Dinero:              ${:.2f}  ║
║ Limones:             {}       ║
║ Azucar (cucharadas): {}       ║
║ Vasos:               {}       ║
╚═══════════════════════════════╝
"""
# Para usarlo: print(cartel_inventario.format(dinero, limones, azucar, vasos))

# ===========================================
# LOGICA DEL JUEGO - completa esto
# ===========================================

# 1. Variables iniciales
#    - dinero = 20.0
#    - limones = 0
#    - azucar = 0
#    - vasos = 0

# 2. Mostrar el puesto y el inventario inicial
#    print(puesto_ascii)
#    print(cartel_inventario.format(dinero, limones, azucar, vasos))

# 3. Mostrar precios y preguntar cuantos limones
#    print("--- PRECIOS ---")
#    print("Limon:     $0.50 c/u")
#    print("Azucar:    $0.15 por cucharada")
#    print("Vaso:      $0.25 c/u")
#    cantidad = int(input("> Cuantos limones quieres comprar? "))

# 4. Validar que alcance el dinero, comprar, restar, sumar a inventario

# 5. Repetir para azucar y vasos

# 6. Mostrar inventario final

dinero=20.0
limones=0
azucar=0
vasos=0

print(puesto_ascii)
print(cartel_inventario.format(dinero, limones, azucar, vasos)) # muesta inventario inicial

# --Lista de precios--
print("--- PRECIOS ---")
print("Limon:     $0.50 c/u")
print("Azucar:    $0.15 por cucharada")
print("Vaso:      $0.25 c/u")

# Validar que alcance el dinero, comprar, restar, sumar a inventario

while True:
    if dinero <= 0:
        print("No tienes suficiente dinero para comprar más insumos.")
        break

    print("--- INVENTARIO ---")
    print("Dinero disponible: ${:.2f}".format(dinero))
    print("Limones: {}".format(limones))
    print("Azucar: {}".format(azucar))
    print("Vasos: {}".format(vasos))
    print("--- MENU DE COMPRAS ---")
    print("Elige que insumo quieres comprar:")
    print("1. Limones")
    print("2. Azucar")
    print("3. Vasos")
    print("4. Salir")
    eleccion = int(input("> "))
    if eleccion < 1 or eleccion > 4:
        print("Opcion invalida. Por favor elige una opcion valida.")
        continue
    if eleccion == 1:
        cantidadLimon = int(input("> Cuantos limones quieres comprar? "))
        costo_limones = cantidadLimon * 0.50
        if costo_limones <= dinero:
            dinero -= costo_limones
            limones += cantidadLimon
        else:
            print("No tienes suficiente dinero para comprar esa cantidad de limones.")
    elif eleccion == 2:
        cantidadAzucar = int(input("> Cuantas cucharadas de azucar quieres comprar? "))
        costo_azucar = cantidadAzucar * 0.15
        if costo_azucar <= dinero:
            dinero -= costo_azucar
            azucar += cantidadAzucar
        else:
            print("No tienes suficiente dinero para comprar esa cantidad de azucar.")
    elif eleccion == 3:
        cantidadVasos = int(input("> Cuantos vasos quieres comprar? "))
        costo_vasos = cantidadVasos * 0.25
        if costo_vasos <= dinero:
            dinero -= costo_vasos
            vasos += cantidadVasos
        else:
            print("No tienes suficiente dinero para comprar esa cantidad de vasos.")
    if eleccion == 4:
        break
    
    

print(cartel_inventario.format(dinero, limones, azucar, vasos)) # muestra inventario final