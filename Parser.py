from AST import AssignNode,BinOPNode,NumberNode,PrintNode,VarNode


class Parser:

    def __init__(self,tokens):
        self.tokens = tokens
        self.pos = 0


    def current_token(self):
        if self.pos >= len(self.tokens):
            return None
        
        return self.tokens[self.pos]

    def eat(self,token_type:str):
        token = self.current_token()
        if token and token[0] == token_type:
            self.pos += 1
            return token
        raise SyntaxError("Token lo valido")

    def expr(self):
        node = self.term()
        while self.current_token() is not None and self.current_token()[0] in ("PLUS","MINUS"):
            token_type = self.current_token()[0]
            op = self.current_token()[1]
            self.eat(token_type)
            right = self.term()
            node = BinOPNode(node,op,right)
        return node

    def term(self):
        node = self.factor()
        while self.current_token() is not None and self.current_token()[0] in ("MULT","DIV"):
            token_type = self.current_token()[0]
            op = self.current_token()[1]
            self.eat(token_type)
            right = self.factor()
            node = BinOPNode(node,op,right)

        return node



    def factor(self):
        
        token = self.current_token() 
        if token is not None and token[0] == "NUMBER":
            token = self.eat("NUMBER")
            return NumberNode(token[1])
        elif token is not None and token[0] == "IDENTIFIER":
            token = self.eat("IDENTIFIER")
            return VarNode(token[1])
        elif token is not None and  token[0] ==  "LPAREN":
            token = self.eat("LPAREN")
            node = self.expr()
            token = self.eat("RPAREN")
            return node
        else:
            raise SyntaxError("Tipo de token no válido")


    def statement(self):

        token = self.current_token()
        if token is not None and token[0] == "KEYWORD" and token[1] == "print":
            self.eat("KEYWORD")
            self.eat("LPAREN")
            expr_node = self.expr()
            self.eat("RPAREN")
            return PrintNode(expr_node)
        elif token is not None and token[0] == "IDENTIFIER":
            var_name = token[1]
            self.eat("IDENTIFIER")
            self.eat("ASSIGN")
            val_node = self.expr()
            return AssignNode(var_name,val_node)
        else:
            raise SyntaxError("Sentencia no valida")

    def parse(self):

        statements = []
        while self.current_token() is not None:
            statements.append(self.statement())

        return statements
