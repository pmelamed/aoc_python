from collections import Counter, defaultdict

from helper import exec_task, print_ex, read_file


class Data:
    connections: dict[ int, set[ int ] ]
    max_id: int

    def __init__( self, lines: list[ str ] ):
        self.connections = defaultdict( set )
        for line in lines:
            lnk1_str, lnk2_strs = line.split( '-' )
            lnk1 = int( lnk1_str )
            for lnk2 in [ int( lnk2_str ) for lnk2_str in lnk2_strs.split( ',' ) ]:
                self.connections[ lnk1 ].add( lnk2 )
                self.connections[ lnk2 ].add( lnk1 )
        self.max_id = max( self.connections.keys() )


def task1( data: Data ) -> int:
    wave = set( node for node in data.connections.keys() if len( data.connections[ node ] ) == 2 )
    depths = Counter(
            dict( [ (node, int( 0 ) if node in wave else data.max_id * 2) for node in data.connections.keys() ] )
    )
    while len( wave ) > 0:
        node = wave.pop()
        linked_depth = depths[ node ] + 1
        for linked in data.connections[ node ]:
            if depths[ linked ] > linked_depth:
                depths[ linked ] = linked_depth
                wave.add( linked )
    return depths.most_common( 1 )[ 0 ][ 0 ]


def task2( data: Data ) -> int:
    return 0


TASK1_TEST = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def main():
    test_data = TASK1_TEST.strip().split( '\n' )
    input_data = read_file( '../data/input/year26/day26_06.in' )
    exec_task( Data, task1, test_data, 6 )
    exec_task( Data, task1, input_data, 1365 )
    # exec_task( Data, task2, test_data, None )
    exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
