import cv2
import os
import math
import pandas
from PIL import Image
import numpy as np
import matplotlib.pyplot as mtp


# Function that calculate distance between eyes
def TrigonometryForDistance(A,B):
    return math.sqrt(((B[0] - A[0]) * (B[0] - A[0])) \
                     + ((B[1] - A[1]) * (B[1] - A[1])))

# Function that apply face alignment and save aligned image
def AlignmentAndSave(ImagePath):
    Path = 'Images\Aligned'
    os.mkdir(Path)
    ImageArray = FaceAlign(ImagePath)
    cv2.imwrite('Images\Aligned\AlignedFace.jpg',ImageArray)

# Function that delete aligned image
def DeleteAlignedFolder():
    Path = 'Images\Aligned'
    os.remove(Path+'\AlignedFace.jpg')
    os.rmdir(Path)

# Function that apply rotate operation to get aligned image
def FaceAlign(ImagePath):
    GrayFaceImage = cv2.cvtColor(cv2.imread(ImagePath),cv2.COLOR_BGR2GRAY)
    EyeCascade = cv2.CascadeClassifier('haarcascade_eye_tree_eyeglasses.xml')
    Eyes = EyeCascade.detectMultiScale(GrayFaceImage)
    ImageRaw = cv2.imread(ImagePath).copy()

    if len(Eyes) >= 2:
        Eye = Eyes[:,2]
        Container1 = []

        for i in range(0,len(Eye)):
            Container = (Eye[i],i)
            Container1.append(Container)

        DataFarme = pandas.DataFrame(Container1,columns=['length','idx']).sort_values(by='length')
        Eyes = Eyes[DataFarme.idx.values[0:2]]


        FirstEye = Eyes[0]
        SecondEye = Eyes[1]
        if FirstEye[0] > SecondEye[0]:
            LeftEye = SecondEye
            RightEye = FirstEye
        else:
            LeftEye = FirstEye
            RightEye = SecondEye


        RightEyeCenter = (
                          int(RightEye[0] + (RightEye[2]/2)),
                          int(RightEye[1] + (RightEye[3]/2)))
        RightEyeX = RightEyeCenter[0]
        RightEyeY = RightEyeCenter[1]


        LeftEyeCenter = (
            int(LeftEye[0] + (LeftEye[2] / 2)),
            int(LeftEye[1] + (LeftEye[3] / 2)))
        LeftEyeX = LeftEyeCenter[0]
        LeftEyeY = LeftEyeCenter[1]


        if LeftEyeY > RightEyeY:
            Point_3rd = (RightEyeX,LeftEyeY)
            Direction = -1
        else:
            Point_3rd = (LeftEyeX,RightEyeY)
            Direction = 1

        cv2.circle(cv2.imread(ImagePath), Point_3rd, 2, (255, 0, 0), 2)
        A = TrigonometryForDistance(LeftEyeCenter,Point_3rd)
        B = TrigonometryForDistance(RightEyeCenter,Point_3rd)
        C = TrigonometryForDistance(RightEyeCenter,LeftEyeCenter)

        CosA = (B*B + C*C - A*A)/(2 * B * C)
        Angle = (np.arccos(CosA))

        if Direction == -1:
            Angle = 90 - Angle
        else:
            Angle = -(90 - Angle)

        NewImage = Image.fromarray(ImageRaw)
        NewImage = np.array(NewImage.rotate(Direction * Angle))

        return NewImage

# Function that convert array into image
def ConvertIntoImage(Array):
    Hieght = 500
    Width = 500
    Channel = 3

    OurImage = Image.fromarray(Array, "RGB")
    return OurImage