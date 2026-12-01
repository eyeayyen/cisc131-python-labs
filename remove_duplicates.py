"""
CISC 131 Lab 7 - Ian Olson

Detects duplicates in a list and removes them, both by returning a new list
and by modifying the original list in place.
"""
def main():
    input_list = [5, 2, 3, 5, 5, 3]
    print(hasDuplicates(input_list))
    print(removeDuplicates(input_list))
    removeDuplicatesInPlace(input_list)
    print(input_list)

def hasDuplicates(input_list):
    for i in range(len(input_list)):
        for j in range(i+1, len(input_list)):
            if input_list[i] == input_list[j]:
                return True
    return False

def removeDuplicates(input_list):
    output = []
    for i in input_list:
        if i not in output:
            output.append(i)
    return output

def removeDuplicatesInPlace(input_list):
    if hasDuplicates(input_list):
        input_list[:] = removeDuplicates(input_list)

main()
