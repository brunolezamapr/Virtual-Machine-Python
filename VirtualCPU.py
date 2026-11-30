from enum import IntEnum
from EvaluationStack import EvaluationStack
from Memory import Memory


class OpCode(IntEnum):
  # Carga de datos
  PUSH = 0x00  # Carga un valor en la pila

  # Operaciones Aritméticas
  ADD = 0x01
  SUB = 0x02
  MUL = 0x03
  DIV = 0x04

  # Operaciones Relacionales / Comparación
  COMPARE_EQ = 0x05
  COMPARE_GT = 0x06
  COMPARE_LT = 0x07

  # Operaciones Lógicas
  LOGICAL_AND = 0x08
  LOGICAL_OR = 0x09
  LOGICAL_NOT = 0x0A

  # Control de Flujo (Saltos)
  JMP = 0x0B
  JZ = 0x0C
  JNZ = 0x0D

  # Llamadas a Funciones y Variables Locales
  CALL = 0x0E  # CALL target_address, num_locals
  RET = 0x0F  # RET
  STORE_LOCAL = 0x10  # STORE_LOCAL index
  LOAD_LOCAL = 0x11  # LOAD_LOCAL index
  PRINT = 0x12
  # Control
  HALT = 0xFF


class StackFrame:
  """Representa el marco de contexto para cada función activa."""

  def __init__(self, return_address: int, num_locals: int = 8):
    self.return_address = return_address  # Dirección a la que regresará RET
    self.locals = [0] * num_locals  # Espacio de variables locales


class VirtualCPU:

  def __init__(self, memory_size: int = 256):
    self.memory = Memory(memory_size)
    self.pc = 0  # Program Counter
    self.sp = memory_size - 1  # Stack Pointer
    self.stack = EvaluationStack(capacity=256)  # Pila de evaluación
    self.registers = [0] * 4  # Registros generales (R0-R3)
    self.frame_stack = []  # Pila de Marcos (Call Stack) <--- AQUÍ
    self.running = True

    # Tabla de Salto (Dispatch Table)
    self.dispatch_table = {
        OpCode.PUSH: self.op_push,
        OpCode.ADD: self.op_add,
        OpCode.SUB: self.op_sub,
        OpCode.MUL: self.op_mul,
        OpCode.DIV: self.op_div,
        OpCode.COMPARE_EQ: self.op_compare_eq,
        OpCode.COMPARE_GT: self.op_compare_gt,
        OpCode.COMPARE_LT: self.op_compare_lt,
        OpCode.LOGICAL_AND: self.op_logical_and,
        OpCode.LOGICAL_OR: self.op_logical_or,
        OpCode.LOGICAL_NOT: self.op_logical_not,
        OpCode.JMP: self.op_jmp,
        OpCode.JZ: self.op_jz,
        OpCode.JNZ: self.op_jnz,
        OpCode.CALL: self.op_call,
        OpCode.RET: self.op_ret,
        OpCode.STORE_LOCAL: self.op_store_local,
        OpCode.LOAD_LOCAL: self.op_load_local,
        OpCode.HALT: self.op_halt,
        OpCode.PRINT: self.op_print
    }

  @property
  def current_frame(self) -> StackFrame:
    """Devuelve el marco de la función que se está ejecutando actualmente."""
    if not self.frame_stack:
      raise RuntimeError("Error: Intento de acceder a un marco no existente.")
    return self.frame_stack[-1]

  # --- Carga y Pila ---
  def op_push(self):
    val = self.memory.read(self.pc)
    self.pc += 1
    self.stack.push(val)

  # --- Aritmética ---
  def op_add(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(a + b)

  def op_sub(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(a - b)

  def op_mul(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(a * b)

  def op_div(self):
    b = self.stack.pop()
    a = self.stack.pop()
    if b == 0:
      raise ZeroDivisionError("Error: División por cero en la VM")
    self.stack.push(a // b)

  # --- Comparación y Lógica ---
  def op_compare_eq(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(1 if a == b else 0)

  def op_compare_gt(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(1 if a > b else 0)

  def op_compare_lt(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(1 if a < b else 0)

  def op_logical_and(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(1 if (a and b) else 0)

  def op_logical_or(self):
    b = self.stack.pop()
    a = self.stack.pop()
    self.stack.push(1 if (a or b) else 0)

  def op_logical_not(self):
    a = self.stack.pop()
    self.stack.push(1 if not a else 0)

  # --- Saltos ---
  def op_jmp(self):
    target = self.memory.read(self.pc)
    self.pc = target

  def op_jz(self):
    target = self.memory.read(self.pc)
    self.pc += 1
    top_val = self.stack.pop()
    if top_val == 0:
      self.pc = target

  def op_jnz(self):
    target = self.memory.read(self.pc)
    self.pc += 1
    top_val = self.stack.pop()
    if top_val != 0:
      self.pc = target

  # --- Subrutinas, Funciones y Variables Locales ---
  def op_call(self):
    target_addr = self.memory.read(self.pc)
    self.pc += 1
    num_locals = self.memory.read(self.pc)
    self.pc += 1

    # Guarda la instrucción siguiente a la que volverá el RET
    return_addr = self.pc

    # Crea y apila el nuevo marco
    new_frame = StackFrame(return_address=return_addr, num_locals=num_locals)
    self.frame_stack.append(new_frame)

    # Salta a la dirección de la función
    self.pc = target_addr

  def op_ret(self):
    if not self.frame_stack:
      raise RuntimeError("Error: Intento de RET sin un marco activo")

    # Elimina el marco actual y restaura el PC
    frame = self.frame_stack.pop()
    self.pc = frame.return_address

  def op_store_local(self):
    local_index = self.memory.read(self.pc)
    self.pc += 1
    val = self.stack.pop()
    self.current_frame.locals[local_index] = val

  def op_load_local(self):
    local_index = self.memory.read(self.pc)
    self.pc += 1
    val = self.current_frame.locals[local_index]
    self.stack.push(val)

  # --- Control ---
  def op_halt(self):
    self.running = False

  def op(self):
    val = self.stack.pop()
    print(val)

  # --- Ciclo Fetch-Decode-Execute ---
  def step(self):
    opcode = self.memory.read(self.pc)
    self.pc += 1

    if opcode in self.dispatch_table:
      self.dispatch_table[opcode]()
    else:
      raise RuntimeError(f"Opcode desconocido: {hex(opcode)}")