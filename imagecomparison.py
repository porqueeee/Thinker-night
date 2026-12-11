import cv2 as cv
import numpy as np

def mse(img1, img2):
    img1=cv.cvtColor(img1,cv.COLOR_RGB2GRAY)
    img2=cv.cvtColor(img2,cv.COLOR_RGB2GRAY)
    h, w = img1.shape
    diff = img1.astype(np.uint16)-img2.astype(np.uint16)
    #diff = cv.subtract(img2,img1)
    err = np.sum(diff**2)
    display=cv.bitwise_not(np.abs(diff).astype(np.uint8))
    mean=np.mean(display)
    mse_value = err / (float(h * w))

    #print(f"Image matching Error the two images: {mse_value:.2f}")
    #print(f"Maximum difference value: {np.max(diff)}")
    #print(f"Minimum difference value: {np.min(diff)}")
    percentage=mean
    display=cv.cvtColor(display,cv.COLOR_GRAY2RGB)

    return percentage, display


img1=cv.imread("result1.png")
img2=cv.imread("result4.png")

error, diff = mse(img1, img2)
print(f"Image matching Error between the two images: {error:.2f}")

while True:
    cv.imshow("diff",diff)
    if cv.waitKey(1) == ord('q'):
        break
 
# When everything done, release the capture

cv.destroyAllWindows()


