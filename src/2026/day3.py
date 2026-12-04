from utility import file_as_grid

# Set this to toggle between test input and puzzle input
test = False

if test:
    file_name = 'input\\day3_test.txt'
else:
    file_name = 'input\\day3.txt'


# Part 1 count
count1 = 0
# Part 2 count
count2 = 0

# Turns the grid into a set of coordinates for each '#' value
def get_coordinates(grid):
    # Initialize coordinate list
    coordinates = []
    # Loop through each value in the grid
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            # If the value is a '#', add it to the coordinate list
            if grid[y][x] == '#':
                coordinates.append((x, y))
    # Return the coordinate list
    return coordinates

# Finds squares based on a given x, y position
def count_squares1(coordinates, x, y):
    # Initialize a list of possible coordinates along the X and Y axes that might be squares
    x_coordinates = []
    y_coordinates = []
    # Initialize the square count
    count = 0

    # For each point...
    for point in coordinates:
        # If a point is the same as the given x, y position, skip it
        if point[0] == x and point[1] == y:
            continue
        # If a point is on the same X axis but at a different Y point, store it
        if point[0] == x and point[1] > y:
            y_coordinates.append(point)
        # If a point is on the same Y axis but at a different X point, store it
        if point[1] == y and point[0] > x:
            x_coordinates.append(point)

    # For every stored X point and Y point
    for x_point in x_coordinates:
        for y_point in y_coordinates:
            # If the X point distance from the given X position is the same as the Y point distance from the given Y,
            # and there's an existing coordinate at the expected position for the fourth point, it's a square
            if (y_point[1] - y) == (x_point[0] - x) and any((x, y) != point and (x_point[0], y_point[1]) == point for point in coordinates):
                count += 1
    # Return the number of squares found
    return count

# Calculate the squared distance between two points
def dist_sq(p1, p2):
    # Return (difference in X) squared + (difference in Y) squared
    return (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2

# Finds the squares based on a given x, y position (can be askew)
def count_squares2(coordinates, x, y, checked_squares):
    # Initialize the square count
    count = 0

    # For each potential point in the coordinate list...
    for point2 in coordinates:
        # Point 1 is stored as the given x, y for clarity
        point1 = (x, y)
        # If the given x, y is the same as the current point, or the current point's x value is less than the given, continue
        if point1 == point2 or point2[0] < x or point2[1] > y:
            continue

        # Calculate the third point's position using X2 - (Y2 - Y1), Y2 + (X2 - X)
        point3 = (point2[0] - point2[1] + y, point2[1] + point2[0] - x)
        # Calculate the fourth point's position using X1 - (Y2 - Y1), Y1 + (X2 - X1)
        point4 = (x - point2[1] + y, y + point2[0] - x)

        # A square is the set of the four calculated points (set eliminates duplicate points)
        square = {point1, point2, point3, point4}

        # If the square has 4 distinct corners, both calculated points are valid coordinates, and the square isn't
        # in the previously checked squares...
        if (len(square) == 4 and point3 in coordinates and
                point4 in coordinates and not any(square == l for l in checked_squares)):
            # Add the square to the checked square list
            checked_squares.append(square)
            # Increment the square count
            count += 1
    # Return the square count
    return count

# Get the file as a grid
grid = file_as_grid(file_name)

# Get all points as coordinates (x, y tuples)
coordinate_list = get_coordinates(grid)

# Initialize the list of checked squares
squares = []

# Loop through all coordinates
for coordinate in coordinate_list:
    # Find the number of non-askew squares
    count1 += count_squares1(coordinate_list, coordinate[0], coordinate[1])
    # Find the number of squares including askew squares
    count2 += count_squares2(coordinate_list, coordinate[0], coordinate[1], squares)

print('Part 1 answer: ' + str(count1))
print('Part 2 answer: ' + str(count2))