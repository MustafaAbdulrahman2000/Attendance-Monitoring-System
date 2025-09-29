from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import TeacherPage
import FaceDetectionModule
import FaceFeatureExtractionModule
import FaceMatchingModule
import os
import cv2
import pyodbc
import datetime
import xlsxwriter

Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)




def Monitoring():
    AttendancePage = Tk()
    AttendancePage.geometry("800x500+200+100")
    AttendancePage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\attendance_icon_dNy_icon.ico")
    AttendancePage.title("Attendance Monitoring Page")

    def BackToTeacherPage():
        AttendancePage.destroy()
        ToplevelPage = TeacherPage.Teacher()

    LeftFrame = Frame(AttendancePage,width="200",height="500",bg="#92eabd")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#92eabd",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(AttendancePage, width="600", height="500", padx="0", pady="0", bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame, width="400", height="40", bg="#92eabd")
    SideFrame.place(x=200, y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToTeacherPage, borderwidth=0, width="50", height="40",image=FinalFirstButtonIcon1, bg="#92eabd")
    BackButton.place(x=0, y=0)

    UpperFrame = Frame(RightFrame, width="560", height="200", borderwidth=0, bg="#f8ffb5")
    UpperFrame.place(x=20, y=40)

    OutputFrameLabel = Label(UpperFrame, text="Result", fg="#1c5d38", bg="#f8ffb5",font=("Baskerville Old Face", 12, "bold"))
    OutputFrameLabel.place(x=260, y=20)

    OutputFrame = Frame(UpperFrame, width="320", height="50", bg="white", borderwidth=0)
    OutputFrame.place(x=120, y=50)

    OutputLabel = Label(OutputFrame, text="", width="20", height="1", bg="white", fg="#1c5d38",font=("Baskerville Old Face", 14))
    OutputLabel.place(x=45, y=12)


    def Recognize(DatasetPath,DetectedFaceImage,RecognizedFacePath):
        try:
            FaceDetectionModule.CaptureAndSave()
            FaceDetectionModule.DetectAndSave()
        except:
            messagebox.showerror("Operational Error","Please check that your face is front of the camera")
            FaceDetectionModule.DeleteCapturedFolder()
            FaceDetectionModule.DeleteDetectedFolder()
            FaceDetectionModule.CaptureAndSave()
            FaceDetectionModule.DetectAndSave()

        TempName = FaceMatchingModule.ClassifyAndSave(DatasetPath,DetectedFaceImage,RecognizedFacePath)
        #Name = FaceMatchingModule.GetStudentName(TempName)

        if TempName == "Unknown":
            OutputLabel = Label(OutputFrame, text="Unknown", width="30", height="1", bg="white", fg="#1c5d38",
                                font=("Baskerville Old Face", 14))
            OutputLabel.place(x=50, y=10)


        else:
            StudentName = FaceMatchingModule.GetStudentName(TempName)
            OutputLabel = Label(OutputFrame, text=StudentName, width="20", height="1", bg="white", fg="#1c5d38",
                                font=("Baskerville Old Face", 14))
            OutputLabel.place(x=45, y=12)

        FaceDetectionModule.DeleteCapturedFolder()
        FaceDetectionModule.DeleteDetectedFolder()
        FaceMatchingModule.DeleteRecognizedFolder(TempName)

        Text = StudentName
        AttendanceFile = open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Temp sheet.txt",'w')
        AttendanceFile.write(Text)
        AttendanceFile.close()


    def Save():
        TempSheet = open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Temp sheet.txt",'r')
        AttendanceFile = open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Attendance sheet.txt",'a+')

        AttendanceFile1 = open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Attendance sheet.txt",'r')
        Text1 = AttendanceFile1.read()
        NameList = Text1.split("-")


        Text = TempSheet.read()
        if Text not in NameList:
            AttendanceFile.write(Text + "-")

        AttendanceFile.close()
        TempSheet.close()
        os.remove(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Temp sheet.txt")

    def GetStudentName():
        File = open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\Attendance sheet.txt","r")
        Text = File.read().split("-")
        Students = Text[:-1]
        Size = len(Students)
        StudentName = Students[Size-1]
        return StudentName

    def WriteSheetName(Name):
        File = open("SheetName.txt","w")
        File.write(Name)
        File.close()

    def ReadSheetName():
        File = open("SheetName.txt", "r")
        Sheet = File.read()
        File.close()

        return Sheet

    def GetStudentValues(Name):
        Cursor = Connection.cursor()
        Cursor.execute("select * from student where student_name like (?);", Name)

        List2 = []
        Count = 0
        for Row in Cursor:
            List2.append(Row[:])

        List3 = []
        for Element in List2[0]:
            List3.append(Element)

        return List3

    def GetStudentKeys(Name):
        Cursor = Connection.cursor()
        Cursor.execute("select * from student where student_name like (?);", Name)

        Count = 0
        List1 = []
        for Row in Cursor:
            for Attribute in Cursor.description[:]:
                List1.append(Attribute[0])
                continue
        return List1

    def WriteInExcel( SheetName, StudentName):
        FirstRow = GetStudentKeys(StudentName)
        OtherRow = GetStudentValues(StudentName)

        WriteSheetName(ExcelSheetName.get())
        FileName = ReadSheetName()

        WorkBook = xlsxwriter.Workbook(FileName + ".xlsx")
        WorkSheet = WorkBook.add_worksheet(SheetName)

        Count = 0
        for Attribute in FirstRow:
            WorkSheet.write(0, Count, Attribute)
            Count += 1

        Count = 0
        for Attribute in OtherRow:
            WorkSheet.write(1, Count, Attribute)
            Count += 1

        NowDateTime = datetime.datetime.now()
        WorkSheet.write(0, Count, "Time")
        WorkSheet.write(1, Count, NowDateTime.strftime("%y-%m-%d %H:%M:%S"))

        WorkBook.close()

    DatasetPath = r"E:\4th-year\Graduation Project\Attendance Monitoring System\Dataset"
    DetectedFaceImage = r"E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Detected_Student\Face.jpg"
    RecognizedFacePath = r'E:\4th-year\Graduation Project\Attendance Monitoring System\Images\Recognized'

    RecognizeButton = Button(UpperFrame,command=lambda:Recognize(DatasetPath,DetectedFaceImage,RecognizedFacePath),width="15",height="2",text="Recognize",fg="#1c5d38",bg="#92eabd",font=("Baskerville Old Face",12,"bold"))
    RecognizeButton.place(x=120,y=120)


    SaveButton = Button(UpperFrame,command=Save,width="15",height="2",text="Save",fg="#1c5d38",bg="#92eabd",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=300,y=120)

    LowerFrame = Frame(RightFrame, width="560", height="200", borderwidth=0, bg="#f8ffb5")
    LowerFrame.place(x=20, y=260)

    ExcelFrameLabel = Label(LowerFrame, text="Enter Excel Sheet Name", fg="#1c5d38", bg="#f8ffb5",font=("Baskerville Old Face", 12, "bold"))
    ExcelFrameLabel.place(x=190, y=40)

    ExcelSheetName = Entry(LowerFrame, width="35", font=("Baskerville Old Face", 10))
    ExcelSheetName.place(x=180, y=70)





    SheetName =  "FirstSheet"
    StudentName = GetStudentName()

    AddButton = Button(LowerFrame,command=lambda:WriteInExcel(SheetName,StudentName), width="20", height="2", text="Add Student", fg="#1c5d38", bg="#92eabd",font=("Baskerville Old Face", 12, "bold"))
    AddButton.place(x=180, y=110)


    AttendancePage.mainloop()