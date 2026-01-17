import cv2 as cv

img = cv.imread("project_openCV/india_gate.jpeg",0)
cv.imshow("india", img)
cv.imwrite("project_openCV/india_gate_Grey.jpg",img)
cv.waitKey(0)
cv.destroyAllWindows()