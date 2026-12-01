"""Módulo de análisis sintáctico mediante Descenso Recursivo (Recursive Descent).

Transforma la lista secuencial de tokens generada por el Lexer en un
Árbol de Sintaxis Abstracta (AST) respetando la precedencia de operadores.
"""

from AST import AssignNode, BinOPNode, NumberNode, PrintNode, VarNode,ASTNode


class Parser:
    """Analizador sintáctico descendente con soporte para precedencia matemática."""

    def __init__(self, tokens: list[tuple[str, object]]):
        """Inicializa el parser con el flujo de tokens.

        Args:
            tokens: Lista de tuplas (TIPO, VALOR) producida por el Lexer.
        """
        self.tokens = tokens
        self.pos = 0

    def current_token(self) -> tuple[str, object] | None:
        """Devuelve el token actual sin consumirlo, o None si llegó al final."""
        if self.pos >= len(self.tokens):
            return None
        return self.tokens[self.pos]

    def eat(self, token_type: str) -> tuple[str, object]:
        """Valida el tipo del token actual, avanza el puntero y lo devuelve.

        Args:
            token_type: Tipo de token esperado según la regla gramatical.

        Returns:
            La tupla del token consumido.

        Raises:
            SyntaxError: Si el token actual no coincide con el esperado.
        """
        token = self.current_token()
        if token and token[0] == token_type:
            self.pos += 1
            return token
        raise SyntaxError(f"Token no válido: se esperaba '{token_type}', se obtuvo '{token}'")

    def expr(self) -> ASTNode:
        """Analiza sumas y restas (menor precedencia matemática)."""
        node = self.term()
        while self.current_token() is not None and self.current_token()[0] in ("PLUS", "MINUS"):
            token_type = self.current_token()[0]
            op = self.current_token()[1]
            self.eat(token_type)
            right = self.term()
            node = BinOPNode(node, op, right)
        return node

    def term(self) -> ASTNode:
        """Analiza multiplicaciones y divisiones (mayor precedencia que suma/resta)."""
        node = self.factor()
        while self.current_token() is not None and self.current_token()[0] in ("MULT", "DIV"):
            token_type = self.current_token()[0]
            op = self.current_token()[1]
            self.eat(token_type)
            right = self.factor()
            node = BinOPNode(node, op, right)
        return node

    def factor(self) -> ASTNode:
        """Analiza unidades básicas: números, variables o subexpresiones entre paréntesis."""
        token = self.current_token()
        if token is not None and token[0] == "NUMBER":
            token = self.eat("NUMBER")
            return NumberNode(token[1])
        elif token is not None and token[0] == "IDENTIFIER":
            token = self.eat("IDENTIFIER")
            return VarNode(token[1])
        elif token is not None and token[0] == "LPAREN":
            self.eat("LPAREN")
            node = self.expr()
            self.eat("RPAREN")
            return node
        else:
            raise SyntaxError(f"Factor inesperado en la expresión: {token}")

    def statement(self) -> ASTNode:
        """Analiza una sentencia completa (asignación de variable o llamada a print)."""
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
            return AssignNode(var_name, val_node)
        else:
            raise SyntaxError(f"Sentencia no válida: {token}")

    def parse(self) -> list[ASTNode]:
        """Procesa todo el flujo de tokens hasta construir la lista de sentencias del AST."""
        statements = []
        while self.current_token() is not None:
            statements.append(self.statement())
        return statements