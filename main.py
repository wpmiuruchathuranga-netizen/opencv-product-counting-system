import cv2
import numpy as np

# Step 1 - Load the original image
image = cv2.imread("images/products.jpg")

if image is None:
    print("Could not read the image.")
    exit()

# Display Original Image
cv2.namedWindow("Original Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Original Image", 800, 600)
cv2.imshow("Original Image", image)


# Step 2 - Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

cv2.namedWindow("GrayScale Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("GrayScale Image", 800, 600)
cv2.imshow("GrayScale Image", gray)


# Step 3 - Apply Gaussian Blur
blurred = cv2.GaussianBlur(gray, (21, 21), 0)

cv2.namedWindow("Blurred Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Blurred Image", 800, 600)
cv2.imshow("Blurred Image", blurred)


# Step 4 - Apply inverse binary thresholding
ret, thresh = cv2.threshold(
    blurred, 150, 255, cv2.THRESH_BINARY_INV
)

cv2.namedWindow("Binary Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Binary Image", 800, 600)
cv2.imshow("Binary Image", thresh)


# Step 5 - Opening (Remove white noise)
opening_kernel = np.ones((9, 9), np.uint8)

opened = cv2.morphologyEx(
    thresh, cv2.MORPH_OPEN, opening_kernel
)

cv2.namedWindow("Opened Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Opened Image", 800, 600)
cv2.imshow("Opened Image", opened)


# Step 6 - Closing (Fill black holes)
closing_kernel = np.ones((21, 21), np.uint8)

closed = cv2.morphologyEx(
    opened, cv2.MORPH_CLOSE, closing_kernel
)

cv2.namedWindow("Closed Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Closed Image", 800, 600)
cv2.imshow("Closed Image", closed)


# Step 7 - Find contours
contours, hierarchy = cv2.findContours(
    closed,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

print("Detected contours:", len(contours))


# Step 8 - Filter contours and count coins
result = image.copy()

count = 0

for contour in contours:
    area = cv2.contourArea(contour)

    if area > 10000:
        count = count + 1

        # Step 9 - Calculate bounding box coordinates
        x, y, w, h = cv2.boundingRect(contour)

        # Draw green bounding box
        cv2.rectangle(
            result,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            5
        )

        print(x, y, w, h)


# Step 10 - Display the final coin count
cv2.putText(
    result,
    f"Total Coins: {count}",
    (50, 100),
    cv2.FONT_HERSHEY_SIMPLEX,
    3,
    (0, 255, 0),
    5
)

print("Total coins:", count)


# Display final result
cv2.namedWindow("Detected Coins", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Detected Coins", 800, 600)
cv2.imshow("Detected Coins", result)


# Wait for a keyboard input
cv2.waitKey(0)

cv2.imwrite("sample_output.jpg", result)

# Close all windows
cv2.destroyAllWindows()