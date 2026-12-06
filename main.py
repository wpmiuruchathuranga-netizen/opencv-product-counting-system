import cv2
image =cv2.imread("images/products.jpg")

if image is None:
    print("Could not read the image.")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


#Display Original Image    
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 800, 600)
cv2.imshow("Original Image",image)

#Display GrayScale Image
cv2.namedWindow("GrayScale Image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("GrayScale Image",800,600)
cv2.imshow("GrayScale Image",gray)

blurred = cv2.GaussianBlur(gray, (21, 21), 0)


cv2.namedWindow("Blurred Image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("Blurred Image",800,600)
cv2.imshow("Blurred Image",blurred)

ret, thresh = cv2.threshold(blurred, 150, 255, cv2.THRESH_BINARY_INV)

cv2.namedWindow("Binary Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Binary Image", 800, 600)
cv2.imshow("Binary Image", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()