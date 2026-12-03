def find_components(image):
    height = len(image)
    width = len(image[0])
    visited = []
    for row in range(height):
        visited.append([False] * width)
    components = []
    for row in range(height):
        for column in range(width):
            if image[row][column] > 150 and visited[row][column] == False:
                component = []
                stack = [(row, column)]
                visited[row][column] = True

                while len(stack) > 0:
                    current = stack.pop()
                    current_row = current[0]
                    current_column = current[1]
                    component.append(current)
                    neighbours = [
                        (current_row - 1, current_column),
                        (current_row + 1, current_column),
                        (current_row, current_column - 1),
                        (current_row, current_column + 1),
                        (current_row - 1, current_column - 1),
                        (current_row - 1, current_column + 1),
                        (current_row + 1, current_column - 1),
                        (current_row + 1, current_column + 1)
                    ]
                    for neighbour in neighbours:
                        neighbour_row = neighbour[0]
                        neighbour_column = neighbour[1]
                        if (0 <= neighbour_row < height and
                            0 <= neighbour_column < width):
                            if (image[neighbour_row][neighbour_column] > 150 and
                                visited[neighbour_row][neighbour_column] == False):
                                visited[neighbour_row][neighbour_column] = True
                                stack.append(neighbour)
                components.append(component)
    return components