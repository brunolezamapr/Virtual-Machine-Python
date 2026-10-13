from VirtualCPU import VirtualCPU,OpCode

cpu = VirtualCPU(256)

# PROGRAMA DE PRUEBA:
#
# Dirección 0, 1 : PUSH 10      (Carga el valor de entrada)
# Dirección 2..4 : CALL 8, 2    (Llama a la función en Dir 8 creando 2 variables locales)
# Dirección 5    : HALT         (Paso de retorno: Fin del programa principal)
#
# --- SUBRUTINA (Dirección 8) ---
# Dirección 8, 9   : STORE_LOCAL 0 (Guarda el 10 en local[0])
# Dirección 10, 11 : PUSH 5        (Carga 5)
# Dirección 12, 13 : STORE_LOCAL 1 (Guarda 5 en local[1])
# Dirección 14, 15 : LOAD_LOCAL 0  (Coloca 10 en la pila)
# Dirección 16, 17 : LOAD_LOCAL 1  (Coloca 5 en la pila)
# Dirección 18     : ADD           (Suma 10 + 5 = 15)
# Dirección 19     : RET           (Retorna al programa principal en Dir 5)
programa = [
    OpCode.PUSH,
    10,
    OpCode.CALL,
    8,
    2,
    OpCode.HALT,
    0,
    0,
    #Subrutina (Dir 8):
    OpCode.STORE_LOCAL,
    0,
    OpCode.PUSH,
    5,
    OpCode.LOAD_LOCAL,
    0,
    OpCode.LOAD_LOCAL,
    1,
    OpCode.ADD,
    OpCode.RET,
]

for addr,byte in enumerate(programa):
    cpu.memory.write(addr,byte)

paso = 1

while cpu.running:
    print(
      f"Paso {paso:02d} | PC: {cpu.pc:02d} | Marcos Activos:"
      f" {len(cpu.frame_stack)} | Pila: {cpu.stack}"
  )
    cpu.step()
    paso += 1

print("\n--- EJECUCIÓN FINALIZADA ---")
print(f"Resultado final en el tope de la pila: {cpu.stack.peek()}")