#Start reading from line:


import numpy as np
import cv2 as cv


def mse(img1, img2):
    #Takes two images and puts them in grayscale
    img1=cv.cvtColor(img1,cv.COLOR_RGB2GRAY)
    img2=cv.cvtColor(img2,cv.COLOR_RGB2GRAY)
    h, w = img1.shape
    #Substracts each of their values between eachother
    #Images are roiginally in np.uint8 which allows for number between 0-255
    #This messes things up when you get negative numbers or big numbers so i change it 
    diff = img1.astype(np.int16)-img2.astype(np.int16)



    #the image is returned to uint8 so it can be displayed
    #I display the opposite of the image (all black is white) because otherwise its not very visible in a black background

    display=cv.bitwise_not(np.abs(diff).astype(np.uint8))

    #Mean of diferences 
    mean=np.mean(display)
  
    #This is the value that wil be returned by the function
    percentage=mean
    #I also return the image to rgb, this wont return its color but it will avoid problems with operations
    display=cv.cvtColor(display,cv.COLOR_GRAY2RGB)

    return percentage, display

def capture(im):
    #Creates or overwrithes result.png with the image captured
    cv.imwrite("result.png",im)

#Basic border detection
def borders(im):
    blur=cv.blur(im, (11,11))
    assert im is not None, "file could not be read, check with os.path.exists()"
    imgray = cv.cvtColor(blur, cv.COLOR_BGR2GRAY)
    ret, thresh =cv.threshold(imgray,127,255,cv.THRESH_OTSU)
    contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    #for i in range(len(contours)):
        #if cv.contourArea(contours[i])>400 and cv.contourArea(contours[i])<45548:
        #if True:
        #if cv.isContourConvex(contours[i])==False:
            #cv.drawContours(im, contours, i , (0,255,0), 3)
    return im

#Initializing variables

cap = cv.VideoCapture(0) #Reads video, in this case captured by a camera, cameras are given a number by windows, 0=default 1=the first one you connect after that
ret, frame = cap.read() #ret= true when camera is recording (i think), frame is a numpy aray that contains all data of the frame.

#this numpy array has three dimensions, height width and color. A normal square image, lets say 300 pixels by 300 pixels will have the dimensions 300,300,3
#the three is for the three colors of bgr (blue green red). This colorspace is the default with opencv
#I only put this read here to have an initial frame to use in the main loop so that the code doesn't crash

oldframe=cv.cvtColor(frame, cv.COLOR_BGR2GRAY) #this transforms the image to the grayscale colorspace, this fundamentally alters its dimensions, now the image has only one color channel, so for example, 300,300,1

#If there is an error with reading the camera it prints that, just in case.
#If the camera wont open the code wil crash also :(
if not cap.isOpened():
    print("Cannot open camera")
    exit()



i=0 #Counter that will be used for choosing goal
moon = cv.VideoCapture("LunaconEstrellas.mov") #Reads the background video (spinning moon)
stars=cv.imread("stars2.webp") #Reads image of stars
goals=["result_gloop.png","result_gloopy.png","result_empty.png","result5","result4","result3","result2","result1"] #All different possible goal shadows (just the name)
goal=cv.imread(goals[0]) #defines the first goal shadow
title=cv.imread("pa.png") #Reads image of title 
titlecard=cv.imread("titlecard.png") #Reads image of titlecard
win=cv.imread("win.png") #Reads image of winning
lose=cv.imread("lose.png") #Reads image of losing

#The function cv.imread from opencv takes images of almost any image format and saves them as a numpy array so that they can be used in the code


#Now all images are resized to the dimension that i want them so that they are displayed as fullscreen. I bet there must be a more elegant way to do it but idk
#This resizing does not mantain proportions, you can stretch the image

titlecard=cv.resize(titlecard, (1568, 882)) 
win=cv.resize(win, (1568, 882))
lose=cv.resize(lose, (1568, 882))
title=cv.resize(title,(300,78))


#Variables to keep track of the part of the game

game=False
gamend=False


#Main loop
#Everythin repeats endlesly because we are dealing with video
#Each look analyzes only one frame so it must be called repeatedly
while True:
    #"waitKey(1)"" is equal to the keyboard key that the user is currently pressing"
    key=cv.waitKey(1)

