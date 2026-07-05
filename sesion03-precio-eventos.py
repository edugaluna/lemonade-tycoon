# SESION 3: Elasticidad de precio + eventos aleatorios (30 min - Sin IA)
# =======================================================================
# Copia completa de la sesion 2 + nuevas funcionalidades

import random
import os

class LimonadaStand:
    def __init__(self):
        self.dinero = 20.0
        self.limones = 0
        self.azucar = 0
        self.vasos = 0
        self.dia = 1

    def mostrar_inventario(self):
        os.system('cls')
        print(f"""             Dia {self.dia}
╔═══════════════════════════════╗
║         TU INVENTARIO         ║
╠═══════════════════════════════╣
║ Dinero:              ${self.dinero:.2f}  ║
║ Limones:             {self.limones}       ║
║ Azucar (cucharadas): {self.azucar}       ║
║ Vasos:               {self.vasos}       ║
╚═══════════════════════════════╝
""")

    def comprar_insumos(self):
        os.system('cls')

        while True:
            print("--- PRECIOS ---")
            print("Limon:     $0.50 c/u")
            print("Azucar:    $0.15 por cucharada")
            print("Vaso:      $0.25 c/u")
            print("")

            if self.dinero <= 0:
                print("No tienes suficiente dinero para comprar mas insumos.")
                break

            print("--- INVENTARIO ---")
            print(f"Dinero disponible: ${self.dinero:.2f}")
            print(f"Limones: {self.limones}")
            print(f"Azucar: {self.azucar} cdas")
            print(f"Vasos: {self.vasos}")
            print("")
            print("--- MENU DE COMPRAS ---")
            print("Elige que insumo quieres comprar:")
            print("1. Limones")
            print("2. Azucar")
            print("3. Vasos")
            print("4. Salir")
            print("")
            eleccion = int(input("> "))

            if eleccion < 1 or eleccion > 4:
                print("Opcion invalida. Por favor elige una opcion valida.")
                continue
            if eleccion == 1:
                os.system('cls')
                cantidadLimon = int(input("> Cuantos limones quieres comprar? "))
                costo_limones = cantidadLimon * 0.50
                if costo_limones <= self.dinero:
                    self.dinero -= costo_limones
                    self.limones += cantidadLimon
                else:
                    print("No tienes suficiente dinero para comprar esa cantidad de limones.")
            elif eleccion == 2:
                os.system('cls')
                cantidadAzucar = int(input("> Cuantas cucharadas de azucar quieres comprar? "))
                costo_azucar = cantidadAzucar * 0.15
                if costo_azucar <= self.dinero:
                    self.dinero -= costo_azucar
                    self.azucar += cantidadAzucar
                else:
                    print("No tienes suficiente dinero para comprar esa cantidad de azucar.")
            elif eleccion == 3:
                os.system('cls')
                cantidadVasos = int(input("> Cuantos vasos quieres comprar? "))
                costo_vasos = cantidadVasos * 0.25
                if costo_vasos <= self.dinero:
                    self.dinero -= costo_vasos
                    self.vasos += cantidadVasos
                else:
                    print("No tienes suficiente dinero para comprar esa cantidad de vasos.")
            if eleccion == 4:
                break

    def simular_dia(self):
        climas = ["soleado", "nublado", "lluvioso", "caluroso"]
        clima = random.choice(climas)

        if clima == "soleado":
            clientes = random.randint(20, 40)
        elif clima == "nublado":
            clientes = random.randint(10, 25)
        elif clima == "lluvioso":
            clientes = random.randint(2, 10)
        elif clima == "caluroso":
            clientes = random.randint(30, 50)

        print(f"\nDia {self.dia} - Clima: {clima.upper()}")

        # --- NUEVO: EVENTO ALEATORIO (20% de probabilidad) ---
        # Usa random.random() que da un numero entre 0.0 y 1.0
        # Si es menor a 0.2, ocurre un evento
        # 
        # Eventos posibles (elige uno al azar con random.choice):
        #   - "Ola de calor" -> clientes = int(clientes * 1.5)
        #   - "Cliente grande descuenta $5" -> self.dinero -= 5
        #   - "Proveedor regala 5 limones" -> self.limones += 5
        #   - "Dia lento" -> clientes //= 2
        #
        # Muestra el evento con print para que el jugador sepa que paso
        if random.random() < 0.2:
            eventos = ["Ola de calor", "Cliente grande descuenta $5", "Proveedor regala 5 limones", "Dia lento"]
            evento = random.choice(eventos)
            if evento == "Ola de calor":
                clientes = int(clientes * 1.5)
                print("Evento: Ola de calor! Mas clientes hoy!")
            elif evento == "Cliente grande descuenta $5":
                self.dinero -= 5
                print("Evento: Cliente grande descuenta $5 de tu dinero!")
            elif evento == "Proveedor regala 5 limones":
                self.limones += 5
                print("Evento: Proveedor regala 5 limones!")
            elif evento == "Dia lento":
                clientes //= 2
                print("Evento: Dia lento, menos clientes hoy.")

        # --- NUEVO: ELASTICIDAD DE PRECIO ---
        precio = float(input("A que precio quieres vender cada limonada? $"))

        # Segun el precio, ajusta los clientes:
        # precio < 1.00 -> clientes = int(clientes * 1.2)  (barato = mas clientes)
        # 1.00 <= precio <= 2.00 -> sin cambio
        # 2.01 <= precio <= 4.00 -> clientes = int(clientes * 0.7)
        # precio > 4.00 -> clientes = int(clientes * 0.3)
        if precio < 1.00:
            clientes = int(clientes *1.2)
        elif 1.00 <= precio <= 2.00:
            pass
        elif 2.01 <= precio <= 4.00:
            clientes = int(clientes * 0.7)
        elif precio > 4.00:
            clientes = int(clientes * 0.3)
            
        clientes_reales = min(clientes, self.limones, self.vasos, self.azucar // 2)

        if clientes_reales <= 0:
            print("No tienes suficiente inventario para vender hoy.")
            return

        ingresos = clientes_reales * precio
        self.dinero += ingresos
        self.limones -= clientes_reales
        self.azucar -= clientes_reales * 2
        self.vasos -= clientes_reales

        print(f"Clientes atendidos: {clientes_reales}")
        print(f"Ingresos: ${ingresos:.2f}")
        print(f"Dinero total: ${self.dinero:.2f}")
        print(f"Limones restantes: {self.limones}")
        print(f"Azucar restante: {self.azucar}")
        print(f"Vasos restantes: {self.vasos}")

    def jugar(self):
        while True:
            self.mostrar_inventario()
            print("\n1. Comprar insumos")
            print("2. Simular dia")
            print("3. Salir")
            opcion = input("> ")

            if opcion == "1":
                self.comprar_insumos()
            elif opcion == "2":
                self.simular_dia()
                self.dia += 1
                input("\nPresiona Enter para continuar...")
            elif opcion == "3":
                break

juego = LimonadaStand()
juego.jugar()
