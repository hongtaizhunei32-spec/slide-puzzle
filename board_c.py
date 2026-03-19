# board_c.py
import ctypes
from pathlib import Path

_DIR_MAP = {"up": 0, "down": 1, "left": 2, "right": 3}

class CBoardLib:
    def __init__(self):
        dll_path = Path(__file__).with_name("board_c.dll")
        self.lib = ctypes.CDLL(str(dll_path))

        self.lib.board_move.argtypes = [
            ctypes.POINTER(ctypes.c_int),
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_int),
            ctypes.c_int,
        ]
        self.lib.board_move.restype = ctypes.c_int

        self.lib.board_shuffle.argtypes = [
            ctypes.POINTER(ctypes.c_int),
            ctypes.c_int,
            ctypes.POINTER(ctypes.c_int),
            ctypes.c_int,
            ctypes.c_uint,
        ]
        self.lib.board_shuffle.restype = None

    def move(self, tiles, size, blank_index, direction):
        arr_type = ctypes.c_int * (size * size)
        arr = arr_type(*tiles)
        b = ctypes.c_int(blank_index)

        ok = self.lib.board_move(arr, size, ctypes.byref(b), _DIR_MAP[direction])

        if ok:
            tiles[:] = list(arr)
            return True, b.value
        return False, blank_index

    def shuffle(self, tiles, size, steps, seed):
        arr_type = ctypes.c_int * (size * size)
        arr = arr_type(*tiles)
        b = ctypes.c_int(0)

        self.lib.board_shuffle(arr, size, ctypes.byref(b), steps, seed)

        tiles[:] = list(arr)
        return b.value