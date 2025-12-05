import json
import argparse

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

def main():
    parser = argparse.ArgumentParser()
    # parser.add_argument('-h', '--help', action="store_true")
    parser.add_argument('-i', '--input', required=True, 
                        type=str, help='(required) Name of the input \
                        JSON file with instructions')
    parser.add_argument('-o', '--output', required=True, 
                        type=str, help='(required) Name of the binary \
                        output result (can be run with the interpreter!)')
    parser.add_argument('-t', '--test', action="store_true", 
                        help="(optional) Runs a test case")
    args = parser.parse_args()
    INPUT = args.input
    OUTPUT = args.output
    TEST = args.test
    args_1 = INPUT, OUTPUT, TEST
    for a in args_1:
        print(a, type(a))

if __name__ == "__main__":
    main()
