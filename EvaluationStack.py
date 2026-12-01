"""Módulo de pila de evaluación (Evaluation Stack) basada en estructura LIFO.

Proporciona almacenamiento temporal para operandos y resultados intermedios
durante la ejecución de instrucciones en la CPU virtual.
"""


class StackOverflowError(Exception):
    """Excepción lanzada cuando la pila excede su capacidad máxima."""


class StackUnderflowError(Exception):
    """Excepción lanzada cuando se intenta extraer un elemento de una pila vacía."""


class EvaluationStack:
    """Implementa una pila de enteros con control explícito de desbordamiento."""

    def __init__(self, capacity: int = 256):
        """Inicializa una pila vacía con una capacidad fija.

        Args:
            capacity: Número máximo de elementos permitidos en la pila.
        """
        self.capacity = capacity
        self._data = []

    def push(self, value: int) -> None:
        """Inserta un valor en el tope de la pila.

        Args:
            value: Dato entero a apilar.

        Raises:
            StackOverflowError: Si la pila ha alcanzado su capacidad máxima.
        """
        if len(self._data) >= self.capacity:
            raise StackOverflowError(
                f"Error: La pila ha alcanzado su capacidad máxima ({self.capacity})."
            )
        self._data.append(value)

    def pop(self) -> int:
        """Extrae y devuelve el elemento ubicado en el tope de la pila.

        Returns:
            El entero que se encontraba en la cima.

        Raises:
            StackUnderflowError: Si la pila no contiene elementos.
        """
        if self.is_empty():
            raise StackUnderflowError(
                "Error: Intento de POP en una pila vacía (Stack Underflow)."
            )
        return self._data.pop()

    def peek(self) -> int:
        """Consulta el elemento del tope de la pila sin extraerlo.

        Returns:
            El entero ubicado en la cima.

        Raises:
            StackUnderflowError: Si la pila está vacía.
        """
        if self.is_empty():
            raise StackUnderflowError("Error: La pila está vacía.")
        return self._data[-1]

    def is_empty(self) -> bool:
        """Verifica si la pila carece de elementos."""
        return len(self._data) == 0

    def __len__(self) -> int:
        """Devuelve la cantidad actual de elementos en la pila."""
        return len(self._data)

    def __repr__(self) -> str:
        """Devuelve una representación legible del estado actual de la pila."""
        return f"Stack {self._data}"