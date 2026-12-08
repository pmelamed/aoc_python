from helper import exec_task, print_ex, read_file


TASK2_OFFSET_BIAS: int = 100_000_000_000_000


class Data:
    seed: str
    offset: int
    limit: int

    def __init__( self, lines: list[ str ] ):
        self.seed = lines[ 0 ].split( ": " )[ 1 ]
        self.offset = int( lines[ 1 ].split( ": " )[ 1 ] ) - 1
        self.limit = int( lines[ 2 ].split( ": " )[ 1 ] )
        pass


def task1( data: Data ) -> str:
    required_length: int = data.offset + data.limit
    seed = data.seed
    step = 0
    while len( seed ) < required_length:
        seed = transform( seed, step )
        step += 1
    return seed[ data.offset:data.offset + data.limit ]


def task2( data: Data ) -> int:
    # len( data.seed ) + ( s + 1 ) * s / 2 >= TASK2_OFFSET_BIAS + data.offset + data.limit
    # s^2 + s - ( TASK2_OFFSET_BIAS + data.offset + data.limit - len( data.seed ) ) * 2 >= 0
    # a = 1 ; b = 1 ; c = - ( TASK2_OFFSET_BIAS + data.offset + data.limit - len( data.seed ) ) * 2
    # D = b^2 - 4ac = 1 + 8 * ( TASK2_OFFSET_BIAS + data.offset + data.limit - len( data.seed ) )
    # x1,2 = (-b +- SQRT(D))/2
    # x = (-1 + sqrt(D)) / 2
    # d = 1 + 8 * (TASK2_OFFSET_BIAS + data.offset + data.limit - len( data.seed ))
    # x = (-1 + math.sqrt( d )) / 2
    # print( f"Number of step = {x}" )
    step_start = len( data.seed )
    steps = [ ]
    step = 0
    while step_start < TASK2_OFFSET_BIAS + data.offset + data.limit:
        steps.append( (step, step_start, step + 1) )
        step += 1
        step_start += step

    return len( steps )


def get_code( seed: str, offset: int, limit: int ) -> str:
    step_start = len( seed )
    steps = [ ]
    step = 0
    while step_start < offset + limit:
        steps.append( (step, step_start, step + 1) )
        step += 1
        step_start += step
    return "".join( get_symbol( pos, steps ) for pos in range( offset, offset + limit ) )


def get_symbol( pos: int, steps: list[ tuple[ int, int ] ] ) -> str:
    return ""


def transform( seed: str, step: int ) -> str:
    return seed + seed[ step: step + step + 1 ][ ::-1 ]


def get_symbol_origin( symbol_pos: int, symbol_step: int ) -> tuple[ int, int ]:
    return (0, 0)


def main():
    test_data = read_file( '../data/samples/year26/day26_08.sample' )
    input_data = read_file( '../data/input/year26/day26_08.in' )
    # exec_task( Data, task1, test_data, "dceacbed" )
    # exec_task( Data, task1, input_data, None )
    exec_task( Data, task2, test_data, None )
    exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
