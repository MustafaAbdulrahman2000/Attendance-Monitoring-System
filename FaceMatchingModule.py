import numpy as np
import FaceFeatureExtractionModule
import cv2
import face_recognition
import os
import numpy
import glob

# Function that encodes face that we want to check
def EncodeDetectedFace(ImagePath):
    Image = cv2.imread(ImagePath)
    Image1 = cv2.cvtColor(Image,cv2.COLOR_BGR2RGB)
    FaceEncode = face_recognition.face_encodings(Image1)[0]
    return FaceEncode

# Function that apply classification model on the detected face
def FaceClassifier(EncodedDataset,DetectedFace):
    Matches = face_recognition.compare_faces(EncodedDataset,DetectedFace)
    Distances = face_recognition.face_distance(EncodedDataset,DetectedFace)
    #print(Distances)
    Index = np.argmin(Distances)

    if Matches[Index] == True and Distances[Index]<=0.4:
        return Distances[Index],Index
    else:
        return Distances[Index],-1

# Function that save and write recognized face
def ClassifyAndSave(DatasetPath,DetectedFace,RecognizedFacePath):
    Extension = '.jpg'

    Face = EncodeDetectedFace(DetectedFace)
    for Path in os.listdir(DatasetPath):
        TempPath = f'{DatasetPath}\{Path}'
        Faces = FaceFeatureExtractionModule.GetFacesEncoding(TempPath)
        Result, Index = FaceClassifier(Faces, Face)

        if Index != -1:
            Names,Images = FaceFeatureExtractionModule.GetClassName(TempPath)
            RecognizedImage = cv2.imread(f'{TempPath}\{Images[Index]+Extension}')
            os.mkdir(RecognizedFacePath)
            cv2.imwrite(f'{RecognizedFacePath}\{Names[Index] + Extension}', RecognizedImage)
            return Names[Index]

    UnknownPath = r"E:\4th-year\Graduation Project\Attendance Monitoring System\Unknown.png"
    UnknownImage = cv2.imread(UnknownPath)
    #cv2.imshow(UnknownPath)
    os.mkdir(RecognizedFacePath)
    cv2.imwrite(f'{RecognizedFacePath}\{"unknown.png"}',UnknownImage)
    return "Unknown"

# Function that get recognized student name
def GetStudentName(TempName):
    Name =""
    Array = TempName.split('_')
    Length = len(Array)
    Count = 0

    for I in Array:
        Name += I
        Count+= 1
        if  Count != Length:
            Name += " "
    Name = Name.lower()
    return Name

# Function that delete recognized face folder
def DeleteRecognizedFolder(Name):
    Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Recognized'
    if Name == "unknown":
        os.remove(f'{Path}\{Name + ".png"}')
    else:
        os.remove(f'{Path}\{Name + ".jpg"}')
    os.rmdir(Path)





