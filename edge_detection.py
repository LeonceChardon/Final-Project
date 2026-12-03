import numpy as np

def detect_edges(image):
    edges = sobel(image)
    return edges

def sobel(image):
    height = len(image)
    width = len(image[0])
    image = image.astype(np.int32)
    top_left = image[:-2, :-2]
    top = image[:-2, 1:-1]
    top_right = image[:-2, 2:]
    left = image[1:-1, :-2]
    right = image[1:-1, 2:]
    bottom_left = image[2:, :-2]
    bottom = image[2:, 1:-1]
    bottom_right = image[2:, 2:]
    gx = (-top_left + top_right
          - 2 * left + 2 * right
          - bottom_left + bottom_right)
    gy = (-top_left - 2 * top - top_right
          + bottom_left + 2 * bottom + bottom_right)
    edge = np.sqrt(gx**2 + gy**2)
    edge_image = np.zeros((height, width), dtype=np.uint8)
    edge_image[1:-1, 1:-1] = np.clip(edge, 0, 255).astype(np.uint8)
    return edge_image

def connect_edges(image):
    connected = image.copy()
    height = len(image)
    width = len(image[0])
    for row in range(height):
        for column in range(width):
            if image[row][column] > 150:
                if column + 2 < width:
                    if image[row][column + 2] > 150:
                        connected[row][column + 1] = 255
                if row + 2 < height:
                    if image[row + 2][column] > 150:
                        connected[row + 1][column] = 255

    return connected