import numpy as np
import cv2 as cv


def borders(im):
    assert im is not None, "file could not be read, check with os.path.exists()"
    imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
    ret, thresh =cv.threshold(imgray,127,255,cv.THRESH_OTSU)
    contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    for i in range(len(contours)):
        #if cv.contourArea(contours[i])>400 and cv.contourArea(contours[i])<45548:
        #if True:
        if cv.isContourConvex(contours[i])==False:
            cv.drawContours(im, contours, i , (0,255,0), 3)
    return im

def templater(img):
    frame=img
   
    img= cv.cvtColor(img,cv.COLOR_RGB2GRAY)
    assert img is not None, "file could not be read, check with os.path.exists()"
    img2 = img.copy()
    template = cv.imread('bluetemplate.jpeg', cv.IMREAD_GRAYSCALE)

    assert template is not None, "file could not be read, check with os.path.exists()"
    w, h = template.shape[::-1]
    # All the 6 methods for comparison in a list
    img = img2.copy()

    # Apply template Matching
    res = cv.matchTemplate(img,template,cv.TM_CCOEFF)
    min_val, max_val, min_loc, max_loc = cv.minMaxLoc(res)
    # If the method is TM_SQDIFF or TM_SQDIFF_NORMED, take minimum
    top_left = max_loc
    bottom_right = (top_left[0] + w, top_left[1] + h)
    cv.rectangle(frame,top_left, bottom_right, 255, 2)
    mean = np.mean(frame[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]])
    font = cv.FONT_HERSHEY_DUPLEX
    color = (255, 0, 0) # red
    fontsize = 255
    text = str(mean)
    position = (40, 40)

    cv.putText(frame, text, position, font, 1, color=color)
    return frame

cap = cv.VideoCapture(1)
ret, frame = cap.read()
oldframe=cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
if not cap.isOpened():
    print("Cannot open camera")
    exit()
while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

 
    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    	
    frame = frame[0:300, 0:480]
    #border=borders(cv.blur(frame,(11,11)))
    border=borders(frame)
    #border=templater(frame)

    
    # Display the resulting frame
    cv.imshow('frame', border)
    if cv.waitKey(1) == ord('q'):
        break
 
# When everything done, release the capture
cap.release()
cv.destroyAllWindows()