"""Módulo de generación de código (Compilador AST -> Bytecode).

Recorre el Árbol de Sintaxis Abstracta mediante el patrón Visitor y emite
una secuencia plana de instrucciones ejecutables por VirtualCPU.
"""

from AST import AssignNode, BinOPNode, NumberNode, PrintNode, VarNode
from VirtualCPU import OpCode


class Compiler:
    """Traduce nodos del AST a bytecode plano y gestiona la tabla de símbolos."""

    def __init__(self):
        """Inicializa el buffer de bytecode y el mapa de variables locales."""
        self.bytecode = []
        self.variables = {}

    def visit(self, node) -> None:
        """Despacha recursivamente la compilación según el tipo de nodo AST.

        Args:
            node: Instancia de alguna subclase de ASTNode.

        Raises:
            NameError: Si se intenta leer una variable no declarada previamente.
        """
        if isinstance(node, NumberNode):
            self.bytecode.extend([OpCode.PUSH, node.value])

        elif isinstance(node, BinOPNode):
            # Recorrido post-orden: primero compila ambos operandos y luego el operador
            self.visit(node.left)
            self.visit(node.right)

            match node.op:
                case "+":
                    self.bytecode.append(OpCode.ADD)
                case "-":
                    self.bytecode.append(OpCode.SUB)
                case "*":
                    self.bytecode.append(OpCode.MUL)
                case "/":
                    self.bytecode.append(OpCode.DIV)

        elif isinstance(node, AssignNode):
            # Evalúa la expresión y asigna un índice local único si la variable es nueva
            self.visit(node.value)
            if node.name not in self.variables:
                self.variables[node.name] = len(self.variables)

            index = self.variables[node.name]
            self.bytecode.extend([OpCode.STORE_LOCAL, index])

        elif isinstance(node, VarNode):
            if node.name not in self.variables:
                raise NameError(f"Variable no definida: '{node.name}'")
            index = self.variables[node.name]
            self.bytecode.extend([OpCode.LOAD_LOCAL, index])

        elif isinstance(node, PrintNode):
            self.visit(node.expr)
            self.bytecode.append(OpCode.PRINT)

    def compile(self, nodes: list) -> list[int]:
        """Compila una lista de sentencias AST y añade la instrucción final HALT.

        Args:
            nodes: Lista de nodos raíz producida por Parser.parse().

        Returns:
            Lista plana de enteros lista para cargarse en la memoria de la VM.
        """
        for node in nodes:
            self.visit(node)

        self.bytecode.append(OpCode.HALT)
        return self.bytecode