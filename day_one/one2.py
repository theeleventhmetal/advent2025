import os

combo_list = list(range(0,100))

test_rotations = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]

index = 50

zero_count = 0

def process_index(start_index,index):
    crosses_zero = 0
    if index > 99:
        if start_index == 0:
            crosses_zero -= 1
        while index > 99:
            index = index - 100
        if index != 0:
            crosses_zero += 1

    elif index < 0:
        if start_index == 0:
            crosses_zero -= 1
        while index < 0:
            index = index + 100
        if index != 0:
            crosses_zero += 1

    return index, crosses_zero


rotations_path = os.path.join(os.path.dirname(__file__), "rotations.txt")
with open(rotations_path, "r") as rotations:
    for turn in rotations:
        old_zero = zero_count
        zero_incremented = False
        start_index = index
        crosses_zero = 0
        turn_amount = int(turn[1:])

        if turn[0] == "R":
            index += turn_amount
        elif turn[0] == "L":
            index -= turn_amount

        index, crosses_zero = process_index(start_index, index) 
        
        if combo_list[index] == 0:
            zero_count += 1

        zero_count += crosses_zero

        if zero_count - old_zero > 0:
            zero_incremented = True


        print(f"the dial is rotated {turn} to point at {index}")
        if crosses_zero != 0:
            print(f"during this rotation, it points to 0 {crosses_zero} times")
        if zero_incremented:
            print(f"zero count: {zero_count}")
        print("\n")
        


    print(zero_count)




