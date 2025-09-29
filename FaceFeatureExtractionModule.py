import cv2
import os
import numpy as np
import face_recognition

# Function that get person images from dataset
def GetFacesEncoding(Path):
    Images = []
    PersonList = os.listdir(Path)

    for Person in PersonList:
        CurrentPerson = cv2.imread(f'{Path}/{Person}')
        CurrentPerson1 = cv2.cvtColor(CurrentPerson,cv2.COLOR_BGR2RGB)
        CurrentPerson2 = face_recognition.face_encodings(CurrentPerson1)[0]
        Images.append(CurrentPerson2)
    return Images

# Function that get person names
def GetClassName(Path):
    Class = ""
    ClassName = []
    ClassImage = []
    PersonList = os.listdir(Path)

    for Person in PersonList:
        CurrentPerson = cv2.imread(f'{Path}/{Person}')
        Class = os.path.splitext(Person)[0]
        ClassName.append(Class[:-5])
        ClassImage.append(Class)
    return ClassName,ClassImage


