from collections import Counter
from collections.abc import Iterable

from helper import exec_task, print_ex, read_file


COLORS = 'oygbvr'
POINT_IDX = dict( [ (COLORS[ idx ], idx) for idx in range( len( COLORS ) ) ] )


class Data:
    points: list[ int ]

    def __init__( self, lines: list[ str ] ):
        self.points = [ POINT_IDX[ pt ] for pt in lines[ 0 ] ]
        pass


def task1( data: Data ) -> int:
    return programmed_way_length( data.points )


def task2( data: Data ) -> int:
    counter: Counter = Counter( data.points )
    return sum( 6 * (cnt - 1) for cnt in counter.values() ) + \
        programmed_way_length( sorted( (pt for pt in counter.keys()), reverse = True ) )


def programmed_way_length( program: Iterable[ int ] ) -> int:
    pos = POINT_IDX[ 'r' ]
    way = 0
    for next_pos in program:
        step_distance = next_pos - pos
        way += step_distance + (6 if step_distance <= 0 else 0)
        pos = next_pos
    return way


def main():
    exec_task( Data, task1, [ 'obbvb' ], 16 )
    exec_task( Data, task1, [ 'roygbv' ], 11 )
    exec_task( Data, task1, [ 'vbgyor' ], 30 )
    exec_task( Data, task1, [ 'vvvvvv' ], 35 )
    exec_task( Data, task1, read_file( '../data/input/year26/day26_02.in' ), 3415 )
    exec_task( Data, task2, [ 'rybryb' ], 32 )
    exec_task( Data, task2, [ 'vrvbvg' ], 33 )
    exec_task( Data, task2, [ 'groovyyoyo' ], 55 )
    exec_task( Data, task2, [ 'roygbvroygbvroygbv' ], 103 )
    exec_task( Data, task2, read_file( '../data/input/year26/day26_02.in' ), 5467 )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
