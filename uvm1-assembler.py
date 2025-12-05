def mask(n: int):
    return 2**n-1

def asm_load_const(B:int, C:int):
    cmd: int = 0
    cmd |= (19 & mask(5)) << 0 #opcode
    cmd |= (B & mask(4)) << 5
    cmd |= (C & mask(23)) << (5+4)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_read_mem(B:int, C:int, D:int):
    cmd: int = 0
    cmd |= (15 & mask(5)) << 0 #opcode
    cmd |= (B & mask(4)) << 5
    cmd |= (C & mask(9)) << (5+4)
    cmd |= (D & mask(4)) << (5+4+9)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_write_mem(B:int, C:int):
    cmd: int = 0
    cmd |= (0 & mask(5)) << 0 #opcode
    cmd |= (B & mask(4)) << 5
    cmd |= (C & mask(4)) << (5+4)
    return cmd.to_bytes(length=4, byteorder='little')


def asm_bswap(B:int, C:int):
    cmd: int = 0
    cmd |= (17 & mask(5)) << 0 #opcode
    cmd |= (B & mask(4)) << 5
    cmd |= (C & mask(4)) << (5+4)
    return cmd.to_bytes(length=4, byteorder='little')