#If the user presses x the game starts
    if key == ord('x') or game==True and gamend==False:  
    # If the user has pressed x the variable game is true, this keeps the game running even after pressing
        game=True

        #Reads one frame of the camera and one frame of the video
        ret, frame = cap.read()
        ret2, background= moon.read()

        #If ret is false, for some reason a frame couldnt be aquired so the loop stops.
        if not ret or not ret2:
            print("Can't receive frame (stream end?). Exiting ...")
            break

        #Resizes the background video to the proportions i want
        background= cv.resize(background, (1568, 882))
        #Resizes the image of the stars
        backstars=cv.resize(stars, (1568, 882))
        #Adds both images together, this way the background has more stars
        background=cv.addWeighted(backstars,0.5,background,0.5,0)
        

        #crop to correct proportion 
        frame = frame[0:300, 0:480]

        #create circular mask to just show moon= everything is black but a circle in the middle shows live video obtained by the camera
        mask = np.zeros(frame.shape[:2], dtype="uint8")
        cv.circle(mask, (240, 150), 150, 255, -1)
        masked = cv.bitwise_and(frame, frame, mask=mask)

        #this does nothing, originally i wanted to detect borders of shadow but it was discarded
        border=masked
        #Opens a window that shows our frame created above
        cv.imshow("moon shade", border)

        #This exchanges pieces of the backround image for other given images, in this case it is used to add the goal image in the corner and the title image
        background[20:320,20:320,:] = goal[0:300,90:390,:]
        background[340:418,20:320,:]= title[0:78,0:300,:]
    
#If the game has not started the background is the titlecard
    elif game==False:
        background=titlecard

#If the game has already ended this happens
    elif gamend==True:
        #The difference between images is calculated, the function outputs a number and an image which shows the difference between the goal shadow and the created shadow
        #See function above
        error, display=mse(goal,result)
        
        #If the result is bigger than 230 the win screen is displayed, otherwise its the lose screen
        if error>230:
            background=win

            #This is similar to code above where a part of an image is replaced by another, in this case a bart of the lose screen is the image showing the difference between goal and result
            background[311:611, 90:390,:] = display[0:300,90:390,:]

            #Adds your score to the screen.
            cv.putText(background, "SCORE", (1100, 651), cv.FONT_HERSHEY_SIMPLEX, 3, (255, 112, 81), 2)
            cv.putText(background, str(int(error)), (1150, 550), cv.FONT_HERSHEY_SIMPLEX, 5, (255, 112, 81), 2)
        else:
            background=lose
            background[311:611, 90:390,:] = display[0:300,90:390,:]
            
            cv.putText(background, "Substraction of images", (50, 651), cv.FONT_HERSHEY_SIMPLEX, 1, (255, 112, 81), 2)
            cv.putText(background, "SCORE", (1100, 651), cv.FONT_HERSHEY_SIMPLEX, 3, (255, 112, 81), 2)
            cv.putText(background, str(int(error)), (1150, 550), cv.FONT_HERSHEY_SIMPLEX, 5, (255, 112, 81), 2)

    #The variable background is an image saved as an np array with wich we work in every iteration of this loop
    # After one of the three versions of the loop plays out (before game, during game, after game) the image is displayed in a window    
        
    cv.imshow("moon",background)

    #After showing the image, the code checks if there is any key pressedd
    #If the key y is pressed
    if cv.waitKey(1) == ord('y'):
        #The current frame called "masked" which is the live video from the camera where only the moon shows is saved as an image called result.png 
        #See function above
        capture(masked)
        result=cv.imread("result.png")
        #Indicates the game is over
        gamend=True

    #If the key r is pressed all values reset to their original 
    if key == ord('r'):
        gamend=False
        game=False
        #Except for i. i is a counter that goes up every round, this number is used to choose the goal image
        #To avoid i being greater than the number of images we write it as a residual. So i= residual after dividing i+1/8
        #i now goes 0,1,2,3,4,5,6,7,0,1,2......
        i=(i+1)%8
        goal=cv.imread(goals[i])
        background=moon.read()
        
    #This breaks out of the loop
    if key == ord('q'):

        break
 
# When everything done, stop recording and destroy all windows
cap.release()
cv.destroyAllWindows()
