MASK64 = (1 << 64) - 1

def collatz_step(x: int) -> int:
    if x % 2 == 0:
        return x // 2
    else:
        return 3 * x + 1

def mix64(x: int) -> int:
    x &= MASK64
    x ^= (x >> 30)
    x *= 0xBF58476D1CE4E5B9
    x &= MASK64
    x ^= (x >> 27)
    x *= 0x94D049BB133111EB
    x &= MASK64
    x ^= (x >> 31)
    return x & MASK64

class CollatzRNG:
    def __init__(self, seed: int):
        self.state = seed & MASK64
        if self.state == 0:
            self.state = 1

    def next_u64(self) -> int:
        self.state = collatz_step(self.state)
        self.state = mix64(self.state)
        return self.state
