"""
CISC 131 Lab 8 - Ian Olson and Rich Makor

Scores hands in the card game Golf and finds the winning player(s).
"""
def main():
    print(scoreGolfHand("A33R4Q"))
    input_list = ["A33R4Q", "A22R4Q", "A22R4Q"]
    print(findGolfWinner(input_list))

def cardToNum(letter):
    if letter == 'A':
        return 1
    elif letter == "R":
        return -5
    elif letter == "Q" or letter == "J":
        return 10
    elif letter == "K":
        return 0
    else:
        return int(letter)


def scoreGolfHand(input_str):
    tot = 0
    for i in range(len(input_str)):
        x = cardToNum(input_str[i])
        tot = tot + x
    return tot

def findGolfWinner(players_cards):
    scores = []
    for i in range(len(players_cards)):
        scores.append(scoreGolfHand(players_cards[i]))
    winners = []
    x = min(scores)
    for j in range(len(scores)):
        if scores[j] == x:
            winners.append(j)
    return winners

main()
