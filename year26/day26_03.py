from typing import Callable, Iterable

from geom2d import Coord2D, Field2D
from helper import exec_task, print_ex, read_file


SAMPLES1 = [
    (
        2,
        """
#..#
.##.
.##.
#..#
        """
    ),
    (
        2,
        """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
        """
    ),
    (
        2,
        """
.##..
.##.#
.....
#.##.
..##.
        """
    ),
    (
        5,
        """
#.#.#
.....
#.#.#
.....
#.#.#
        """
    ),
    (
        30,
        """
#####
#####
#####
#####
#####
        """
    ),
]

SAMPLES2 = [
    (
        6,
        """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
        """
    ),
    (
        6,
        """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
        """
    ),
    (
        5,
        """
#.###
.##.#
##.##
.#.#.
.##.#
        """
    ),
    (
        196,
        """
#######
#######
#######
#######
#######
#######
#######
        """
    ),
]


class Data:
    forrest: Field2D[ int ]

    def __init__( self, lines: list[ str ] ):
        self.forrest = Field2D.from_obstacle_plain( lines )


def task1( data: Data ) -> int:
    return task( data, lambda _edge_size: [0] )


def task2( data: Data ) -> int:
    return task( data, lambda edge_size: range( edge_size ) )


def task( data: Data, rotate_range: Callable[ [ int ], Iterable[ int ] ] ):
    result = 0
    for edge_size in range( 1, min( data.forrest.width, data.forrest.height ) ):
        for rotate in rotate_range( edge_size ):
            dx = edge_size - rotate
            dy = rotate
            for x in range( dy, data.forrest.width - dx ):
                for y in range( 0, data.forrest.height - edge_size ):
                    pt = Coord2D( x, y )
                    if data.forrest[ pt ] and check_square( data, pt, edge_size, rotate ):
                        result += 1
    return result


def check_square( data: Data, pt: Coord2D, edge_size: int, rotate: int = 0 ) -> bool:
    return all(
            corner in data.forrest and data.forrest[ corner ]
            for corner in square_corners( pt, edge_size, rotate )
    )


def square_corners( pt: Coord2D, edge_size: int, rotate: int = 0 ) -> list[ Coord2D ]:
    dx = edge_size - rotate
    dy = rotate
    return [
        Coord2D( pt.x + dx, pt.y + dy ),
        Coord2D( pt.x + dx - dy, pt.y + dy + dx ),
        Coord2D( pt.x - dy, pt.y + dx )
    ]


def main():
    for result, sample in SAMPLES1:
        exec_task( Data, task1, sample.split( "\n" )[ 1:-1 ], result )
    exec_task( Data, task1, read_file( '../data/input/year26/day26_03.in' ), 366 )
    for result, sample in SAMPLES2:
        exec_task( Data, task2, sample.split( "\n" )[ 1:-1 ], result )
    exec_task( Data, task2, read_file( '../data/input/year26/day26_03.in' ), 1696 )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
