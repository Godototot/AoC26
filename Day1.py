import operator

input = []
with open('input_files/day1_input.txt', 'r') as input_file:
    for line in input_file.readlines():
        input.append(int(line))


count = {}
for number in input:
    if number not in count:
        count[number] = 1
    else:
        count[number] += 1
sorted_count = sorted(count.items(), key=operator.itemgetter(1), reverse=True)
print(sorted_count[0][0]*sorted_count[1][0]*sorted_count[2][0])
print(sorted_count[-1][0]*sorted_count[-2][0]*sorted_count[-3][0])