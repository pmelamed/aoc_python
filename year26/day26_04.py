from helper import exec_task, print_ex, read_file


class Data:
    lines: list[ str ]

    def __init__( self, lines: list[ str ] ):
        self.lines = lines


def task1( data: Data ) -> int:
    return sum( get_min_pattern_len( barcode ) for barcode in data.lines )


def task2( data: Data ) -> int:
    return get_min_pattern_len( "".join( data.lines ) )


def get_min_pattern_len( barcode: str ) -> int:
    for pattern_len in range( 1, len( barcode ) ):
        if try_pattern_len( barcode, pattern_len ):
            return pattern_len
    return len( barcode )


def try_pattern_len( barcode: str, pattern_len: int ) -> bool:
    pattern: list[str] = [ c for c in barcode[ :pattern_len ] ]
    start_idx = pattern_len
    while start_idx < len( barcode ):
        idx = 0
        while start_idx + idx < len( barcode ) and idx < pattern_len:
            if not color_matches( pattern[ idx ], barcode[ start_idx + idx ] ):
                return False
            if pattern[ idx ] == '?':
                pattern[ idx ] = barcode[ start_idx + idx ]
            idx += 1
        start_idx += pattern_len
    return True


def color_matches( c1: str, c2: str ) -> bool:
    return c1 == '?' or c2 == '?' or c1 == c2

TASK1_SAMPLE = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

TASK2_SAMPLE = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""
def main():
    exec_task( Data, task1, TASK1_SAMPLE.split(), 16 )
    exec_task( Data, task1, read_file( '../data/input/year26/day26_04.in' ), 8027 )
    exec_task( Data, task2, TASK2_SAMPLE.split(), 16 )
    exec_task( Data, task2, read_file( '../data/input/year26/day26_04.in' ), 1696 )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
