from collections import Counter
from functools import reduce

from helper import exec_task, print_ex, read_file


class Data:
    labels: list[ int ]

    def __init__( self, lines: list[ str ] ):
        self.labels = [ int( lbl ) for lbl in lines ]


def task1( data: Data ) -> int:
    counter = Counter( data.labels )
    return reduce( lambda ttl, elem: ttl * elem, [ cnt[ 0 ] for cnt in counter.most_common( 3 ) ], 1 )


def task2( data: Data ) -> int:
    counter = Counter( data.labels )
    return reduce( lambda ttl, elem: ttl * elem, [ cnt[ 0 ] for cnt in counter.most_common()[ -3: ] ], 1 )


def main():
    exec_task( Data, task1, read_file( '../data/samples/year26/day26_01.sample' ), 186276 )
    exec_task( Data, task1, read_file( '../data/input/year26/day26_01.in' ), 129518750 )
    exec_task( Data, task2, read_file( '../data/samples/year26/day26_01.sample' ), 193050 )
    exec_task( Data, task2, read_file( '../data/input/year26/day26_01.in' ), 284756420 )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
