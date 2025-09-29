from tkinter import *
from PIL import Image as I, ImageTk
import StudentTasksPage
import FaceDetectionModule
import FaceFeatureExtractionModule
import FaceMatchingModule
import cv2
import os

def DatasetUpdate():
    global Image


    StudentDatasetPage = Tk()
    StudentDatasetPage.geometry("800x500+200+100")
    StudentDatasetPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\dataset_update_icon_uUH_icon.ico")
    StudentDatasetPage.title("Student Dataset Update Page")

    def BackToStudentTasks():
        StudentDatasetPage.destroy()
        StudentTasksPage.StudentTasks()




    LeftFrame = Frame(StudentDatasetPage,width="200",height="500",bg="#78586F")
    LeftFrame.place(x=0)


    Logo = I.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),I.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#78586F",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(StudentDatasetPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#78586F")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = I.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), I.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToStudentTasks, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1, bg="#78586F")
    BackButton.place(x=0, y=0)

    UpperFrame = Frame(RightFrame,width ="560",height="110",borderwidth=0,bg="#E3CDD0")
    UpperFrame.place(x=20,y=40)

    StudentNameLabel = Label(UpperFrame,width="20",height="1",text="Student Name",fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    StudentNameLabel.place(x=190,y=30)

    StudentNameText = Entry(UpperFrame,width="33",font=("Baskerville Old Face",13))
    StudentNameText.place(x=160,y=60)

    LowerFrame = Frame(RightFrame,width ="560",height="290",borderwidth=0,bg="#E3CDD0")
    LowerFrame.place(x=20,y=170)

    def Capture():
        FaceDetectionModule.CaptureAndSave()



    def Save(Name,ImagePath):
        # Open Dataset File
        Image = cv2.imread(ImagePath)
        Path = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Dataset\Dataset_16'


        # Save Image
        ModifiedName = Name.replace(" ", "_")

        global Count
        Count = 0

        NameList = []
        ImageList = []
        NameList,ImageList = FaceFeatureExtractionModule.GetClassName(Path)

        for Name1 in NameList:
            if Name1 == Name:
                Count+=1
                if Count >= 10:
                    os.remove(f'{Path}/{Name + "_0009.jpg"}')
                    Count = 9
                    break
                break

        cv2.imwrite(f'{Path}/{ModifiedName + "_000" + str(Count) + ".jpg"}', Image)
        # Remove Temporary File
        FaceDetectionModule.DeleteCapturedFolder()





    ImageFrame = Label(LowerFrame, width="25", height="7",bg="#FFFFFF")
    ImageFrame.place(x=200, y=20)


    UpdateButton = Button(LowerFrame,command=Capture,width="17",height="2",text="Update",fg="#E3CDD0",bg="#78586F",font=("Baskerville Old Face",12,"bold"))
    UpdateButton.place(x=200,y=160)

    ImagePath = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Student\Img(14).jpg'
    SaveButton = Button(LowerFrame,command=lambda:Save(StudentNameText.get(),ImagePath) ,width="17",height="2",text="Save",fg="#E3CDD0",bg="#78586F",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=200,y=220)

    StudentDatasetPage.mainloop()
