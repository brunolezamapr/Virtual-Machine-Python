
class Memory:

    def __init__(self,size):
        self.size = size
        self._bytes = bytearray(size)


    def read(self,address:int) -> int:
        if not(0 <= address < self.size):
            raise IndexError("Violación de acceso a memoria (Out of Bounds)")
        return self._bytes[address]

    def write(self,address: int,value:int):

        if not (0 <= address < self.size):
            raise IndexError("Violación de acceso a memoria (Out of Bounds)")
        if not (0 <= value <= 255):
            raise ValueError("El valor debe de ser un byte valido (0-255)")

        self._bytes[address] = value & 0xFF

