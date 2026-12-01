import cv2


def open_image(path):
    image = cv2.imread(path)
    return image


def save_image(image, path):
    success = cv2.imwrite(path, image)
    return success


def resize_image(image, width, height):
    resized = cv2.resize(image, (width, height))
    return resized



def rotate_image(image, angle):
    if angle == 90:
        rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
    elif angle == 180:
        rotated = cv2.rotate(image, cv2.ROTATE_180)
    elif angle == 270:
        rotated = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    return rotated


def flip_image(image, direction):
    if direction == "horizontal":
        code = 1
    elif direction == "vertical":
        code = 0
    else:
        code = -1
    flipped = cv2.flip(image, code)
    return flipped