# ================================================
# Sistema de locales: Esquina, Parque, Playa, Centro
import random
import os
import time
import threading

try:
    import winsound
    HAY_SONIDO = True
except ImportError:
    HAY_SONIDO = False
    print("(Sonidos desactivados - no estas en Windows)")

# ===========================================
# FUNCIONES DE ANIMACION 
# ===========================================

def animacion_cargando(segundos=1):
    for i in range(11):
        barras = "\u2588" * i + "\u2591" * (10 - i)
        print(f"\r[{barras}] {i*10}%", end="")
        time.sleep(segundos / 10)
    print()

def animacion_escribir(texto, velocidad=0.05):
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(velocidad)
    print()

def animacion_monedas():
    for _ in range(4):
        print("\r $ $ $ ", end="", flush=True)
        time.sleep(0.12)
        print("\r$  $  $", end="", flush=True)
        time.sleep(0.12)
    print()

def animacion_game_over():
    for _ in range(3):
        print("\r*** GAME OVER ***", end="", flush=True)
        time.sleep(0.3)
        print("\r                 ", end="", flush=True)
        time.sleep(0.3)
    print("\r*** GAME OVER ***")

def animacion_clientes(atendidos, total):
    for i in range(atendidos):
        for paso in range(6):
            espacios = " " * paso
            print(f"\r{espacios}\u263a  \u2192  \U0001f964", end="", flush=True)
            time.sleep(0.08)
        print(f"\r\u2713 Cliente {i+1} de {total} atendido")
        time.sleep(0.15)

def sonido_compra():
    if HAY_SONIDO:
        winsound.Beep(800, 100)
        winsound.Beep(1000, 100)

def sonido_venta():
    if HAY_SONIDO:
        winsound.Beep(600, 50)
        time.sleep(0.05)
        winsound.Beep(800, 50)

def sonido_error():
    if HAY_SONIDO:
        winsound.Beep(200, 300)

def sonido_exito():
    if HAY_SONIDO:
        winsound.Beep(523, 100)
        winsound.Beep(659, 100)
        winsound.Beep(784, 150)

musica_activada = True

def musica_fondo():
    global musica_activada
    melodia = [
        (262, 200), (294, 200), (330, 200), (349, 200),
        (392, 400), (392, 400), (349, 200), (330, 200),
        (294, 200), (262, 200), (294, 200), (330, 200),
        (349, 400), (349, 400), (330, 200), (294, 200),
    ]
    if not HAY_SONIDO:
        return
    while musica_activada:
        for freq, dur in melodia:
            if not musica_activada:
                return
            winsound.Beep(freq, dur)

def iniciar_musica():
    hilo = threading.Thread(target=musica_fondo, daemon=True)
    hilo.start()

def detener_musica():
    global musica_activada
    musica_activada = False

# ===========================================
# CLASE DEL JUEGO
# ===========================================  

