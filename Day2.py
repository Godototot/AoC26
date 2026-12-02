from itertools import count

COLOR_TO_INT_DICT = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

def transform_instructions(raw_instructions):
    return [COLOR_TO_INT_DICT[raw_instruction] for raw_instruction in raw_instructions]
def day2_part1(instructions):
    return get_distance(instructions)

def get_distance(instructions):
    current_position = 0
    total_path = 0

    for ins in instructions:
        distance = (ins-current_position)%6
        if distance == 0:
            distance = 6
        total_path += distance
        current_position = ins

    return total_path

def day2_part2(instructions):
    occurence_count = {
        'r': instructions.count('r'),
        'o': instructions.count('o'),
        'y': instructions.count('y'),
        'g': instructions.count('g'),
        'b': instructions.count('b'),
        'v': instructions.count('v')
    }

    current_color = 'r'
    total_path = 0
    if occurence_count['r']>0:
        total_path += 6*occurence_count['r']
    for color in 'vbgyo':
        if occurence_count[color]>0:
            total_path += (COLOR_TO_INT_DICT[color]-COLOR_TO_INT_DICT[current_color])%6
            total_path += 6*(occurence_count[color]-1)
            current_color = color

    return total_path




raw_instructions = open('input_files/day2_input.txt', 'r').readlines()[0]

print("Part 1: ", day2_part1(transform_instructions(raw_instructions)))
print("Part 2: ", day2_part2(raw_instructions))