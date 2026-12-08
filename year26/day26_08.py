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


class StepInfo:
    pos_from: int
    pos_to: int

    def __init__( self, pos_from: int, pos_to: int ) -> None:
        self.pos_from = pos_from
        self.pos_to = pos_to


def task1( data: Data ) -> str:
    return get_code( data.seed, data.offset, data.limit )


def task2( data: Data ) -> str:
    return get_code( data.seed, TASK2_OFFSET_BIAS + data.offset, data.limit )


def get_code( seed: str, offset: int, limit: int ) -> str:
    step_start = len( seed )
    steps: list[ StepInfo ] = [ ]
    step = 0
    while step_start < offset + limit:
        steps.append( StepInfo( step, step_start ) )
        step += 1
        step_start += step
    return "".join( get_symbol( pos, seed, steps ) for pos in range( offset, offset + limit ) )


def get_symbol( pos: int, seed: str, steps: list[ StepInfo ] ) -> str:
    step = None
    while pos >= len( seed ):
        pos, step = get_symbol_origin( pos, step, steps )
    return seed[ pos ]


def get_symbol_origin( symbol_pos: int, symbol_step: int | None, steps: list[ StepInfo ] ) -> tuple[ int, int ]:
    if symbol_step is None:
        symbol_step = len( steps ) - 1
    while symbol_pos < steps[ symbol_step ].pos_to:
        symbol_step -= 1
    target_offset = symbol_pos - steps[ symbol_step ].pos_to
    step_length = symbol_step + 1
    source_offset = step_length - target_offset - 1
    return steps[ symbol_step ].pos_from + source_offset, symbol_step


def main():
    test_data = read_file( '../data/samples/year26/day26_08.sample' )
    input_data = read_file( '../data/input/year26/day26_08.in' )
    exec_task( Data, task1, test_data, "dceacbed" )
    exec_task( Data, task1, input_data, "pdtcsgcmgdtcmwpd" )
    exec_task( Data, task2, test_data, "edebcaac" )
    exec_task( Data, task2, input_data, "wpdtmcsgwpddgmwp" )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
