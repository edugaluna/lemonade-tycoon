# Lemonade Stand Tycoon 🍋

## Contexto del desarrollador
- Estudiante de: Ing. en Programación de Videojuegos + Ing. en Inteligencia Artificial
- Tiene TDAH — usa pomodoro de 30 min sin IA, luego puede revisar con IA
- Busca mejorar lógica de programación y vencer síndrome del impostor
- Lenguaje: Python
- Framework: ninguno (puro Python, winsound para sonidos, threading para música)

---

## Sesiones completadas (0 IA durante los 30 min)

### ✅ Sesión 1 — Compra de insumos + menú interactivo
- Archivo: `sesion01-comprar-insumos.py`
- Menú para comprar limones ($0.50), azúcar ($0.15), vasos ($0.25)
- Loop `while True` hasta que el jugador elige "Salir" (opción 4)
- Validación de dinero suficiente
- `os.system('cls')` antes del menú

### ✅ Sesión 2 — POO + Clima + Clientes
- Archivo: `sesion02-ventas-diarias.py`
- Se creó la clase `LimonadaStand`
- Atributos: `dinero`, `limones`, `azucar`, `vasos`, `dia`
- Clima aleatorio (`random.choice`) afecta clientes:
  - soleado: 20-40, nublado: 10-25, lluvioso: 2-10, caluroso: 30-50
- `min(clientes, limones, vasos, azucar//2)` para limitar por inventario
- Loop del juego: inventario → menú (1: Comprar, 2: Simular, 3: Salir)

### ✅ Sesión 3 — Elasticidad de precio + Eventos aleatorios
- Archivo: `sesion03-precio-eventos.py`
- Precios afectan clientes:
  - < $1.00 → ×1.2 (barato atrae más)
  - $1.00-$2.00 → normal
  - $2.01-$4.00 → ×0.7
  - > $4.00 → ×0.3
- Eventos aleatorios (20% de probabilidad con `random.random() < 0.2`):
  - Ola de calor → ×1.5 clientes
  - Cliente grande descuenta $5
  - Proveedor regala 5 limones
  - Día lento → //2 clientes

### ✅ Sesión 4 — Objetivos diarios + Game Over
- Archivo: `sesion04-objetivos-diarios.py`
- Empieza con inventario inicial (10 limones, 20 azúcar, 10 vasos)
- 3 tipos de objetivos:
  1. "Gana $X en este día" — revisa `self.ganando_hoy`
  2. "Vende X limonadas" — revisa `self.limonadas_vendidas`
  3. "Termina el día con al menos $X" — revisa `self.ganando_hoy`
- Día 1 = tutorial (sin penalización), `return` temprano en `verificar_objetivo()`
- Si falla → `self.reiniciar()` vuelve todo a valores iniciales
- Atributos nuevos: `self.objetivo`, `self.meta`, `self.ganando_hoy`, `self.limonadas_vendidas`

### ✅ Sesión 5 — Animaciones + Sonidos + Música
- Archivo: `sesion05-animaciones-sonidos.py`
- Animaciones con `\r` + `end=""` + `flush=True` + `time.sleep()`
- Funciones de animación:
  - `animacion_cargando(segundos)` — barra `[████] 80%`
  - `animacion_escribir(texto)` — texto letra por letra
  - `animacion_monedas()` — efecto "$$$" titilante
  - `animacion_game_over()` — parpadeo "*** GAME OVER ***"
  - `animacion_clientes(atendidos, total)` — cliente `☺` camina de izq a der
- Sonidos con `winsound.Beep(freq, ms)`:
  - `sonido_compra()` — 800Hz + 1000Hz
  - `sonido_venta()` — 600Hz + 800Hz
  - `sonido_error()` — 200Hz grave
  - `sonido_exito()` — 523Hz + 659Hz + 784Hz
- Música de fondo con `threading` (daemon=True):
  - Melodía en loop con frecuencias: 262, 294, 330, 349, 392 Hz
  - `iniciar_musica()` / `detener_musica()`
  - Variable global `musica_activada`
- Captura `ImportError` de winsound, desactiva sonidos si no está en Windows

### ✅ Sesión 6 — Mejoras del puesto
- Archivo: `sesion06-mejoras-puesto.py`
- Sistema de 3 upgrades con 3 niveles cada uno:
  - Cartel mejorado → +10% clientes por nivel
  - Jarras más grandes → multiplicador de producción (×1 + nivel×0.5)
  - Receta premium → +$0.50 al precio por nivel
