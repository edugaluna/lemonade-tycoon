# SESION 2: Ventas diarias + clima aleatorio (30 min - Sin IA)
# ============================================================
# POO: Primera clase del juego

import random
import os

class LimonadaStand:
    def __init__(self):
        # Inventario inicial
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

        # Validar que alcance el dinero, comprar, restar, sumar a inventario

        while True:
            # --Lista de precios--
            print("--- PRECIOS ---")
            print("Limon:     $0.50 c/u")
            print("Azucar:    $0.15 por cucharada")
            print("Vaso:      $0.25 c/u")
            print("")

            if self.dinero <= 0:
                print("No tienes suficiente dinero para comprar más insumos.")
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
        # CLIMA aleatorio
        climas = ["soleado", "nublado", "lluvioso", "caluroso"]
        clima = random.choice(climas)

        # Clientes segun el clima (usa random.randint)
        # soleado:  20-40
        # nublado:  10-25
        # lluvioso: 2-10
        # caluroso: 30-50
        # (completa esto)
        # 
        # si clima == "soleado":
        #   clientes = random.randint(20, 40)

        clientes = 0

        if clima == "soleado":
            clientes = random.randint(20, 40)
        elif clima == "nublado":
            clientes = random.randint(10, 25)
        elif clima == "lluvioso":
            clientes = random.randint(2, 10)
        elif clima == "caluroso":
            clientes = random.randint(30, 50)

        # Mostrar clima
        print(f"\nDia {self.dia} - Clima: {clima.upper()}")


        # Calcular clientes reales (limitar por inventario)
        # Cada limonada: 1 limon, 2 azucar, 1 vaso
       
        clientes_reales = min(self.limones, self.vasos, self.azucar // 2)
        # Preguntar precio
        precio = float(input("A que precio quieres vender cada limonada? $"))  # float(input("A que precio vendes cada limonada? $"))
        # Calcular ingresos
        ingresos = clientes_reales * precio
        # Actualizar inventario
        self.dinero += ingresos
        self.limones -= clientes_reales
        self.azucar -= clientes_reales * 2
        self.vasos -= clientes_reales
        # Mostrar resumen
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

# Arrancar juego
juego = LimonadaStand()
juego.jugar()
