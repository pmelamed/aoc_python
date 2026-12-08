import re
from collections import deque
from typing import Callable

from geom2d import Coord2D
from helper import exec_task, print_ex, read_file


REGEXP_AT = re.compile( r"([A-Z]+) is at ([0-9]+),([0-9]+)" )
OP_AT = lambda ctx, args: Coord2D( int( args[ 0 ] ), int( args[ 1 ] ) )

REGEXP_FROM = re.compile( r"([A-Z]+) is ([0-9-+]+),([0-9-+]+) from ([A-Z]+)" )
OP_FROM = lambda actual_coords, args: \
    (lambda origin: Coord2D( origin.x + int( args[ 0 ] ), origin.y + int( args[ 1 ] ) )) \
        ( actual_coords[ args[ 2 ] ] )

REGEXP_BETWEEN = re.compile( r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)" )
OP_BETWEEN = lambda actual_coords, args: \
    (lambda orig1, orig2: Coord2D( (orig1.x + orig2.x) // 2, (orig1.y + orig2.y) // 2 )) \
        ( actual_coords[ args[ 0 ] ], actual_coords[ args[ 1 ] ] )


class Pointer:
    node: str
    needs: list[ str ]
    args: list[ str ]
    op: Callable[ [ dict[str, Coord2D], list[str] ], Coord2D ]

    def __init__(self, presentation: str):
        match = REGEXP_AT.match( presentation )
        if match:
            self.node = match.group( 1 )
            self.needs = []
            self.args = [match.group( 2 ), match.group( 3 )]
            self.op = OP_AT
            return
        match = REGEXP_FROM.match( presentation )
        if match:
            self.node = match.group( 1 )
            self.needs = [match.group( 4 )]
            self.args = [match.group( 2 ), match.group( 3 ), match.group( 4 )]
            self.op = OP_FROM
            return
        match = REGEXP_BETWEEN.match( presentation )
        if match:
            self.node = match.group( 1 )
            self.needs = [match.group( 2 ), match.group( 3 )]
            self.args = [match.group( 2 ), match.group( 3 )]
            self.op = OP_BETWEEN
            return
        assert False

class Data:
    pointers: dict[  str, Pointer ]
    def __init__( self, lines: list[ str ] ):
        self.pointers = dict((ptr.node, ptr) for ptr in (Pointer(line) for line in lines))


def task1( data: Data ) -> str:
    return locate_node( data, "SHOVEL" )


def task2( data: Data ) -> str:
    return locate_node( data, "X" )


def locate_node( data: Data, target_node: str ) -> str:
    queue = deque()
    coords: dict[ str, Coord2D ] = { }
    queue.append( data.pointers[ target_node ] )
    while len( queue ) > 0:
        ptr = queue.pop()
        unsatisfied = [ node for node in ptr.needs if node not in coords ]
        if len( unsatisfied ):
            queue.append( ptr )
            queue.extend( data.pointers[ node ] for node in unsatisfied )
        else:
            coords[ ptr.node ] = ptr.op( coords, ptr.args )
    result = coords.get( target_node ) or Coord2D( 0, 0 )
    return f"{result.x},{result.y}"


def main():
    test_data = read_file( '../data/samples/year26/day26_07.sample' )
    input_data = read_file( '../data/input/year26/day26_07.in' )
    exec_task( Data, task1, test_data, "10185,13797" )
    exec_task( Data, task1, input_data, "14770,18422" )
    # exec_task( Data, task2, test_data, None )
    # exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
