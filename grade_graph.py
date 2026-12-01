"""
CISC 131 Lab 7 - Ian Olson

Converts scores to letter grades and prints a text histogram of the grades.
"""
def main():
    input_list = [75, 82, 85, 92, 84]
    print(countScoresInRange(input_list, 80, 90))
    print(scoresToGrades(input_list))
    printGradeGraph(input_list)

def countScoresInRange(input_list, minny, maxi):
    scores_in_range = 0
    for i in range(len(input_list)):
        if input_list[i] >= minny and input_list[i] < maxi:
            scores_in_range = scores_in_range + 1
    return scores_in_range

def scoresToGrades(input_list):
    output_list = []
    for i in range(len(input_list)):
        if input_list[i] < 60:
            output_list.append('F')
        elif input_list[i] < 70:
            output_list.append("D")
        elif input_list[i] < 80:
            output_list.append("C")
        elif input_list[i] < 90:
            output_list.append("B")
        else:
            output_list.append("A")
    return output_list

def printLine(num, symbol):
    for _numba in range(num):
        print(f'{symbol}', end='')
    print("")

def printGradeGraph(input_list):
    failure = countScoresInRange(input_list, 0, 60)
    desolation = countScoresInRange(input_list, 60, 70)
    cerramorphosis = countScoresInRange(input_list, 70, 80)
    baffonery = countScoresInRange(input_list, 80, 90)
    apocolyptic = countScoresInRange(input_list, 90, 150)

    print('A: ', end='')
    printLine(apocolyptic, '*')
    print('B: ', end='')
    printLine(baffonery, '*')
    print('C: ', end='')
    printLine(cerramorphosis, '*')
    print('D: ', end='')
    printLine(desolation, '*')
    print('F: ', end='')
    printLine(failure, '*')

main()
