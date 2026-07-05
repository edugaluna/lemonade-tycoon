# SESION 4: Objetivos diarios + game over (30 min - Sin IA)
# ==========================================================
# Cada dia el juego te pone una meta. Si no la cumples, perdiste.

import random
import os

class LimonadaStand:
    def __init__(self):
        self.dinero = 20.0
        self.limones = 10
        self.azucar = 20
        self.vasos = 10
        self.dia = 1
        self.objetivo = ""
        self.meta = 0
        self.ganando_hoy = 0  # Nueva variable para guardar el dinero ganado hoy
        self.limonadas_vendidas = 0  # Nueva variable para contar limonadas vendidas

    def generar_objetivo(self):
        # Objetivos posibles:
        # 1. "Gana $X en este dia"  (X = random entre 10 y 30)
        # 2. "Vende X limonadas"    (X = random entre 5 y 20)
        # 3. "Termina el dia con al menos $X" (X = random entre 25 y 50)
        # Elige uno al azar con random.choice y guardalo en self.objetivo y self.meta
        objetivos = [f"Gana ${random.randint(10,30)} en este dia", f"Vende {random.randint(5,20)} limonadas", f"Termina el dia con al menos ${random.randint(25,50)}" ] 
        self.objetivo = random.choice(objetivos)
        # Determinar la meta basada en el objetivo elegido
        if self.objetivo.startswith("Gana $"): 
            self.meta = int(self.objetivo.split("$")[1].split()[0]) # Extrae el numero despues del $ y antes de "en este dia"
        elif self.objetivo.startswith("Vende "):
            self.meta = int(self.objetivo.split()[1]) # Extrae el numero despues de "Vende" y antes de "limonadas"
        elif self.objetivo.startswith("Termina el dia con al menos $"):
            self.meta = int(self.objetivo.split("$")[1]) # Extrae el numero despues del $ y antes de "Termina el dia con al menos $"
    def mostrar_objetivo(self):
        # Muestra el objetivo del dia actual
        print(f"Objetivo del dia {self.dia}: {self.objetivo}")

    def verificar_objetivo(self):
        # Revisa si se cumplio el objetivo
        # Si no se cumplio: muestra mensaje de game over y reinicia
        # Si se cumplio: felicita y sigue
        if self.dia == 1:
            print("(Dia de tutorial - no hay penalizacion)")
            return
        if self.objetivo.startswith("Gana $"):
            if self.ganando_hoy < self.meta:
                print(f"Game Over! No ganaste ${self.meta} hoy.")
                self.reiniciar()
            else:
                print(f"Felicidades! Cumpliste el objetivo de ganar ${self.meta} hoy.")
        elif self.objetivo.startswith("Vende "):
            if self.limonadas_vendidas < self.meta:
                print(f"Game Over! No vendiste {self.meta} limonadas hoy.")
                self.reiniciar()
            else:
                print(f"Felicidades! Cumpliste el objetivo de vender {self.meta} limonadas hoy.")
        elif self.objetivo.startswith("Termina el dia con al menos $"):
            if self.ganando_hoy < self.meta:
                print(f"Game Over! No terminaste el dia con al menos ${self.meta}.")
                self.reiniciar()
            else:
                print(f"Felicidades! Cumpliste el objetivo de terminar el dia con al menos ${self.meta}.")

    def reiniciar(self):
        # Vuelve todo a los valores iniciales
        self.dinero = 20.0
        self.limones = 0
        self.azucar = 0
        self.vasos = 0
        self.dia = 1
        self.limonadas_vendidas = 0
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

        # Mostrar objetivo del dia
        self.mostrar_objetivo()

        # Evento aleatorio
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
        precio = float(input("A que precio quieres vender cada limonada? $"))

        # Elasticidad de precio
        if precio < 1.00:
            clientes = int(clientes * 1.2)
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
        self.ganando_hoy = ingresos  # Dinero ganado hoy
        self.limonadas_vendidas = clientes_reales  # Guardar cuantas limonadas se vendieron para verificar objetivo
        print(f"Clientes atendidos: {clientes_reales}")
        print(f"Ingresos: ${ingresos:.2f}")
        print(f"Dinero total: ${self.dinero:.2f}")
        print(f"Limonadas vendidas hoy: {self.limonadas_vendidas}")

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
                self.generar_objetivo()
                self.simular_dia()
                self.verificar_objetivo()
                self.dia += 1
                input("\nPresiona Enter para continuar...")
            elif opcion == "3":
                break

juego = LimonadaStand()
juego.jugar()
