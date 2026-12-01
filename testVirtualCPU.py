"""Punto de entrada principal para compilar y ejecutar programas en la VM.

Integra las fases de análisis léxico, análisis sintáctico, generación de
bytecode y ejecución en la CPU virtual.
"""

from Compiler import Compiler
from Lexer import Lexer
from Parser import Parser
from VirtualCPU import StackFrame, VirtualCPU


def run_program(source_code: str) -> None:
    """Compila el código fuente proporcionado y lo ejecuta en una instancia de VirtualCPU.

    Args:
        source_code: Programa escrito en la sintaxis soportada por el lenguaje.
    """
    # Fase 1: Frontend (Texto -> Tokens -> AST -> Bytecode)
    tokens = Lexer(source_code).tokenize()
    ast = Parser(tokens).parse()
    bytecode = Compiler().compile(ast)

    # Fase 2: Backend (Inicialización de CPU, carga en RAM y ejecución)
    cpu = VirtualCPU(memory_size=256)
    cpu.frame_stack.append(StackFrame(return_address=0, num_locals=16))

    for address, byte in enumerate(bytecode):
        cpu.memory.write(address, byte)

    while cpu.running:
        cpu.step()


if __name__ == "__main__":
    codigo_prueba = """
    x = 10 + 5 * 2
    print(x)
    """
    run_program(codigo_prueba)