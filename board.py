import random
from dataclasses import dataclass
from typing import Literal
from board_c import CBoardLib

Direction = Literal["up", "down", "left", "right"]

_c = CBoardLib()

@dataclass
class Board:
    size: int

    def __post_init__(self) -> None:
        if self.size < 2:
            raise ValueError("size must be >= 2")
        self.tiles = list(range(1, self.size * self.size)) + [0]
        self.blank_index = self.size * self.size - 1

    def move(self, direction: Direction) -> bool:
        ok, new_blank = _c.move(self.tiles, self.size, self.blank_index, direction)
        if ok:
            self.blank_index = new_blank
        return ok

    def shuffle(self, steps: int = 200, seed: int | None = None) -> None:
        if seed is None:
            seed = random.randrange(0, 2**32)
        self.blank_index = _c.shuffle(self.tiles, self.size, steps, seed)

    def is_solved(self) -> bool:
        return self.tiles == list(range(1, self.size * self.size)) + [0]