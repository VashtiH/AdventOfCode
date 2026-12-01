from utility import file_as_grid, search_grid_count, print_grid

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day4_test.txt'
else:
    file_name = 'input\\day4.txt'

# Sets removed rolls of paper to the default value once they are no longer needed
def reduce_grid(grid):
    # Loops through the grid
    for y_index, y in enumerate(grid):
        for x_index, x in enumerate(y):
            # Checks if a roll of paper is marked as removed
            if x == 'X':
                # Sets the grid index to the default value
                grid[y_index][x_index] = '.'

# Finds how many removable rolls of paper there are
def removable_count(grid):
    # Starts with zero rolls of paper removed
    count = 0
    # Loops through the grid
    for y_index, y in enumerate(grid):
        for x_index, x in enumerate(y):
            # If the current value is a roll of paper that has any other rolls of paper (existing or removed) in the vicinity
            if x == '@' and (search_grid_count(grid, x_index, y_index, '@') + search_grid_count(grid, x_index, y_index,
                                                                                                'X')) < 4:
                # Increments the count of rolls removed
                count += 1
                # Sets the roll to be marked as removed
                grid[y_index][x_index] = 'X'
    # Actually removes the removed rolls of paper from the grid
    reduce_grid(grid)
    return count


# Read the file into the list of strings
grid_of_strings = file_as_grid(file_name)

# Part 1 count (gets the first pass of removing rolls of paper)
count1 = removable_count(grid_of_strings)
# Part 2 count (includes the first count)
count2 = count1

# Part 2: Initializes the current removable rolls by getting the next count
current_count = removable_count(grid_of_strings)

# Part 2: While any removable rolls are found, loop through and remove rolls of paper
while current_count > 0:
    # Part 2: Add the number of removable rolls to Part 2's count
    count2 += current_count
    # Part 2: Gets the next count of removable rolls of paper
    current_count = removable_count(grid_of_strings)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))
