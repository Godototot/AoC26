import time

def get_total_number_of_instructions(all_barcodes):
    total_number_of_instructions = 0
    for barcode in all_barcodes:
        total_number_of_instructions += get_number_of_instructions(barcode)
    return total_number_of_instructions

def get_number_of_instructions(barcode):
    number_of_instructions = 1
    for pos, color in enumerate(barcode):
        if color!='?':
            works=False
            while not works:
                for i, color_check in enumerate(barcode):
                    works=True
                    if (i-pos)%number_of_instructions == 0:
                        if color_check!=color and color_check !='?':
                            number_of_instructions+= 1
                            works=False
                            break
    return number_of_instructions

input_part_1 = [line.replace('\n', '') for line in open('input_files/day4_input.txt').readlines()]
input_part_2 = ''.join(input_part_1)

print(get_total_number_of_instructions(input_part_1))
start_time = time.time()
print(get_number_of_instructions(input_part_2))
end_time = time.time()
print("It took", end_time-start_time, 'seconds') #I'm pretty sure this time could be highly improved with a better algorithm