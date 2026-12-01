"""Definición de los nodos del Árbol de Sintaxis Abstracta (AST).

Cada clase representa una construcción sintáctica del lenguaje
(literales, variables, operaciones binarias, asignaciones y salida).
"""


class ASTNode:
    """Clase base para todos los nodos del Árbol de Sintaxis Abstracta."""
    ...

class NumberNode(ASTNode):
    """Representa un valor numérico literal."""

    def __init__(self, value: int):
        self.value = value

    def __repr__(self) -> str:
        return f"Numero: {self.value}"


class VarNode(ASTNode):
    """Representa la referencia o lectura de una variable."""

    def __init__(self, name: str):
        self.name = name

    def __repr__(self) -> str:
        return f"Nombre variable: {self.name}"


class BinOPNode(ASTNode):
    """Representa una operación binaria entre dos subexpresiones."""

    def __init__(self, left: ASTNode, op: str, right: ASTNode):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self) -> str:
        return f"Valor izquierdo: {self.left}, op: {self.op}, Valor derecho: {self.right}"


class AssignNode(ASTNode):
    """Representa la asignación de una expresión a un identificador."""

    def __init__(self, name: str, value: ASTNode):
        self.name = name
        self.value = value

    def __repr__(self) -> str:
        return f"Nombre variable: {self.name}, Valor de la variable: {self.value}"


class PrintNode(ASTNode):
    """Representa una sentencia de impresión por consola."""

    def __init__(self, expr: ASTNode):
        self.expr = expr

    def __repr__(self) -> str:
        return f"Expresion: {self.expr}"