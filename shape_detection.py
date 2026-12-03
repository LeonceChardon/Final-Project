def find_bounding_box(image):
    height = len(image)
    width = len(image[0])
    left = width
    right = 0
    top = height
    bottom = 0
    found_edge = False
    for row in range(5, height - 5):
        for column in range(5, width - 5):
            if image[row][column] > 150:
                found_edge = True
                if column < left:
                    left = column
                if column > right:
                    right = column
                if row < top:
                    top = row
                if row > bottom:
                    bottom = row
    if found_edge == False:
        return None
    return left, top, right, bottom

def component_bounding_box(component):
    left = component[0][1]
    right = component[0][1]
    top = component[0][0]
    bottom = component[0][0]
    for pixel in component:
        row = pixel[0]
        column = pixel[1]
        if column < left:
            left = column
        if column > right:
            right = column
        if row < top:
            top = row
        if row > bottom:
            bottom = row
    return left, top, right, bottom