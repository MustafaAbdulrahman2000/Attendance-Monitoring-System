import cv2
import os

# Function that check if the camera works
def CheckCamera():
    Capture = cv2.VideoCapture(0)
    while(Capture.isOpened()):
        Return,Frame = Capture.read()
        return (Return == True)

# Function that create folders to save captured images
def CaptureAndSave():
    Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Student'
    os.mkdir(Path)
    CaptureImage()

# Function that delete the folder of temporarly captured images
def DeleteCapturedFolder():
    Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Student'
    for i in range(15):
        os.remove(Path+'\Img('+str(i) +').jpg')
    os.rmdir(Path)

# Function that delete the folder of temporarly detected faces
def DeleteDetectedFolder():
    Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Detected_Student'
    os.remove(Path+'\Face.jpg')
    os.rmdir(Path)

# Function that Capture and save images
def CaptureImage():
    Capture = cv2.VideoCapture(0)
    for i in range(15):
        Return, Frame = Capture.read()
        if Return == True:
            cv2.imshow("Frame", Frame)
            cv2.imwrite(r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Student\Img(' + str(i) + ').jpg', Frame)
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break

    Capture.release()
    cv2.destroyAllWindows()

# Function that create folder to save detected faces
def DetectAndSave():
    Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Detected_Student'
    os.mkdir(Path)
    DetectFace()

# Function that detect human faces from images
def DetectFace():
   Image = cv2.imread(r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Student\Img(14).jpg')
   Gray = cv2.cvtColor(Image, cv2.COLOR_BGR2GRAY)

   Face_Cascade = cv2.CascadeClassifier(r"E:\4th-year\Graduation Project\Attendance Monitoring System\haarcascade_frontalface_default.xml")
   Faces = Face_Cascade.detectMultiScale(Gray,1.1,5)

   Count = 1
   for Rect in Faces:
       (X,Y,W,H) = Rect
       Image = cv2.rectangle(Image,(X,Y),(X + W,Y+H),(0,255,0),3)
       Face = Image[Y:Y+H,X:X+W]
       cv2.imwrite(r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Detected_Student\Face.jpg',Face)

   #cv2.imshow('Face',Face)
   cv2.waitKey(0)
   cv2.destroyAllWindows()
