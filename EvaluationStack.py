
class StackOverflowError(Exception):
    """Excepcion lanzada cuando la pila excede su capacidad máxima"""
    pass

class StackUnderflowError(Exception):
    """Excepción lanzada cuando se intenta extraer un elemento de una pila vacía."""
    pass

class EvaluationStack:

    def __init__(self,capacity: int = 256):

        self.capacity = capacity
        self._data = []

    def push(self,value:int) -> None:

        if len(self._data) >= self.capacity:
            raise StackOverflowError(f"Error: La pila ha alcanzado su capacidad máxima ({self.capacity}).")
        self._data.append(value)

    def pop(self) -> int:
        if self.is_empty():
            raise StackUnderflowError("Error: Intento de POP en una pila vacía (Stack Underflow).")
        return self._data.pop()


    def peek(self) -> int:
        if self.is_empty():
            raise StackUnderflowError("Error: La pila está vacía.")
        return self._data[-1]
    
    def is_empty(self) -> bool:
        """Devuelve True si la pila no contiene elementos."""
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)


    def __repr__(self):
        return f"Stack {self._data}"


