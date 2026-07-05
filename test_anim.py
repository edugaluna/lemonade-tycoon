import sys, os
os.chdir(r'C:\Users\eduar\Documents\Practicas-python\lemonade-tycoon')
sys.stdout.reconfigure(encoding='utf-8')

import importlib.util
spec = importlib.util.spec_from_file_location("mod", r"C:\Users\eduar\Documents\Practicas-python\lemonade-tycoon\sesion08-escena-visual.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

mod.HAY_SONIDO = False

j = mod.LimonadaStand()
print("=== 3 clientes con movimiento VERTICAL ===")
j.mostrar_escena(animar=True, total_clientes=3)
print("=== LISTO ===")
