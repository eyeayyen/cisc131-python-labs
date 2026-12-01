"""
CISC 131 Lab 12 - Ian Olson, Elise Pickens, and Henry Lee

Recursively pretty-prints a nested list with indentation.
"""
def main():
    listo = [1, "hi", [3.14, 42, 0.0], [[1, 2], [3, 4]], "last"]
    prettyPrint(listo, 0)
    print()

def prettyPrint(a_list, indent_level):
    print(' '*4*indent_level + '[')
    i = 1
    for item in a_list:
        if isinstance(item, list):
            prettyPrint(item, indent_level+1)
            if i != len(a_list):
                print(',')
            else:
                print()
        elif isinstance(item, str):
            if i != len(a_list):
                print(' '*4*(indent_level+1) + '"' + str(item) + '"' + ',')
            else:
                print(' '*4*(indent_level+1) + '"' + str(item) + '"')
        else:
            if i != len(a_list):
                print(' '*4*(indent_level+1) + str(item) + ',')
            else:
                print(' '*4*(indent_level+1) + str(item))
        i += 1
    print(' '*4*indent_level + ']', end='')
main()