- Costos progresivos: cartel [10,20,30], jarras [15,30,45], receta [20,40,60]
- Menú de mejoras (opción 3) con compra, validación de dinero y nivel máximo
- Efectos aplicados en `simular_dia()` antes de elasticidad de precio
- Upgrades se reinician en Game Over
- Se quitó Copilot para escribir la lógica sin ayuda

### ✅ Sesión 7 — Nuevos locales
- Archivo: `sesion07-nuevos-locales.py`
- 4 locales: Esquina ($50), Parque ($120), Playa ($300), Centro ($500) con multiplicadores 1.0, 1.5, 2.0, 3.0
- Diccionario anidado `self.locales` con estado `Comprado`, costo y multiplicador
- `self.local_actual` rastrea la ubicación actual
- Menú de locales (opción 4) para comprar y mudarse automáticamente
- Multiplicador aplicado en `simular_dia()` después del clima, antes del cartel
- Reseteo completo en `reiniciar()`

### ✅ Sesión 8 — Escena visual del puesto (multi-cliente + movimiento vertical)
- Archivo: `sesion08-escena-visual.py`
- 4 exteriores animados (Esquina 🏢, Parque 🌳, Playa 🌴, Centro 🏙️) + 3 interiores según nivel
- Mostrador en **derecha**, mesas en **izquierda**, 🧑‍🍳 en línea 7, 🚪 en línea 10
- 3 clientes concurrentes con animación por etapas (0-38):
  - Exterior (0-8) → Entra (9-10) → Camina al mostrador (11-17)
  → Ordena/recibe (22-23) → Sube a mesa vertical (24-27: líneas 7→6→2→1)
  → Bebe (28-30) → Baja vertical (31-34: 2→6→7→8) → Camina a puerta (35-36) → Sale (37-38)
- Movimiento **VERTICAL** tipo Dave the Diver: suben por pasillo izquierdo a la mesa y bajan al terminar
- Sound events sincronizados: entrada, orden, recepción
- Cola en puerta si mostrador ocupado; asignación/liberación dinámica de mesas
- `if __name__ == '__main__':` guard para importar sin auto-ejecutar

---

## Pendientes

### ⬜ Sesión 9 — Día interactivo con minijuego de timing
- En vez de simular automáticamente, el jugador atiende cada cliente con un minijuego:
  - Cliente llega con animación actual, muestra su pedido
  - Barra de timing: indicador `*` se mueve ping-pong, jugador presiona ESPACIO
  - Zona óptima = acierto perfecto (más ancha con mejora `receta`)
  - Velocidad del indicador depende de mejora `máquina`
  - Cliente tiene barra de paciencia que se vacía; si llega a 0 se retira
- Resultados: Perfecto → precio completo, Bueno → 75%, Regular → 50%, Fallo → $0
- Mejoras renombradas/extendidas: `cartel`→atrae clientes, `receta`→zona más ancha, `máquina`→indicador lento
- Nueva mejora: `ingredientes` → calidad base + velocidad preparación

### ⬜ Sesión 10 — Animación del minijuego integrada a la escena
- La animación se pausa cuando el cliente llega al mostrador (stage 22)
- Minijuego se dibuja sobreimpuesto en el área de la escena o debajo
- Cliente reacciona según resultado: 😊 Perfecto, 😐 Bueno, 😠 Malo, 💨 Se fue
- Continuación automática de la animación (camina a mesa / se va)

### ⬜ Sesión 11 — Balance general + narrativa
- Eventos afectan paciencia del cliente (ola de calor → menos paciencia)
- Combinación upgrades para builds (ej: calidad vs volumen)
- Tutorial interactivo día 1 (muestra el minijuego paso a paso)

---

## Técnicas aprendidas (cheat sheet) 🧠

