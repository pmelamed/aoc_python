import math
from collections import Counter, defaultdict
from typing import Iterable, Optional

from geom2d import Coord2D
from helper import exec_task, print_ex, read_file


ADJUST_POSITIONS = {
    1: Coord2D( 47, 30 ),
    2: Coord2D( 29, 59 ),
    3: Coord2D( 56, 35 )
}


class Data:
    connections: dict[ int, set[ int ] ]
    edge_size: int
    sample_points: dict[ int, Coord2D ]
    target_node: int

    def __init__( self, args: tuple[ list[ str ], dict[ int, Coord2D ], int ] ):
        lines, self.sample_points, self.target_node = args
        self.connections = defaultdict( set )
        for line in lines:
            lnk1_str, lnk2_strs = line.split( '-' )
            lnk1 = int( lnk1_str )
            for lnk2 in [ int( lnk2_str ) for lnk2_str in lnk2_strs.split( ',' ) ]:
                self.connections[ lnk1 ].add( lnk2 )
                self.connections[ lnk2 ].add( lnk1 )
        self.edge_size = int( math.sqrt( len( self.connections.keys() ) ) )


def task1( data: Data ) -> int:
    wave = set( node for node in data.connections.keys() if len( data.connections[ node ] ) == 2 )
    depths = Counter(
            dict( [ (node, int( 0 ) if node in wave else 100_000) for node in data.connections.keys() ] )
    )
    while len( wave ) > 0:
        node = wave.pop()
        linked_depth = depths[ node ] + 1
        for linked in data.connections[ node ]:
            if depths[ linked ] > linked_depth:
                depths[ linked ] = linked_depth
                wave.add( linked )
    return depths.most_common( 1 )[ 0 ][ 0 ]


def task2( data: Data ) -> str:
    coords = make_coords( data )
    samples_bias = data.sample_points[ 1 ]
    biased_sample = [ data.sample_points[ node ] - samples_bias for node in (1, 2, 3) ]
    bias = coords[ 1 ]
    biased = [ coords[ node ] - bias for node in (1, 2, 3, data.target_node) ]
    result: Optional[ Coord2D ] = None
    for turn in range( 4 ):
        result = check_sample_match( biased, biased_sample )
        if result:
            break
        result = check_sample_match( [ pt.flip_x() for pt in biased ], biased_sample )
        if result:
            break
        result = check_sample_match( [ pt.flip_y() for pt in biased ], biased_sample )
        if result:
            break
        biased = [ pt.turn_right() for pt in biased ]
    result = (result or Coord2D( 0, 0 )) + samples_bias
    return f"{result.x},{result.y}"


def make_coords( data: Data ) -> dict[ int, Coord2D ]:
    result: dict[ int, Coord2D ] = dict()
    edge_node = first( node for node in data.connections.keys() if len( data.connections[ node ] ) == 2 )
    result[ edge_node ] = Coord2D( 0, 0 )
    scan_line = [ -1 for _ in range( data.edge_size ) ]
    scan_line[ 0 ] = edge_node
    for y in range( 1, data.edge_size ):
        edge_node = first(
                node for node in data.connections[ edge_node ]
                if node not in result and len( data.connections[ node ] ) <= 3
        )
        result[ edge_node ] = Coord2D( 0, y )
        scan_line[ y ] = edge_node
    for x in range( 1, data.edge_size ):
        for y in range( 0, data.edge_size ):
            edge_node = first( node for node in data.connections[ scan_line[ y ] ] if node not in result )
            result[ edge_node ] = Coord2D( x, y )
            scan_line[ y ] = edge_node
    return result


def check_sample_match( grid_points: list[ Coord2D ], sample_points: list[ Coord2D ] ) -> Optional[ Coord2D ]:
    return grid_points[ 3 ] \
        if grid_points[ 1 ] == sample_points[ 1 ] and grid_points[ 2 ] == sample_points[ 2 ] \
        else None


def first[ T ]( items: Iterable[ T ] ) -> T:
    return next( iter( items ) )


TEST_INPUT = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

TASK2_TEST_SAMPLE_POSITIONS = {
    1: Coord2D( 11, 20 ),
    2: Coord2D( 10, 22 ),
    3: Coord2D( 12, 20 ),
}


def main():
    test_data = Data( (TEST_INPUT.strip().split( '\n' ), TASK2_TEST_SAMPLE_POSITIONS, 7) )
    input_data = Data( (read_file( '../data/input/year26/day26_06.in' ), ADJUST_POSITIONS, 2026) )
    exec_task( None, task1, test_data, 6 )
    exec_task( None, task1, input_data, 1365 )
    exec_task( None, task2, test_data, "12,22" )
    exec_task( None, task2, input_data, "35,51" )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
