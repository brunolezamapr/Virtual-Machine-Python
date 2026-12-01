"""Módulo de análisis léxico (Tokenizer).

Convierte una cadena de código fuente en una secuencia plana de tokens
tipados para su posterior procesamiento sintáctico.
"""


class Lexer:
    """Analizador léxico basado en recorrido carácter por carácter."""

    def __init__(self, text: str):
        """Inicializa el lexer con el código fuente a analizar.

        Args:
            text: Código fuente en texto plano.
        """
        self.text = text
        self.pos = 0
        self.tokens = []

    def tokenize(self) -> list[tuple[str, object]]:
        """Escanea todo el texto de entrada y genera la lista de tokens.

        Returns:
            Lista de tuplas con el formato (TIPO_TOKEN, VALOR).

        Raises:
            SyntaxError: Si encuentra un carácter no reconocido por la gramática.
        """
        while self.pos < len(self.text):
            current_char = self.text[self.pos]

            # Ignorar espacios en blanco y saltos de línea
            if current_char in (" ", "\n", "\t", "\r"):
                self.pos += 1
                continue

            # Operadores aritméticos y delimitadores de un solo carácter
            if current_char == "+":
                self.tokens.append(("PLUS", "+"))
                self.pos += 1
            elif current_char == "-":
                self.tokens.append(("MINUS", "-"))
                self.pos += 1
            elif current_char == "*":
                self.tokens.append(("MULT", "*"))
                self.pos += 1
            elif current_char == "/":
                self.tokens.append(("DIV", "/"))
                self.pos += 1
            elif current_char == "=":
                self.tokens.append(("ASSIGN", "="))
                self.pos += 1
            elif current_char == "(":
                self.tokens.append(("LPAREN", "("))
                self.pos += 1
            elif current_char == ")":
                self.tokens.append(("RPAREN", ")"))
                self.pos += 1

            # Literales numéricos enteros
            elif current_char.isdigit():
                num_str = ""
                while self.pos < len(self.text) and self.text[self.pos].isdigit():
                    num_str += self.text[self.pos]
                    self.pos += 1
                self.tokens.append(("NUMBER", int(num_str)))

            # Identificadores de variables y palabras reservadas
            elif current_char.isalpha():
                word = ""
                while self.pos < len(self.text) and self.text[self.pos].isalpha():
                    word += self.text[self.pos]
                    self.pos += 1

                if word == "print":
                    self.tokens.append(("KEYWORD", "print"))
                else:
                    self.tokens.append(("IDENTIFIER", word))

            else:
                raise SyntaxError(f"Carácter no válido en el código fuente: '{current_char}'")

        return self.tokens