import os

combo_list = list(range(0,100))

index = 50

zero_count = 0

def process_index(index):
    while index > 99:
        index = index - 100
    while index < -99:
        index = index + 100

    return index


rotations_path = os.path.join(os.path.dirname(__file__), "rotations.txt")
with open(rotations_path, "r") as rotations:
    for turn in rotations:
        try:
            turn_amount = int(turn[1:])
        except:
            turn_amount = 0
        if turn[0] == "R":
            index += turn_amount
        elif turn[0] == "L":
            index -= turn_amount

        index = process_index(index)
        
        if combo_list[index] == 0:
            zero_count += 1

    print(zero_count)




