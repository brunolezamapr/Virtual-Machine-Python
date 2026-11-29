import re


class Lexer:

    def __init__(self,text):
        self.text = text
        self.pos = 0
        self.tokens = []


    def tokenize(self):

        while self.pos < len(self.text):
            current_char = self.text[self.pos]

            if current_char in (" ", "\n"):
                self.pos += 1
                continue

            elif current_char == "+":
                self.tokens.append(("PLUS","+"))
                self.pos += 1
            elif current_char == "-":
                self.tokens.append(("MINUS","-"))
                self.pos += 1
            elif current_char == "*":
                self.tokens.append(("MULT","*"))
                self.pos += 1
            elif current_char == "/":
                self.tokens.append(("DIV","/"))
                self.pos += 1
            elif current_char == "=":
                self.tokens.append(("ASSIGN","="))
                self.pos += 1 
            elif current_char == "(":
                self.tokens.append(("LPAREN","("))
                self.pos += 1
            elif current_char == ")":
                    self.tokens.append(("RPAREN",")"))
                    self.pos += 1
            elif current_char.isdigit():
                num_str = ""
                while self.pos < len(self.text) and self.text[self.pos].isdigit():
                    num_str += self.text[self.pos]
                    self.pos += 1
                    
                valor_entero = int(num_str)
                self.tokens.append(("NUMBER",valor_entero))
            elif current_char.isalpha():
                palabra = ""
                while self.pos < len(self.text) and self.text[self.pos].isalpha():
                    palabra += self.text[self.pos]
                    self.pos += 1
                    
                if palabra == "print":
                        self.tokens.append(("KEYWORD","print"))
                else:
                        self.tokens.append(("IDENTIFIER",palabra))
            else:
                raise SyntaxError("Carácter no valido")
    
        return self.tokens


