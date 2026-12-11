from functools import reduce
from struct import unpack

from helper import exec_task, print_ex, read_file


OP_ACC_ADD = 0
OP_SUB_ACC = 1

COMPARE_NONE = 0
COMPARE_GT = 1
COMPARE_LT = 2


class Instruction:
    op: int
    op_arg: int
    cmp: int
    cmp_arg: int

    def __init__( self, op: int, op_arg: int, cmp: int = COMPARE_NONE, cmp_arg: int = 0 ) -> None:
        self.op = op
        self.op_arg = op_arg
        self.cmp = cmp
        self.cmp_arg = cmp_arg

    def __str__( self ) -> str:
        return (f"{("+" + str( self.op_arg )) if self.op == OP_ACC_ADD else (str( self.op_arg ) + "-")} "
                f"{self.cmp} {self.cmp_arg}")


class Data:
    instructions: list[ Instruction ]

    def __init__( self, lines: list[ str ] ):
        self.instructions = [ decode_instruction( line ) for line in lines ]


def task1( data: Data ) -> int:
    return reduce( exec_instruction, data.instructions, 2026 )


def task2( data: Data ) -> int:
    results = {2026}
    count = 0
    for instruction in data.instructions[::-1]:
        next_results = set()
        for r in [reverse_exec_instruction( acc, instruction ) for acc in results]:
            next_results.update(r)
        results = next_results
        count += 1
        print(f"{count:4} {len(results):4}")
    return len( results )


def decode_instruction( instr_str: str ) -> Instruction:
    split = instr_str.split( ' ' )
    match split:
        case [ "acc", "=", "acc", "+", arg1 ]:
            return Instruction( OP_ACC_ADD, int( arg1 ) )
        case [ "acc", "=", arg1, "-", "acc" ]:
            return Instruction( OP_SUB_ACC, int( arg1 ) )
        case [ "acc", "=", "acc", "+", arg1, "if", "acc", cmp_type, arg2 ]:
            return Instruction(
                OP_ACC_ADD,
                int( arg1 ),
                COMPARE_GT if cmp_type == ">" else COMPARE_LT,
                int( arg2 )
            )
        case [ "acc", "=", arg1, "-", "acc", "if", "acc", cmp_type, arg2 ]:
            return Instruction(
                OP_SUB_ACC,
                int( arg1 ),
                COMPARE_GT if cmp_type == ">" else COMPARE_LT,
                int( arg2 )
            )
        case _:
            assert False, f"Wrong instruction format: {instr_str}"


def exec_instruction( acc: int, instr: Instruction ) -> int:
    if instr.cmp == COMPARE_GT and acc <= instr.cmp_arg: return acc
    if instr.cmp == COMPARE_LT and acc >= instr.cmp_arg: return acc
    if instr.op == OP_ACC_ADD: return acc + instr.op_arg
    if instr.op == OP_SUB_ACC: return instr.op_arg - acc
    assert False, f"Wrong instruction: {instr}"


def reverse_exec_instruction( acc: int, instr: Instruction ) -> list[ int ]:
    prev_value = 0
    if instr.op == OP_ACC_ADD:
        prev_value = acc - instr.op_arg
    if instr.op == OP_SUB_ACC:
        prev_value = instr.op_arg - acc
    result = [ ]
    if acc_matches_instruction( prev_value, instr ):
        result.append( prev_value )
    if not acc_matches_instruction( acc, instr ):
        result.append( acc )
    # print(instr, prev_value, acc, result)
    return result


def acc_matches_instruction( acc: int, instr: Instruction ) -> bool:
    return instr.cmp == COMPARE_NONE \
        or (instr.cmp == COMPARE_GT and acc > instr.cmp_arg) \
        or (instr.cmp == COMPARE_LT and acc < instr.cmp_arg)


def main():
    test_data = read_file( '../data/samples/year26/day26_11_1.sample' )
    input_data = read_file( '../data/input/year26/day26_11.in' )
    exec_task( Data, task1, test_data, 3545 )
    exec_task( Data, task1, input_data, 5227723 )
    exec_task( Data, task2, test_data, 40 )
    exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
