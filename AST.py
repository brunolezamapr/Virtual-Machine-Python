class NumberNode:

    def __init__(self,value):

        self.value = value

    def __repr__(self):
        return f"Numero: {self.value}"
    
class VarNode:  
    def __init__(self,name):
        self.name = name

    def __repr__(self):
        return f"Nombre variable: {self.name}"
class BinOpNode:

    def __init__(self,left=None,op=None,right=None):
        self.left  = left
        self.op = op 
        self.right = right

    def __repr__(self):
        return f"Valor izquierdo: {self.left},op: {self.op}, Valor derecho: {self.right}"
class AssignNode:

    def __init__(self,name,value):
        self.name = name
        self.value = value


    def __repr__(self):
        return f"Nombre variable: {self.name}, Valor de la variable: {self.value}"
class PrintNode:

    def __init__(self,expr):
        self.expr = expr

    def __repr__(self):
        return f"Expresion: {self.expr}"