
class NumberNode:

    def __init__(self,value):
        self.value = value

    def __repr__(self):
        return f"Number node: {self.value}"
class VarNode:

    def __init__(self,name):
        self.name = name

    def __repr__(self):
        return f"Variable name: {self.name}"

class BinOPNode:

    def __init__(self,left=None,op=None,right=None):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"Left: {self.left}, Op: {self.op}, Right:{self.right}"

 
class AssignNode:

    def __init__(self,name,value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Nombre de la variable {self.name},valor del nodo: {self.value}"

class PrintNode:

    def __init__(self,expr):
        self.expr = expr


    def __repr__(self):
        return f"Expresion del Nodo: {self.expr}"
    