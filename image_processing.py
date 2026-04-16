import cv2

# Load image
img = cv2.imread("sample_image.jpg")

# 🔥 Check if image loaded
if img is None:
    print("Error: Image not found. Check file name and path.")
else:
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Edge detection
    edges = cv2.Canny(img, 100, 200)

    # Show outputs
    cv2.imshow("Original", img)
    cv2.imshow("Grayscale", gray)
    cv2.imshow("Edges", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()