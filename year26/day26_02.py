from collections import Counter

from helper import exec_task, print_ex, read_file


POINT_IDX = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}


class Data:
    points: list[ int ]

    def __init__( self, lines: list[ str ] ):
        self.points = [ POINT_IDX[ pt ] for pt in lines[ 0 ] ]
        pass


def task1( data: Data ) -> int:
    pos = POINT_IDX[ 'r' ]
    way = 0
    for next_pos in data.points:
        step_distance = next_pos - pos
        way = way + step_distance
        if step_distance <= 0:
            way = way + 6
        pos = next_pos
    return way


def task2( data: Data ) -> int:
    counter: Counter = Counter( data.points )
    way = sum( 6 * (cnt - 1) for _, cnt in counter.items() )
    existing_items = ([ pt for pt, _ in counter.items() ])
    existing_items.sort( key = None, reverse = True )
    pos = 6
    for next_pos in existing_items:
        way += 6 + next_pos - pos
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
