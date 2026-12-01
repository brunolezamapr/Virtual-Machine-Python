"""Módulo de gestión de memoria principal (RAM) para la máquina virtual.

Implementa un espacio de memoria lineal direccionable por bytes con
validación estricta de límites y rangos de valores.
"""


class Memory:
    """Representa la memoria RAM física de la máquina virtual."""

    def __init__(self, size: int):
        """Inicializa el bloque de memoria con ceros.

        Args:
            size: Capacidad total de la memoria en bytes.
        """
        self.size = size
        self._bytes = bytearray(size)

    def read(self, address: int) -> int:
        """Lee un byte de una dirección específica de memoria.

        Args:
            address: Índice o dirección de memoria a consultar.

        Returns:
            El valor entero almacenado en la dirección (0-255).

        Raises:
            IndexError: Si la dirección está fuera de los límites asignados.
        """
        if not (0 <= address < self.size):
            raise IndexError(
                f"Violación de acceso a memoria (Out of Bounds): {address}"
            )
        return self._bytes[address]

    def write(self, address: int, value: int) -> None:
        """Escribe un byte en una dirección específica de memoria.

        Args:
            address: Dirección de memoria de destino.
            value: Valor entero de 8 bits a almacenar (0-255).

        Raises:
            IndexError: Si la dirección está fuera de los límites asignados.
            ValueError: Si el valor excede el rango permitido para un byte.
        """
        if not (0 <= address < self.size):
            raise IndexError(
                f"Violación de acceso a memoria (Out of Bounds): {address}"
            )
        if not (0 <= value <= 255):
            raise ValueError("El valor debe ser un byte válido (0-255)")

        # Asegura el enmascaramiento a 8 bits antes de almacenar
        self._bytes[address] = value & 0xFF