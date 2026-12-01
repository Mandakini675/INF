import cv2


def adjust_brightness(image, value):
    brightened = cv2.convertScaleAbs(
        image,
        alpha=1,
        beta=value
    )
    return brightened


def adjust_contrast(image, value):
    contrasted = cv2.convertScaleAbs(
        image,
        alpha=value,
        beta=0
    )
    return contrasted


def grayscale_image(image):
    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )
    return gray

def adjust_brightness(image, value):
    brightened = cv2.convertScaleAbs(
        image,
        alpha=1,
        beta=value
    )
    return brightened

def adjust_contrast(image, value):
    contrasted = cv2.convertScaleAbs(
        image,
        alpha=value,
        beta=0
    )
    return contrasted   

def blur_image(image):
    blurred = cv2.blur(
        image,
        (5, 5)
    )
    return blurred


def gaussian_blur_image(image):
    blurred = cv2.GaussianBlur(
        image,
        (5, 5),
        0
    )
    return blurred

def edge_detection(image):

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    edges = cv2.Canny(
        gray,
        100,
        200
    )

    return edges

def blur_image(image):

    blurred = cv2.blur(
        image,
        (15, 15)
    )

    return blurred