import numpy as np
import cv2 as cv


def borders(im):
    assert im is not None, "file could not be read, check with os.path.exists()"
    imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
    ret, thresh = cv.threshold(imgray, 50, 255, 0)
    contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    for i in range(len(contours)):
        if cv.contourArea(contours[i])>400 and cv.contourArea(contours[i])<45548:
        #if cv.isContourConvex(contours[i])==False:
            cv.drawContours(im, contours, i , (0,255,0), 3)
    return im
 
cap = cv.VideoCapture(0)
ret, frame = cap.read()
oldframe=cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
if not cap.isOpened():
    print("Cannot open camera")
    exit()
while True:
    if cv.waitKey(1) == ord('q'):
            break

    # Capture frame-by-frame
    ret, frame = cap.read()
    grayscale=cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    blur=cv.blur(grayscale,(11,11))
    substract=np.abs(grayscale.astype(np.uint16)-oldframe.astype(np.uint16)).astype(np.uint8)
              
 
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break
    # Our operations on the frame come here
    oldframe=grayscale

    #blur= cv.blur(substract,(5,5))
    ret1,thresh1 = cv.threshold(substract,250,255,cv.THRESH_BINARY)
    #ret2,thresh1 = cv.threshold(substract,0,255,cv.THRESH_BINARY+cv.THRESH_OTSU)

    
    # Display the resulting frame
    cv.imshow('frame', thresh1)
    if cv.waitKey(1) == ord('q'):
        break
 
# When everything done, release the capture
cap.release()
cv.destroyAllWindows()