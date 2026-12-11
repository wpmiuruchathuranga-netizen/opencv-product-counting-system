# OpenCV Product Counting System

## Project Overview

A computer vision-based product counting system developed using Python and OpenCV. The system automatically detects, filters, and counts objects in an image using traditional image processing techniques.

Coins are used as sample products to demonstrate the functionality of the system.

## Features

- Automatic object detection and counting
- Grayscale image conversion
- Gaussian noise reduction
- Binary inverse thresholding
- Morphological opening and closing
- External contour detection
- Contour area-based noise filtering
- Bounding box visualization
- Final object count displayed on the image

## Technologies Used

- Python
- OpenCV
- NumPy
- Git and GitHub

## Image Processing Pipeline

1. Load the original image.
2. Convert the image to grayscale.
3. Apply Gaussian Blur.
4. Perform inverse binary thresholding.
5. Apply morphological opening.
6. Apply morphological closing.
7. Detect external contours.
8. Filter contours based on area.
9. Draw bounding boxes around valid objects.
10. Display the final object count.

## Installation

Clone the repository:

```bash
git clone https://github.com/wpmiuruchathuranga-netizen/opencv-product-counting-system.git
```

Navigate to the project directory:

```bash
cd opencv-product-counting-system
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place a sample image inside the `images` folder and name it `products.jpg`.

Run the program:

```bash
python main.py
```

## Test Results

| Parameter | Result |
|---|---:|
| Detected contours | 6 |
| Rejected noise contours | 1 |
| Actual products counted | 5 |

## Industrial Applications

- Automated product counting
- Manufacturing inspection
- Conveyor belt monitoring
- Inventory management
- Machine vision systems

## Current Limitations

- Designed for static images.
- Requires sufficient contrast between objects and the background.
- Touching or overlapping objects may be counted incorrectly.
- Threshold and kernel sizes may require adjustment for different images.

## Future Improvements

- Real-time webcam-based detection
- Conveyor belt product counting
- Automatic threshold selection
- Overlapping object separation
- Integration with industrial automation systems

## Author

Developed as a practical computer vision project for learning image processing and industrial automation applications.