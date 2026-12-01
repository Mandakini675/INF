import cv2

print(cv2.__version__)
image = np.zeros((300,400,3),dtype = np.unit8)

cv2.imwrite("test.jpg", image)

print("Image created!")