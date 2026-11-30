# Compilador y Máquina Virtual Basada en Pila en Python

Implementación completa y modular de un lenguaje de programación de alto nivel y su entorno de ejecución (VM), construidos desde cero en Python sin dependencias externas. El proyecto abarca todo el ciclo de vida del código: análisis léxico, análisis sintáctico con precedencia de operadores, generación de bytecode y ejecución sobre una CPU virtual simulada.

---

## Arquitectura del Sistema

El sistema está dividido en dos etapas principales (**Frontend** de compilación y **Backend** de ejecución):

```text
Código Fuente ──► Lexer ──► Parser (AST) ──► Compiler ──► Bytecode ──► VirtualCPU ──► Salida
```

### 1. Frontend (Compilación)
* **`Lexer.py`**: Tokenizador léxico que transforma texto plano en una secuencia de tokens validados (`NUMBER`, `IDENTIFIER`, `KEYWORD`, operadores aritméticos y paréntesis).
* **`AST.py`**: Define los nodos del Árbol de Sintaxis Abstracta (`NumberNode`, `VarNode`, `BinOPNode`, `AssignNode`, `PrintNode`).
* **`Parser.py`**: Analizador sintáctico de descenso recursivo (*Recursive Descent*) que construye el AST respetando la jerarquía de operaciones matemáticas (`*`, `/` sobre `+`, `-`) y paréntesis anidados.
* **`Compiler.py`**: Generador de código basado en el patrón *Visitor* que recorre el AST, administra una tabla de símbolos para variables locales y emite una secuencia plana de instrucciones en bytecode.

### 2. Backend (Máquina Virtual)
* **`Memory.py`**: Simula la memoria RAM mediante un arreglo contiguo de bytes (`bytearray`) con validación estricta de límites (*Out of Bounds*).
* **`EvaluationStack.py`**: Pila LIFO encapsulada para evaluación de expresiones con control explícito de excepciones (`StackOverflowError` y `StackUnderflowError`).
* **`VirtualCPU.py`**: Procesador basado en pila con ciclo *Fetch-Decode-Execute* optimizado mediante una tabla de salto (*Dispatch Table*) en tiempo constante $O(1)$. Soporta aritmética entera, comparaciones, lógica booleana, saltos condicionales e incondicionales (`JMP`, `JZ`, `JNZ`), gestión de subrutinas mediante marcos de pila (`StackFrame`, `CALL`, `RET`), variables locales (`STORE_LOCAL`, `LOAD_LOCAL`) y salida estándar (`PRINT`).

---

## Conjunto de Instrucciones (ISA)

| Opcode | Hex | Descripción |
| :--- | :---: | :--- |
| `PUSH <val>` | `0x00` | Coloca un valor inmediato en el tope de la pila. |
| `ADD` | `0x01` | Extrae dos operandos, los suma y apila el resultado. |
| `SUB` | `0x02` | Extrae dos operandos (`b`, luego `a`), calcula `a - b` y apila el resultado. |
| `MUL` | `0x03` | Extrae dos operandos, los multiplica y apila el resultado. |
| `DIV` | `0x04` | Extrae dos operandos, realiza división entera `a // b` y apila el resultado. |
| `COMPARE_EQ` | `0x05` | Apila `1` si `a == b`, de lo contrario `0`. |
| `COMPARE_GT` | `0x06` | Apila `1` si `a > b`, de lo contrario `0`. |
| `COMPARE_LT` | `0x07` | Apila `1` si `a < b`, de lo contrario `0`. |
| `LOGICAL_AND` | `0x08` | Operación lógica AND entre los dos valores superiores. |
| `LOGICAL_OR` | `0x09` | Operación lógica OR entre los dos valores superiores. |
| `LOGICAL_NOT` | `0x0A` | Niega lógicamente el valor superior de la pila. |
| `JMP <addr>` | `0x0B` | Salto incondicional del Program Counter (`PC`) a `<addr>`. |
| `JZ <addr>` | `0x0C` | Salta a `<addr>` si el tope de la pila es `0`. |
| `JNZ <addr>` | `0x0D` | Salta a `<addr>` si el tope de la pila es distinto de `0`. |
| `CALL <addr> <n>` | `0x0E` | Crea un `StackFrame` con `n` variables locales, guarda retorno y salta a `<addr>`. |
| `RET` | `0x0F` | Elimina el marco actual y restaura el `PC` a la dirección de retorno. |
| `STORE_LOCAL <i>` | `0x10` | Extrae el tope de la pila y lo guarda en `locals[i]` del marco activo. |
| `LOAD_LOCAL <i>` | `0x11` | Carga `locals[i]` del marco activo en el tope de la pila. |
| `PRINT` | `0x12` | Extrae el valor en el tope de la pila y lo imprime en consola. |
| `HALT` | `0xFF` | Detiene la ejecución de la máquina virtual. |

---

## Estructura del Proyecto

```text
Virtual Machine (VM)/
├── Memory.py            # Gestión de RAM por bytes con validación de límites
├── EvaluationStack.py   # Pila LIFO con manejo de Overflow / Underflow
├── VirtualCPU.py        # CPU virtual, ISA (OpCode), StackFrame y ciclo Fetch-Decode-Execute
├── Lexer.py             # Análisis léxico (tokenización)
├── AST.py               # Definición de nodos del Árbol de Sintaxis Abstracta
├── Parser.py            # Análisis sintáctico por descenso recursivo
├── Compiler.py          # Generador de bytecode desde el AST (patrón Visitor)
├── testVirtualCPU.py    # Script de integración y ejecución de pruebas
└── README.md            # Documentación del proyecto
```

---

## Ejemplo de Uso

```python
from Compiler import Compiler
from Lexer import Lexer
from Parser import Parser
from VirtualCPU import StackFrame, VirtualCPU

# Código fuente en el lenguaje personalizado
codigo = """
x = 10 + 5 * 2
print(x)
"""

# 1. Compilación (Frontend)
tokens = Lexer(codigo).tokenize()
ast = Parser(tokens).parse()
bytecode = Compiler().compile(ast)

# 2. Ejecución en la Máquina Virtual (Backend)
cpu = VirtualCPU(memory_size=256)
cpu.frame_stack.append(StackFrame(return_address=0, num_locals=16))

for addr, byte in enumerate(bytecode):
    cpu.memory.write(addr, byte)

while cpu.running:
    cpu.step()  # Imprime: 20
```

## Requisitos y Ejecución

* **Requisitos:** Python 3.10 o superior (utiliza `match / case` y anotaciones de tipos estándar; no requiere librerías externas).
* **Ejecutar pruebas:**
  ```bash
  python3 testVirtualCPU.py
  ```