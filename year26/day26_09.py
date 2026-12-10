from __future__ import annotations

from collections import defaultdict

from geom2d import Coord2D, Field2D
from helper import (
    CROSS_DIRS,
    CROSS_DIRS_IDX_DOWN,
    CROSS_DIRS_IDX_LEFT,
    CROSS_DIRS_IDX_RIGHT,
    CROSS_DIRS_IDX_UP,
    CROSS_DIRS_OPPOSITE,
    exec_task,
    print_ex,
    read_file
)


CONNECTION_X = 0
CONNECTION_1 = 1
CONNECTION_0 = 2


def hash_links( links: list[ int ] ) -> int:
    return links[ 0 ] | (links[ 1 ] << 2) | (links[ 2 ] << 4) | (links[ 3 ] << 8)


class CellData:
    connections: list[ int ]
    # Sigle time updated cache value to speed up initial queue fill
    fully_defined: bool

    def __init__( self, connects: list[ int ] ) -> None:
        self.connections = connects.copy()
        self.fully_defined = all( c != CONNECTION_X for c in connects )

    def __repr__( self ) -> str:
        return chr( LINKS_TO_CODE[ hash_links( self.connections ) ] ) if self.fully_defined else "."

    def is_defined( self, direction: int ) -> bool:
        return self.connections[ direction ] != CONNECTION_X

    def connect( self, direction: int, value: int ) -> bool:
        if self.connections[ direction ] == value: return False
        self.connections[ direction ] = value
        return True

    def detailed_repr( self ) -> str:
        return str(
            "".join(
                [ s if c == CONNECTION_1 else "x" if c == CONNECTION_0 else "?"
                  for c, s in zip( self.connections, "^>v<" ) ]
            )
        )


class RedefinedLink:
    coord: Coord2D
    direction: int
    value: int

    def __init__( self, coord: Coord2D, direction: int, value: int ) -> None:
        self.coord = coord
        self.direction = direction
        self.value = value

    @classmethod
    def from_peer( cls, coord: Coord2D, direction: int, value: int ) -> RedefinedLink:
        opposite_dir = CROSS_DIRS_OPPOSITE[ direction ]
        return RedefinedLink( coord + Coord2D.from_tuple( CROSS_DIRS[ direction ] ), opposite_dir, value )


CODE_TO_LINKS = {
    ord( "F" ): [ CONNECTION_0, CONNECTION_1, CONNECTION_1, CONNECTION_0 ],
    ord( "7" ): [ CONNECTION_0, CONNECTION_0, CONNECTION_1, CONNECTION_1 ],
    ord( "L" ): [ CONNECTION_1, CONNECTION_1, CONNECTION_0, CONNECTION_0 ],
    ord( "J" ): [ CONNECTION_1, CONNECTION_0, CONNECTION_0, CONNECTION_1 ],
    ord( "|" ): [ CONNECTION_1, CONNECTION_0, CONNECTION_1, CONNECTION_0 ],
    ord( "-" ): [ CONNECTION_0, CONNECTION_1, CONNECTION_0, CONNECTION_1 ],
    ord( "#" ): [ CONNECTION_0, CONNECTION_0, CONNECTION_0, CONNECTION_0 ],
    ord( "." ): [ CONNECTION_X, CONNECTION_X, CONNECTION_X, CONNECTION_X ]
}

LINKS_TO_CODE = dict( (hash_links( links_pattern ), code) for code, links_pattern in CODE_TO_LINKS.items() )

LINKS_TO_COST = {
    hash_links( [ CONNECTION_0, CONNECTION_1, CONNECTION_1, CONNECTION_0 ] ): 5,  # F
    hash_links( [ CONNECTION_0, CONNECTION_0, CONNECTION_1, CONNECTION_1 ] ): 7,  # 7
    hash_links( [ CONNECTION_1, CONNECTION_1, CONNECTION_0, CONNECTION_0 ] ): 11,  # L
    hash_links( [ CONNECTION_1, CONNECTION_0, CONNECTION_0, CONNECTION_1 ] ): 13,  # J
    hash_links( [ CONNECTION_1, CONNECTION_0, CONNECTION_1, CONNECTION_0 ] ): 2,  # |
    hash_links( [ CONNECTION_0, CONNECTION_1, CONNECTION_0, CONNECTION_1 ] ): 3  # -
}


class Data:
    pcb: Field2D[ CellData ]

    def __init__( self, lines: list[ str ] ):
        self.pcb = Field2D.from_input( lines, cell_t = lambda ch: CellData( CODE_TO_LINKS[ ch ] ) )


def task1( data: Data ) -> int:
    pcb = guess_pcb( data )
    return sum( cell_cost( pcb, coord ) for coord in pcb.coords_range() )


def task2( data: Data ) -> int:
    return 0


