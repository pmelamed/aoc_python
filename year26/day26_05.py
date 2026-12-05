from typing import Callable

from helper import exec_task, print_ex, read_file


type Button = Callable[ [ str ], str ]


class Data:
    buttons: list[ Button ]

    def __init__( self, lines: list[ str ] ):
        self.buttons = [ parse_btn( btn_str ) for btn_str in (lines[ 0 ].split( " " )) ]


def task1( data: Data ) -> int:
    result_set = set()
    append_numbers( data, "0", 0, result_set, 3 )
    return sum( result_set )


def task2( data: Data ) -> int:
    result_set = { 0 }
    new_set = { "0" }
    while len( new_set ) > 0:
        value = new_set.pop()
        for btn in data.buttons:
            new_value = btn( value )
            if len( new_value ) <= 4 and int( new_value ) not in result_set:
                result_set.add( int( new_value ) )
                new_set.add( new_value )
    return sum( result_set )


def parse_btn( btn_str: str ) -> Button:
    if btn_str == "[oct]":
        return lambda disp: oct( int( disp ) )[ 2: ]
    if btn_str == "[bksp]":
        return lambda disp: "0" if len( disp ) == 1 else disp[ :-1 ]
    if btn_str[ 0:2 ] == "[*":
        return lambda disp: "0" if disp == "0" else str( int( disp ) * int( btn_str[ 2:-1 ] ) )
    if btn_str[ 0:2 ] == "[/":
        return lambda disp: "0" if disp == "0" else str( int( disp ) // int( btn_str[ 2:-1 ] ) )
    if "->" in btn_str:
        return lambda disp: disp.replace( *btn_str[ 1:-1 ].split( "->" ) )
    return lambda disp: btn_str[ 1:-1 ] if disp == "0" else disp + btn_str[ 1:-1 ]


def append_numbers( data: Data, result: str, pressed: int, reachable: set[ int ], max_pressed: int ):
    if pressed == max_pressed:
        reachable.add( int( result ) )
    else:
        for button in data.buttons:
            append_numbers( data, button( result ), pressed + 1, reachable, max_pressed )




def main():
    task_test = [ "[9] [*9] [/2] [1->9] [oct] [bksp]" ]
    input_data = read_file( '../data/input/year26/day26_05.in' )
    exec_task( Data, task1, task_test, 4268 )
    exec_task( Data, task1, input_data, 22743 )
    exec_task( Data, task2, task_test, 35332647 )
    exec_task( Data, task2, input_data, 42939414 )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
