

def transform_grid(raw_grid):
    grid = []
    for line in raw_grid:
        grid.append([True if point=='#' else False for point in line if point != '\n'])
    return grid

def count_straight_squares(forrest):
    number_of_squares = 0
    for y, line in enumerate(forrest[:-1]):
        for x, point in enumerate(line[:-1]):
            if point:
                for x2 in range(x+1, len(line)):
                    if line[x2]:
                        size = x2-x
                        if y+size<len(forrest):
                            if forrest[y+size][x] and forrest[y+size][x2]:
                                number_of_squares += 1
    return number_of_squares

def count_rotated_squares(forrest):
    number_of_squares = 0
    for y, line in enumerate(forrest[:-1]):
        for x, point in enumerate(line[:-1]):
            if point:
                for y2 in range(y+1, y+1+x):
                    if y2>=len(forrest):
                        break
                    for x2 in range(x+1, len(forrest[y2])):
                        if forrest[y2][x2]:
                            dif_x = x2-x
                            dif_y = y2-y
                            if y2+dif_x<len(forrest):
                                if forrest[y+dif_x][x-dif_y] and forrest[y2+dif_x][x2-dif_y]:
                                    number_of_squares+=1
    return number_of_squares



raw_grid = open('input_files/day3_input.txt', 'r').readlines()
print(count_straight_squares(transform_grid(raw_grid)))
print(count_straight_squares(transform_grid(raw_grid))+count_rotated_squares(transform_grid(raw_grid)))