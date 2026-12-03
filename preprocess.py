import numpy as np
import cv2
import time
from edge_detection import detect_edges
from shape_detection import component_bounding_box
from connected_components import find_components
from feature_extraction import extract_features
from classifier import classifier
from edge_detection import detect_edges, connect_edges


def process(image):
    start = time.perf_counter()
    gray = grayscale(image)
    blurred = blur(gray)
    edges = detect_edges(blurred)
    connected_edges = connect_edges(edges)
    components = find_components(connected_edges)
    large_components = []
    for component in components:
        if len(component) > 200:
            large_components.append(component)
    boxes = []
    for component in large_components:
        box = component_bounding_box(component)
        boxes.append(box)
    t6 = time.perf_counter()
    print("Number of components:", len(large_components))
    start_features = time.perf_counter()
    for i in range(len(large_components)):
        features = extract_features(boxes[i], large_components[i])
        print("Features:", features)
        shape = classifier(features)
        left = boxes[i][0]
        top = boxes[i][1]
        right = boxes[i][2]
        bottom = boxes[i][3]
        cv2.rectangle(image, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(image, shape, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
    print("Feature extraction and classification:",
          round(time.perf_counter() - start_features, 3))
    return image

def grayscale(image):
    blue = image[:, :, 0]
    green = image[:, :, 1]
    red = image[:, :, 2]
    gray_image = (0.114 * blue + 0.587 * green + 0.299 * red).astype(np.uint8)
    return gray_image

def blur(image):
    height = len(image)
    width = len(image[0])
    blurred = np.zeros((height, width), dtype=np.uint8)
    total = (image[:-2, :-2].astype(np.uint16) + image[:-2, 1:-1] + image[:-2, 2:] + image[1:-1, :-2] + image[1:-1, 1:-1] + image[1:-1, 2:] + image[2:, :-2] + image[2:, 1:-1] + image[2:, 2:])
    blurred[1:-1, 1:-1] = (total // 9).astype(np.uint8)
    return blurred