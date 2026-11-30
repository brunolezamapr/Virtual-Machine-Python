
from Compiler import Compiler
from Lexer import Lexer
from Parser import Parser
from VirtualCPU import StackFrame, VirtualCPU

codigo = """
x = 10 + 5 * 2
print(x)
"""

# 1. Compilar de texto a bytecode
tokens = Lexer(codigo).tokenize()
ast = Parser(tokens).parse()
bytecode = Compiler().compile(ast)

# 2. Cargar y ejecutar en tu VM
cpu = VirtualCPU()
cpu.frame_stack.append(StackFrame(return_address=0, num_locals=16))

for addr, byte in enumerate(bytecode):
  cpu.memory.write(addr, byte)

while cpu.running:
  cpu.step()