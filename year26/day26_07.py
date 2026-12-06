from helper import exec_task, print_ex, read_file


class Data:

    def __init__( self, lines: list[ str ] ):
        pass


def task1( data: Data ) -> int:
    return 0


def task2( data: Data ) -> int:
    return 0


def main():
    # test_data = read_file( '../data/samples/year26/day26_01.sample' )
    input_data = read_file( '../data/input/year26/day26_07.in' )
    # exec_task( Data, task1, test_data, None )
    exec_task( Data, task1, input_data, None )
    # exec_task( Data, task2, test_data, None )
    exec_task( Data, task2, input_data, None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
