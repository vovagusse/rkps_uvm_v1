def mask(n: int):
    return 2**n-1

def asm_load_const(A:int, B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 31 - 9 + 1 # 23
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_read_mem(A:int, B:int, C:int, D:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1   # 5
    b_sh = 8 - 5 + 1   # 4
    c_sh = 17 - 9 + 1  # 9
    d_sh = 21 - 18 + 1 # 4
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    cmd |= (D & mask(d_sh)) << (a_sh + b_sh + c_sh)
    return cmd.to_bytes(length=4, byteorder='little')

def asm_write_mem(A:int, B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 12 - 9 + 1 # 4
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')


def asm_bswap(A:int, B:int, C:int):
    cmd: int = 0
    a_sh = 4 - 0 + 1  # 5
    b_sh = 8 - 5 + 1  # 4
    c_sh = 12 - 9 + 1 # 4
    cmd |= (A & mask(a_sh)) << 0  
    cmd |= (B & mask(b_sh)) << a_sh
    cmd |= (C & mask(c_sh)) << (a_sh + b_sh)
    return cmd.to_bytes(length=4, byteorder='little')

# Тестируем чё там да как

cmd_test = (
    (19, 7, 1),
    (15, 2, 171, 4),
    (0, 15, 3),
    (17, 11, 5)
)

results = (
    asm_load_const(*cmd_test[0]),
    asm_read_mem(*cmd_test[1]),
    asm_write_mem(*cmd_test[2]),
    asm_bswap(*cmd_test[3])
)


def beautiful_result(res: bytes):
    return ", ".join( [ hex(i) for i in res ] ) if res is not None else None

#printing!!!
for i in results:
    print( beautiful_result(i), "\t", i, )