- `os.system('cls')` — limpiar pantalla en Windows
- `\r` + `end=""` + `flush=True` — animaciones en consola
- `min(a, b, c, ...)` — valor mínimo entre varios
- `random.choice(lista)` — elegir aleatorio
- `random.randint(a, b)` — entero aleatorio
- `random.random()` — float entre 0.0 y 1.0
- `winsound.Beep(freq, ms)` — sonidos sin archivos
- `threading.Thread(target=fn, daemon=True).start()` — música en paralelo
- `global var` — modificar variable global dentro de una función
- POO con `self.atributo` en toda la clase
- F-strings: `f"${self.dinero:.2f}"`
- `.format()`: `"${:.2f}".format(valor)`
- `str.upper()` — convertir a mayúsculas
- `for clave, valor in dict.items()` — iterar llave y valor de un diccionario
- `list(dict.keys())[indice]` — acceder a una llave por su posición numérica
- `{linea:<{ancho}}` — padding dinámico con f-string para alinear texto
- Separar lógica en pasos (multiplicador → producción → clientes) para no mezclar todo en un `min`
- `int(num * flotante)` — convertir a entero después de multiplicar
- `msvcrt.kbhit()` / `msvcrt.getch()` — capturar teclas sin Enter en Windows
- `\033[nA` / `\033[nB` — mover cursor arriba/abajo en terminal
- `\033[K` — borrar desde cursor hasta fin de línea
- `\033[J` — borrar desde cursor hasta fin de pantalla
- `\033[H\033[J` — limpiar pantalla y mover cursor a inicio
- `list(linea_str)` + modificar índices + `"".join()` — editar caracteres en posición

---

## Recordatorio importante 🔥
> "El ejercicio que haces sin IA vale más que todo un curso donde solo copiaste."
> 
> 30 min sin IA. Si te atascas 5+ min: anotas, saltas, sigues.
> Cuando terminen los 30 min: AHÍ SÍ usas IA para preguntar lo que no entendiste.
> 
> **Lo más importante: te estás divirtiendo. Eso es aprender de verdad.**

---

## Contexto para la IA en próximas sesiones

### Archivos
- Todo en `C:\Users\eduar\Documents\Practicas-python\lemonade-tycoon\`
- Un solo archivo activo: `sesion08-escena-visual.py` (~894 líneas)
- README.md en el mismo directorio

### Arquitectura actual
- Clase `LimonadaStand` con atributos: `dinero`, `limones`, `azucar`, `vasos`, `dia`, `limonadas_vendidas`, `ganando_hoy`, `objetivo`, `meta`, `upgrades` (cartel, jarras, receta), `local_actual`, `locales`
- Funciones globales: sonidos (`winsound.Beep`), música (`threading`), animaciones de texto
- `mostrar_escena(animar, total_clientes)` — modo estático (espera Enter) o animación multi-cliente
- `_build_escena_multi(clients, anim_frame)` → `list[str]` de 16 líneas
- `simular_dia()` llama `mostrar_escena(animar=True)` + cálculo de ventas
- `jugar()` loop principal con menú (1-5)

### Animación multi-cliente (sesión 8)
- 38 etapas (`STAGE_DURS`), cada cliente avanza independientemente
- Spawn: solo 1 cliente en approach (etapas 0-8) a la vez
- Counter lock: solo 1 cliente en etapas 11-23 (mostrador ocupado)
- Mesas: asignación en etapa 24, liberación en etapa 31
- Movimiento vertical arriba: líneas 7→6→2→1, abajo: 2→6→7→8
- `_build_escena_multi` modifica líneas específicas del interior por etapa
- `_draw(line_arr, line_idx, col, icon)` escribe multi-char icons en posiciones

### División del trabajo
- **Usuario**: toda la lógica de juego (precios, upgrades, balance, eventos, objetivos, locales, mecánicas nuevas). 30 min sin IA.
- **IA**: animaciones, escenas visuales, minijuegos de timing, integración visual de nuevas mecánicas. Solo después de los 30 min.
- El usuario quiere mejorar su lógica para luego migrar a pygame/Godot, así que lo visual es auxiliar — lo importante es que las mecánicas funcionen y la animación las refleje fielmente.

### Próximo paso: Sesión 09 — minijuego de timing
- Barra que se mueve izquierda↔derecha, jugador presiona ESPACIO en zona óptima
- Upgrade `receta` → zona más ancha; `máquina` → indicador más lento
- Barra de paciencia del cliente que se vacía
- Integrar al flujo del día (reemplazar cálculo automático de ventas)

### Convenciones de código
- `if __name__ == '__main__':` guard
- `sys.stdout.reconfigure(encoding='utf-8')` línea 9
- Emojis para elementos visuales (`☺` clientes, `🥤` bebida, `🧑‍🍳` vendedor, `🚪` puerta, `🪑` mesas)
- ANSI escapes sin librerías externas
- Variables en español (`self.dinero`, `self.limones`, etc.)
- Sin comentarios a menos que el usuario los pida
