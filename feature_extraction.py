
import numpy as np
import cv2

def extract_features(box, component):

    left = box[0]
    top = box[1]
    right = box[2]
    bottom = box[3]

    width = right - left + 1
    height = bottom - top + 1

    edge_pixels = len(component)

    boundary = np.zeros((height + 2, width + 2), dtype=np.uint8)

    for pixel in component:
        row = pixel[0] - top + 1
        column = pixel[1] - left + 1
        boundary[row][column] = 255

    flood = boundary.copy()

    for row in range(height + 2):
        if flood[row][0] == 0:
            cv2.floodFill(flood, None, (0, row), 128)
        if flood[row][width + 1] == 0:
            cv2.floodFill(flood, None, (width + 1, row), 128)

    for column in range(width + 2):
        if flood[0][column] == 0:
            cv2.floodFill(flood, None, (column, 0), 128)
        if flood[height + 1][column] == 0:
            cv2.floodFill(flood, None, (column, height + 1), 128)

    area = np.sum(flood == 0)

    if height > 0:
        aspect_ratio = width / height
    else:
        aspect_ratio = 0

    if width * height > 0:
        edge_density = edge_pixels / (width * height)
    else:
        edge_density = 0

    if edge_pixels > 0:
        circularity = (4 * np.pi * area) / (edge_pixels ** 2)
    else:
        circularity = 0

    features = {
        "width": width,
        "height": height,
        "edge_pixels": edge_pixels,
        "area": area,
        "aspect_ratio": aspect_ratio,
        "edge_density": edge_density,
        "circularity": circularity
    }

    return features
