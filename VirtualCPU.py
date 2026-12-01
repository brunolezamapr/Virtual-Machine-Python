"""Módulo central de la Unidad Central de Procesamiento (CPU) virtual.

Define el conjunto de instrucciones (ISA), los marcos de pila para subrutinas
y el ciclo Fetch-Decode-Execute gobernado por una tabla de salto (Dispatch Table).
"""

from enum import IntEnum
from EvaluationStack import EvaluationStack
from Memory import Memory


class OpCode(IntEnum):
    """Enumeración de códigos de operación (ISA) soportados por la CPU."""

    # Carga de datos
    PUSH = 0x00  # Apila un valor inmediato de 1 byte

    # Operaciones aritméticas
    ADD = 0x01  # Suma: [a, b] -> [a + b]
    SUB = 0x02  # Resta: [a, b] -> [a - b]
    MUL = 0x03  # Multiplicación: [a, b] -> [a * b]
    DIV = 0x04  # División entera: [a, b] -> [a // b]

    # Operaciones relacionales
    COMPARE_EQ = 0x05  # Igualdad: [a, b] -> [1 si a == b else 0]
    COMPARE_GT = 0x06  # Mayor que: [a, b] -> [1 si a > b else 0]
    COMPARE_LT = 0x07  # Menor que: [a, b] -> [1 si a < b else 0]

    # Operaciones lógicas
    LOGICAL_AND = 0x08  # Conjunción lógica (a and b)
    LOGICAL_OR = 0x09   # Disyunción lógica (a or b)
    LOGICAL_NOT = 0x0A  # Negación lógica (not a)

    # Control de flujo (saltos)
    JMP = 0x0B  # Salto incondicional a dirección destino
    JZ = 0x0C   # Salto condicional si el tope de la pila es cero
    JNZ = 0x0D  # Salto condicional si el tope de la pila es distinto de cero

    # Subrutinas y ámbito de variables locales
    CALL = 0x0E         # Invoca subrutina: CALL <target_addr> <num_locals>
    RET = 0x0F          # Retorna de subrutina restaurando el PC previo
    STORE_LOCAL = 0x10  # Almacena tope de pila en variable local: STORE_LOCAL <idx>
    LOAD_LOCAL = 0x11   # Carga variable local al tope de pila: LOAD_LOCAL <idx>

    # Entrada / Salida (I/O) y control del sistema
    PRINT = 0x12  # Desapila e imprime el valor superior en consola
    HALT = 0xFF   # Detiene la ejecución de la máquina virtual


class StackFrame:
    """Representa el contexto de ejecución (marco de pila) de una función activa."""

    def __init__(self, return_address: int, num_locals: int = 8):
        """Inicializa el marco con su dirección de retorno y espacio local.

        Args:
            return_address: Dirección del PC a la que se volverá tras RET.
            num_locals: Cantidad de espacios reservados para variables locales.
        """
        self.return_address = return_address
        self.locals = [0] * num_locals


