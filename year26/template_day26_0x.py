from helper import exec_task, print_ex, read_file


class Data:

    def __init__( self, lines: list[ str ] ):
        pass

def task1( data: Data ) -> int:
    return 0


def task2( data: Data ) -> int:
    return 0


def main():
    # exec_task( Data, task1, read_file( '../data/samples/year26/day26_01.sample' ), None )
    exec_task( Data, task1, read_file( '../data/input/year26/day26_01.in' ), None )
    # exec_task( Data, task2, read_file( '../data/samples/year26/day26_01.sample' ), None )
    exec_task( Data, task2, read_file( '../data/input/year26/day26_01.in' ), None )


if __name__ == '__main__':
    try:
        main()
    except Exception as ex:
        print_ex( ex )
