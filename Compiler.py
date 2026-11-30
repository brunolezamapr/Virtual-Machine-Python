from AST import (AssignNode,BinOpNode,NumberNode,PrintNode,VarNode)
from VirtualCPU import OpCode

class Compiler:

    def __init__(self):
        self.bytecode = []
        self.variables = {}

    def visit(self,node):

        if isinstance(node,NumberNode):
            self.bytecode.extend([OpCode.PUSH,node.value])
        elif isinstance(node,BinOpNode):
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
        elif isinstance(node,AssignNode):
            self.visit(node.value)
            if not  node.name in self.variables:
                self.variables[node.name] = len(self.variables)

            index = self.variables[node.name]
            self.bytecode.extend([OpCode.STORE_LOCAL,index])
        elif isinstance(node,VarNode):
            if not node.name in self.variables:
                raise NameError(f"Variable no definida: {node.name}")
            index = self.variables[node.name]
            self.bytecode.extend((OpCode.LOAD_LOCAL,index))
        elif isinstance(node,PrintNode):
            self.visit(node.expr)
            self.bytecode.append(OpCode.PRINT)

    def compile(self,nodes):

        for node in nodes:
            self.visit(node)

        self.bytecode.append(OpCode.HALT)
        return self.bytecode