class VirtualCPU:
    """Procesador virtual basado en pila con decodificación en tiempo O(1)."""

    def __init__(self, memory_size: int = 256):
        """Inicializa los registros, memoria, pilas y tabla de despacho.

        Args:
            memory_size: Tamaño de la memoria RAM en bytes.
        """
        self.memory = Memory(memory_size)
        self.pc = 0                                 # Program Counter (puntero de instrucción)
        self.sp = memory_size - 1                   # Stack Pointer
        self.stack = EvaluationStack(capacity=256)  # Pila de evaluación de datos
        self.registers = [0] * 4                    # Registros de propósito general (R0-R3)
        self.frame_stack = []                       # Pila de llamadas (Call Stack)
        self.running = True

        # Tabla de despacho (Dispatch Table) para ejecución directa por opcode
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
            OpCode.PRINT: self.op_print,
            OpCode.HALT: self.op_halt,
        }

    @property
    def current_frame(self) -> StackFrame:
        """Devuelve el marco de pila activo en el tope del Call Stack."""
        if not self.frame_stack:
            raise RuntimeError("Error: Intento de acceder a un marco no existente.")
        return self.frame_stack[-1]

    # ------------------------------------------------------------------
    # Operaciones de carga y pila
    # ------------------------------------------------------------------

    def op_push(self) -> None:
        """Lee el operando inmediato siguiente al PC y lo inserta en la pila."""
        val = self.memory.read(self.pc)
        self.pc += 1
        self.stack.push(val)

    # ------------------------------------------------------------------
    # Operaciones aritméticas
    # ------------------------------------------------------------------

    def op_add(self) -> None:
        """Desapila dos operandos, los suma y apila el resultado."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a + b)

    def op_sub(self) -> None:
        """Desapila dos operandos, calcula (a - b) y apila el resultado."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a - b)

    def op_mul(self) -> None:
        """Desapila dos operandos, los multiplica y apila el resultado."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(a * b)

    def op_div(self) -> None:
        """Desapila dos operandos, realiza división entera y apila el resultado."""
        b = self.stack.pop()
        a = self.stack.pop()
        if b == 0:
            raise ZeroDivisionError("Error: División por cero en la VM")
        self.stack.push(a // b)

    # ------------------------------------------------------------------
    # Operaciones relacionales y lógicas
    # ------------------------------------------------------------------

    def op_compare_eq(self) -> None:
        """Evalúa igualdad (a == b) y apila 1 (verdadero) o 0 (falso)."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(1 if a == b else 0)

    def op_compare_gt(self) -> None:
        """Evalúa mayor que (a > b) y apila 1 (verdadero) o 0 (falso)."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(1 if a > b else 0)

    def op_compare_lt(self) -> None:
        """Evalúa menor que (a < b) y apila 1 (verdadero) o 0 (falso)."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(1 if a < b else 0)

    def op_logical_and(self) -> None:
        """Evalúa conjunción lógica (a and b) y apila 1 o 0."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(1 if (a and b) else 0)

    def op_logical_or(self) -> None:
        """Evalúa disyunción lógica (a or b) y apila 1 o 0."""
        b = self.stack.pop()
        a = self.stack.pop()
        self.stack.push(1 if (a or b) else 0)

    def op_logical_not(self) -> None:
        """Invierte el valor booleano en el tope de la pila."""
        a = self.stack.pop()
        self.stack.push(1 if not a else 0)

    # ------------------------------------------------------------------
    # Control de flujo (saltos)
    # ------------------------------------------------------------------

    def op_jmp(self) -> None:
        """Salto incondicional: actualiza el PC a la dirección objetivo."""
        target = self.memory.read(self.pc)
        self.pc = target

    def op_jz(self) -> None:
        """Salto condicional: salta si el valor desapilado es igual a cero."""
        target = self.memory.read(self.pc)
        self.pc += 1
        top_val = self.stack.pop()
        if top_val == 0:
            self.pc = target

    def op_jnz(self) -> None:
        """Salto condicional: salta si el valor desapilado es distinto de cero."""
        target = self.memory.read(self.pc)
        self.pc += 1
        top_val = self.stack.pop()
        if top_val != 0:
            self.pc = target

    # ------------------------------------------------------------------
    # Subrutinas y variables locales
    # ------------------------------------------------------------------

    def op_call(self) -> None:
        """Crea un nuevo marco de pila, guarda el retorno y salta a la función."""
        target_addr = self.memory.read(self.pc)
        self.pc += 1
        num_locals = self.memory.read(self.pc)
        self.pc += 1

        # La dirección de retorno apunta a la instrucción inmediata posterior al CALL
        return_addr = self.pc

        new_frame = StackFrame(return_address=return_addr, num_locals=num_locals)
        self.frame_stack.append(new_frame)
        self.pc = target_addr

    def op_ret(self) -> None:
        """Destruye el marco de pila actual y restaura el PC previo."""
        if not self.frame_stack:
            raise RuntimeError("Error: Intento de RET sin un marco activo")

        frame = self.frame_stack.pop()
        self.pc = frame.return_address

    def op_store_local(self) -> None:
        """Extrae el tope de la pila y lo almacena en el índice local indicado."""
        local_index = self.memory.read(self.pc)
        self.pc += 1
        val = self.stack.pop()
        self.current_frame.locals[local_index] = val

    def op_load_local(self) -> None:
        """Lee el valor de la variable local indicada y lo inserta en la pila."""
        local_index = self.memory.read(self.pc)
        self.pc += 1
        val = self.current_frame.locals[local_index]
        self.stack.push(val)

    # ------------------------------------------------------------------
    # Entrada / Salida y ciclo principal
    # ------------------------------------------------------------------

    def op_print(self) -> None:
        """Desapila el valor superior y lo muestra por salida estándar."""
        val = self.stack.pop()
        print(val)

    def op_halt(self) -> None:
        """Detiene el ciclo de ejecución de la máquina virtual."""
        self.running = False

    def step(self) -> None:
        """Ejecuta un ciclo completo Fetch-Decode-Execute."""
        # 1. Fetch: obtiene el siguiente opcode e incrementa el contador de programa
        opcode = self.memory.read(self.pc)
        self.pc += 1

        # 2. Decode & Execute: despacha la instrucción correspondiente
        if opcode in self.dispatch_table:
            self.dispatch_table[opcode]()
        else:
            raise RuntimeError(f"Opcode desconocido: {hex(opcode)}")