class LimonadaStand:
    def __init__(self):
        self.dinero = 20.0
        self.limones = 10
        self.azucar = 20
        self.vasos = 10
        self.dia = 1
        self.objetivo = ""
        self.meta = 0
        self.ganando_hoy = 0
        self.limonadas_vendidas = 0

        # --- Sistema de mejoras ---
        self.upgrades = {
            "cartel": 0,
            "jarras": 0,
            "receta": 0
        }
        self.costos = {
            "cartel": [10, 20, 30],
            "jarras": [15, 30, 45],
            "receta": [20, 40, 60]
        }

        # --- Sistema de locales ---
        # Escribe aqui la estructura de datos de los locales
        self.locales = {
            'Esquina': {
                'Costo':50,
                'Multiplicador': 1,
                'Comprado': True
            },
            'Parque': {
                'Costo':120,
                'Multiplicador': 1.5,
                'Comprado': False
            },
            'Playa': {
                'Costo':300,
                'Multiplicador': 2,
                'Comprado': False
            },
            'Centro': {
                'Costo':500,
                'Multiplicador': 3,
                'Comprado': False
            },
        }
        self.local_actual = "Esquina"
        

    def mostrar_inventario(self):
        os.system('cls')
        ancho = 42
        l1 = f"  Dinero:              ${self.dinero:<6.2f}"
        l2 = f"  Limones:             {self.limones:<5}"
        l3 = f"  Azucar (cucharadas): {self.azucar:<5}"
        l4 = f"  Vasos:               {self.vasos:<5}"
        l5 = f"  Cartel:              Nvl {self.upgrades['cartel']}"
        l6 = f"  Jarras:              Nvl {self.upgrades['jarras']}"
        l7 = f"  Receta:              Nvl {self.upgrades['receta']}"
        l8 = f"  Local actual:        {self.local_actual}"
        print(f"""             Dia {self.dia}
\u2554{'═' * ancho}\u2557
\u2551{'TU INVENTARIO'.center(ancho)}\u2551
\u2551{l1:<{ancho}}\u2551
\u2551{l2:<{ancho}}\u2551
\u2551{l3:<{ancho}}\u2551
\u2551{l4:<{ancho}}\u2551
\u2560{'═' * ancho}\u2563
\u2551{l5:<{ancho}}\u2551
\u2551{l6:<{ancho}}\u2551
\u2551{l7:<{ancho}}\u2551
\u2551{l8:<{ancho}}\u2551
\u255a{'═' * ancho}\u255d
""")

    def generar_objetivo(self):
        objetivos = [
            f"Gana ${random.randint(10,30)} en este dia",
            f"Vende {random.randint(5,20)} limonadas",
            f"Termina el dia con al menos ${random.randint(25,50)}"
        ]
        self.objetivo = random.choice(objetivos)
        if self.objetivo.startswith("Gana $"):
            self.meta = int(self.objetivo.split("$")[1].split()[0])
        elif self.objetivo.startswith("Vende "):
            self.meta = int(self.objetivo.split()[1])
        elif self.objetivo.startswith("Termina el dia con al menos $"):
            self.meta = int(self.objetivo.split("$")[1])

    def mostrar_objetivo(self):
        animacion_escribir(f"Objetivo del dia {self.dia}: {self.objetivo}")

    def verificar_objetivo(self):
        if self.dia == 1:
            animacion_escribir("(Dia de tutorial - no hay penalizacion)")
            return
        if self.objetivo.startswith("Gana $"):
            if self.ganando_hoy < self.meta:
                animacion_game_over()
                animacion_escribir(f"Game Over! No ganaste ${self.meta} hoy.")
                sonido_error()
                self.reiniciar()
            else:
                animacion_escribir(f"Felicidades! Cumpliste el objetivo de ganar ${self.meta} hoy.")
                sonido_exito()
        elif self.objetivo.startswith("Vende "):
            if self.limonadas_vendidas < self.meta:
                animacion_game_over()
                animacion_escribir(f"Game Over! No vendiste {self.meta} limonadas hoy.")
                sonido_error()
                self.reiniciar()
            else:
                animacion_escribir(f"Felicidades! Cumpliste el objetivo de vender {self.meta} limonadas hoy.")
                sonido_exito()
        elif self.objetivo.startswith("Termina el dia con al menos $"):
            if self.ganando_hoy < self.meta:
                animacion_game_over()
                animacion_escribir(f"Game Over! No terminaste el dia con al menos ${self.meta}.")
                sonido_error()
                self.reiniciar()
            else:
                animacion_escribir(f"Felicidades! Cumpliste el objetivo de terminar el dia con al menos ${self.meta}.")
                sonido_exito()

    def reiniciar(self):
        self.dinero = 20.0
        self.limones = 10
        self.azucar = 20
        self.vasos = 10
        self.dia = 1
        self.limonadas_vendidas = 0
        self.upgrades = {
            "cartel": 0,
            "jarras": 0,
            "receta": 0
        }
        self.local_actual = "Esquina"
        self.locales["Esquina"]["Comprado"] = True
        self.locales["Parque"]["Comprado"] = False
        self.locales["Playa"]["Comprado"] = False
        self.locales["Centro"]["Comprado"] = False

    def comprar_insumos(self):
        os.system('cls')
        while True:
            print("--- PRECIOS ---")
            print("Limon:     $0.50 c/u")
            print("Azucar:    $0.15 por cucharada")
            print("Vaso:      $0.25 c/u")
            print("")

            if self.dinero <= 0:
                animacion_escribir("No tienes suficiente dinero para comprar mas insumos.")
                sonido_error()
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
                sonido_error()
                continue
            if eleccion == 1:
                os.system('cls')
                cantidadLimon = int(input("> Cuantos limones quieres comprar? "))
                costo_limones = cantidadLimon * 0.50
                if costo_limones <= self.dinero:
                    self.dinero -= costo_limones
                    self.limones += cantidadLimon
                    sonido_compra()
                else:
                    animacion_escribir("No tienes suficiente dinero para comprar esa cantidad de limones.")
                    sonido_error()
            elif eleccion == 2:
                os.system('cls')
                cantidadAzucar = int(input("> Cuantas cucharadas de azucar quieres comprar? "))
                costo_azucar = cantidadAzucar * 0.15
                if costo_azucar <= self.dinero:
                    self.dinero -= costo_azucar
                    self.azucar += cantidadAzucar
                    sonido_compra()
                else:
                    animacion_escribir("No tienes suficiente dinero para comprar esa cantidad de azucar.")
                    sonido_error()
            elif eleccion == 3:
                os.system('cls')
                cantidadVasos = int(input("> Cuantos vasos quieres comprar? "))
                costo_vasos = cantidadVasos * 0.25
                if costo_vasos <= self.dinero:
                    self.dinero -= costo_vasos
                    self.vasos += cantidadVasos
                    sonido_compra()
                else:
                    animacion_escribir("No tienes suficiente dinero para comprar esa cantidad de vasos.")
                    sonido_error()
            if eleccion == 4:
                break

    def menu_mejoras(self):
        while True:
            print("\n--- MENU DE MEJORAS ---")
            for mejora, nivel in self.upgrades.items():
                if nivel < 3:
                    costo = self.costos[mejora][nivel]
                    print(f"{mejora.capitalize()}: Nivel {nivel} - Costo siguiente nivel: ${costo}")
                else:
                    print(f"{mejora.capitalize()}: Nivel {nivel} - Maximo nivel alcanzado")
            print("4. Salir")
            eleccion = int(input("> Elige una mejora para comprar (1-4): "))
            if eleccion == 4:
                break
            elif eleccion in [1, 2, 3]:
                mejora = list(self.upgrades.keys())[eleccion - 1]
                nivel_actual = self.upgrades[mejora]
                if nivel_actual < 3:
                    costo = self.costos[mejora][nivel_actual]
                    if self.dinero >= costo:
                        self.dinero -= costo
                        self.upgrades[mejora] += 1
                        animacion_escribir(f"Mejora {mejora} comprada! Ahora es nivel {self.upgrades[mejora]}.")
                        sonido_compra()
                    else:
                        animacion_escribir("No tienes suficiente dinero para comprar esta mejora.")
                        sonido_error()
                else:
                    animacion_escribir("Ya has alcanzado el maximo nivel de esta mejora.")
                    sonido_error()

    def menu_locales(self):
        while True:
            # mostrar lista de locales
            for i, (local, datos) in enumerate(self.locales.items(), start=1):
                dueño = "Si" if datos["Comprado"] else "No"
                aqui = " <--" if self.local_actual == local else ""
                print(f"{i}. {local}: ${datos['Costo']} - Dueño: {dueño}{aqui}")
            print("5 Salir")
            eleccion = int(input("> "))

            if eleccion == 1 and self.dinero >= self.locales["Esquina"]["Costo"]:
                if self.locales["Esquina"]["Comprado"]:
                    print("Ya tienes esta tienda")
                    continue

                self.local_actual = "Esquina"
                self.dinero -= self.locales["Esquina"]["Costo"]
                self.locales["Esquina"]["Comprado"] = True

            elif eleccion == 2 and self.dinero >= self.locales["Parque"]["Costo"]:

                if self.locales["Parque"]["Comprado"]:
                    print("Ya tienes esta tienda")
                    continue

                self.local_actual = "Parque"
                self.dinero -= self.locales["Parque"]["Costo"]
                self.locales["Parque"]["Comprado"] = True

            elif eleccion == 3 and self.dinero >= self.locales["Playa"]["Costo"]:

                if self.locales["Playa"]["Comprado"]:
                    print("Ya tienes esta tienda")
                    continue

                self.local_actual = "Playa"
                self.dinero -= self.locales["Playa"]["Costo"]
                self.locales["Playa"]["Comprado"] = True

            elif eleccion == 4 and self.dinero >= self.locales["Centro"]["Costo"]:

                if self.locales["Centro"]["Comprado"]:
                    print("Ya tienes esta tienda")
                    continue

                self.local_actual = "Centro"
                self.dinero -= self.locales["Centro"]["Costo"]
                self.locales["Centro"]["Comprado"] = True

            elif eleccion == 5:
                return
            
            else: 
                print("No te alcanza el dinero, consigue mas dinero")
                continue
            # Opciones para comprar
            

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

        ### Aplica el efecto de la mejora
        clientes = int(clientes * self.locales[self.local_actual]["Multiplicador"])
        ### Aplica efecto del cartel: +10% clientes por nivel
        clientes = int(clientes * (1 + 0.1 * self.upgrades['cartel']))
        
        azucar_por_limonada = 2  
        animacion_escribir(f"\nDia {self.dia} - Clima: {clima.upper()}")
        self.mostrar_objetivo()

        # Evento aleatorio
        if random.random() < 0.2:
            eventos = ["Ola de calor", "Cliente grande descuenta $5", "Proveedor regala 5 limones", "Dia lento"]
            evento = random.choice(eventos)
            if evento == "Ola de calor":
                clientes = int(clientes * 1.5)
                animacion_escribir("Evento: Ola de calor! Mas clientes hoy!")
            elif evento == "Cliente grande descuenta $5":
                self.dinero -= 5
                animacion_escribir("Evento: Cliente grande descuenta $5 de tu dinero!")
            elif evento == "Proveedor regala 5 limones":
                self.limones += 5
                animacion_escribir("Evento: Proveedor regala 5 limones!")
            elif evento == "Dia lento":
                clientes //= 2
                animacion_escribir("Evento: Dia lento, menos clientes hoy.")

        # Jugador elige el precio de la limonada
        precio = float(input("A que precio quieres vender cada limonada? $"))

        # Aplica efecto de receta premium: +$0.50 por nivel al precio
        precio+= self.upgrades['receta'] * 0.5

        if precio < 1.00:
            clientes = int(clientes * 1.2)
        elif 1.00 <= precio <= 2.00:
            pass
        elif 2.01 <= precio <= 4.00:
            clientes = int(clientes * 0.7)
        elif precio > 4.00:
            clientes = int(clientes * 0.3)

        # logica de la mejora de jarras
        multiplicador = 1 + self.upgrades['jarras'] * 0.5
        max_insumos = min(self.limones, self.vasos, self.azucar // 2)
        max_con_jarras = int(max_insumos * multiplicador)
        clientes_reales = min(clientes, max_con_jarras)

        if clientes_reales <= 0:
            animacion_escribir("No tienes suficiente inventario para vender hoy.")
            sonido_error()
            return

        animacion_cargando(1.5)
        animacion_clientes(clientes_reales, clientes)

        ingresos = clientes_reales * precio
        self.dinero += ingresos
        self.limones -= clientes_reales
        self.azucar -= clientes_reales * azucar_por_limonada
        self.vasos -= clientes_reales
        self.ganando_hoy = ingresos
        self.limonadas_vendidas = clientes_reales
     


        sonido_venta()
        animacion_monedas()
        animacion_escribir(f"Clientes atendidos: {clientes_reales}")
        animacion_escribir(f"Ingresos: ${ingresos:.2f}")
        animacion_escribir(f"Dinero total: ${self.dinero:.2f}")

# Metodo start tecnicamente llamas todas las funciones aqui
    def jugar(self):
        while True:
            self.mostrar_inventario()
            print("\n1. Comprar insumos")
            print("2. Simular dia")
            print("3. Mejoras del puesto")
            print("4. Locales")
            print("5. Salir")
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
                self.menu_mejoras()
            elif opcion == "4":
                self.menu_locales()
            elif opcion == "5":
                detener_musica()
                break

juego = LimonadaStand()
iniciar_musica()
juego.jugar()
