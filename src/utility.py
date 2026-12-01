### File Functions ###

# Takes a (string) path to a file and returns a list containing the lines in the file
def file_as_list(file_path):
    try:
        with open(file_path, 'r') as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Takes a (string) path to a file and returns a grid containing the lines in the file
def file_as_grid(file_path):
    try:
        with open(file_path, 'r') as file:
            return [list(line.strip()) for line in file.readlines()]
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Takes a (string) path to a file and returns a grid containing the lines in the file with whitespaces left in
def file_as_grid_with_whitespace(file_path):
    try:
        with open(file_path, 'r') as file:
            return [list(line.replace('\n', ' ').replace('\r', ' ')) for line in file.readlines()]
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


# Takes a (string) path to a file and returns the contents as a single line without newlines
def file_as_line_without_newlines(file_path):
    try:
        with open(file_path, 'r') as file:
            return file.read().replace('\n', '').replace('\r', '')
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


### String Parsing Functions ###

# Splits a string into chunks of n length and returns them as a list
def split_string_by_length(text, n):
    return [text[i:i + n] for i in range(0, len(text), n)]


# Gets largest single-digit integer in string of numbers and its index within the string + 1
def get_largest_int_in_string(text, start, end):
    ind = 0
    largest = 0
    for i, char in enumerate(text[start:end]):
        if int(char) > largest:
            ind, largest = i + start + 1, int(char)
    return ind, largest


### Grid Parsing Functions ###

# Checks if a grid contains a value in an adjacent tile
def search_grid_for_any(grid, pos_x, pos_y, search_val):
    for y in range(-1, 2):
        for x in range(-1, 2):
            if (y == 0 and x == 0) or pos_y + y < 0 or pos_x + x < 0 or pos_y + y >= len(
                    grid) or pos_x + x >= len(grid[pos_y + y]):
                continue
            if grid[y][x] == search_val:
                return [pos_x, pos_y]
    return None

# Checks for the total number of adjacent grid tiles containing a value
def search_grid_count(grid, pos_x, pos_y, search_val):
    count = 0
    for y in range(-1, 2):
        for x in range(-1, 2):
            if (y == 0 and x == 0) or pos_y + y < 0 or pos_x + x < 0 or pos_y + y >= len(
                    grid) or pos_x + x >= len(grid[pos_y + y]):
                continue
            if grid[y + pos_y][x + pos_x] == search_val:
                count += 1
    return count

def do_grid_stuff(grid, stuff_to_do):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            stuff_to_do(grid, x, y)

def print_grid(grid):
    print('\n'.join(' '.join(str(x) for x in row) for row in grid))


### Math Functions ###

# Takes a list of tuples that define ranges and merges them
def merge_overlapping_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for interval in intervals:
        if not merged or interval[0] > merged[-1][1]:
            merged.append(interval)
        else:
            merged[-1][1] = max(merged[-1][1], interval[1])
    return merged

# Takes a list of tuples and checks if a value is within any of them
def is_value_in_ranges(value, list_of_ranges):
    return any(value in r for r in [range(start, end + 1) for start,end in list_of_ranges])
