def classifier(features):

    aspect_ratio = features["aspect_ratio"]

    if 0.9 < aspect_ratio < 1.1:
        return "square"

    elif aspect_ratio >= 1.1 or aspect_ratio <= 0.9:
        return "rectangle"

    return "unknown"