def guess_pcb( data: Data ) -> Field2D[ CellData ]:
    pcb = Field2D.from_generate( data.pcb.width, data.pcb.height, lambda coord: data.pcb[ coord ] )
    updated_queue: dict[ Coord2D, list[ RedefinedLink ] ] = defaultdict( list )
    for x in range( data.pcb.width ):
        check_append_redefined_queue(
            pcb,
            RedefinedLink( Coord2D( x, 0 ), CROSS_DIRS_IDX_UP, CONNECTION_0 ),
            updated_queue
        )
        check_append_redefined_queue(
            pcb,
            RedefinedLink( Coord2D( x, data.pcb.height - 1 ), CROSS_DIRS_IDX_DOWN, CONNECTION_0 ),
            updated_queue
        )
    for y in range( data.pcb.height ):
        check_append_redefined_queue(
            pcb,
            RedefinedLink( Coord2D( 0, y ), CROSS_DIRS_IDX_LEFT, CONNECTION_0 ),
            updated_queue
        )
        check_append_redefined_queue(
            pcb,
            RedefinedLink( Coord2D( data.pcb.width - 1, y ), CROSS_DIRS_IDX_RIGHT, CONNECTION_0 ),
            updated_queue
        )
    for x, y, cell in pcb.filter( lambda _x, _y, c: c.fully_defined ):
        for direction in range( 0, 4 ):
            check_append_redefined_queue(
                pcb,
                RedefinedLink.from_peer( Coord2D( x, y ), direction, cell.connections[ direction ] ),
                updated_queue
            )
    while updated_queue:
        updated_cells = [ (coord, links) for coord, links in updated_queue.items() ]
        updated_queue.clear()
        for coord, links in updated_cells:
            cell = pcb[ coord ]
            if cell.fully_defined: continue
            for link in links:
                assert cell.connections[ link.direction ] in { CONNECTION_X, link.value }
                if cell.connections[ link.direction ] is CONNECTION_X:
                    cell.connections[ link.direction ] = link.value
            # Try to define the cell
            counts: tuple[ list[ int ], list[ int ], list[ int ] ] = ([ ], [ ], [ ])
            for idx, connection in enumerate( cell.connections ):
                counts[ connection ].append( idx )
            match (len( counts[ 0 ] ), len( counts[ 1 ] ), len( counts[ 2 ] )):  # [X, 1, 0]
                case [ 0, 2, 2 ]:
                    cell.fully_defined = True
                case [ 2, 0, 2 ]:
                    cell.connections[ counts[ 0 ][ 0 ] ] = CONNECTION_1
                    cell.connections[ counts[ 0 ][ 1 ] ] = CONNECTION_1
                    cell.fully_defined = True
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 0 ], CONNECTION_1 ),
                        updated_queue
                    )
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 1 ], CONNECTION_1 ),
                        updated_queue
                    )
                case [ 1, 1, 2 ]:
                    cell.connections[ counts[ 0 ][ 0 ] ] = CONNECTION_1
                    cell.fully_defined = True
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 0 ], CONNECTION_1 ),
                        updated_queue
                    )
                case [ 2, 2, 0 ]:
                    cell.connections[ counts[ 0 ][ 0 ] ] = CONNECTION_0
                    cell.connections[ counts[ 0 ][ 1 ] ] = CONNECTION_0
                    cell.fully_defined = True
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 0 ], CONNECTION_0 ),
                        updated_queue
                    )
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 1 ], CONNECTION_0 ),
                        updated_queue
                    )
                case [ 1, 2, 1 ]:
                    cell.connections[ counts[ 0 ][ 0 ] ] = CONNECTION_0
                    cell.fully_defined = True
                    check_append_redefined_queue(
                        pcb,
                        RedefinedLink.from_peer( coord, counts[ 0 ][ 0 ], CONNECTION_0 ),
                        updated_queue
                    )
    return pcb


def check_append_redefined_queue(
    pcb: Field2D[ CellData ],
    link: RedefinedLink,
    queue: dict[ Coord2D, list[ RedefinedLink ] ]
) -> None:
    if is_link_applicable( pcb, link ):
        queue[ link.coord ].append( link )


def is_link_applicable( pcb: Field2D[ CellData ], link: RedefinedLink ) -> bool:
    if link.coord in pcb:
        target = pcb[ link.coord ]
        if target.connections[ link.direction ] is CONNECTION_X:
            return True
        if target.connections[ link.direction ] != link.value:
            raise AssertionError( f"{link.coord}({target.detailed_repr()}={target})/{link.direction} != {link.value}" )
    return False


def cell_cost( pcb: Field2D[ CellData ], coord: Coord2D ) -> int:
    links_hash = hash_links( pcb[ coord ].connections )
    return (1 + coord.y + 1000 * coord.x) * LINKS_TO_COST[ links_hash ] if links_hash in LINKS_TO_COST else 0


def main():
    test1_data = read_file( '../data/samples/year26/day26_09_1.sample' )
    test2_data = read_file( '../data/samples/year26/day26_09_2.sample' )
    input_data = read_file( '../data/input/year26/day26_09.in' )
    exec_task( Data, task1, test1_data, 290521 )
    exec_task( Data, task1, test2_data, 1853455 )
    exec_task( Data, task1, input_data, 8068587192 )
    # exec_task( Data, task2, test_data, None )
    exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
