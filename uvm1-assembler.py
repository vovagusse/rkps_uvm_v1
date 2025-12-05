def mask(n: int):
    return 2**n-1

def asm_load_const(B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 31 - 9 + 1 # 23
    A = 19
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_read_mem(B:int, C:int, D:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1   # 5
    b_sh = 8 - 5 + 1   # 4
    c_sh = 17 - 9 + 1  # 9
    d_sh = 21 - 18 + 1 # 4
    A = 15
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    cmd |= (D & mask(d_sh)) << (a_sh + b_sh + c_sh)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_write_mem(B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 12 - 9 + 1 # 4
    A = 0
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')


def asm_bswap(B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 12 - 9 + 1 # 4
    A = 17
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')

