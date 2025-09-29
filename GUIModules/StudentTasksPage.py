from tkinter import *
from PIL import Image, ImageTk
import TeacherPage
import StudentEnrollmentPage
import StudentDatasetUpdatePage

def StudentTasks():
    TasksPage = Tk()
    TasksPage.geometry("800x500+200+100")
    TasksPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\student_icon_zw4_icon.ico")
    TasksPage.title("Student Tasks Page")

    def BackToTeacherPage():
        TasksPage.destroy()
        ToplevelPage = TeacherPage.Teacher()

    def GoToStudentEnrollment():
        TasksPage.destroy()
        ToplevelPage = StudentEnrollmentPage.Enrollment()

    def GoToDatasetUpdate():
        TasksPage.destroy()
        StudentDatasetUpdatePage.DatasetUpdate()

    LeftFrame = Frame(TasksPage,width="200",height="500",bg="#78586F")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#78586F",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)
    LogoFrame.image = Logo

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(TasksPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#78586F")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame,command=BackToTeacherPage, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1,bg="#78586F")
    BackButton.place(x=0, y=0)

    MainTopFrame = Frame(RightFrame, width="560", height="126",bg="#E3CDD0")
    MainTopFrame.place(x=20, y=40)

    MainLabel = Label(MainTopFrame, text="Please, choose some task to perform", font=("Century Gothic", 20), width="30",
                      height="2",fg="#78586F",bg="#E3CDD0")
    MainLabel.place(x=40, y=20)

    MainBottomFrame = Frame(RightFrame, width="560", height="292", bg="#FFFFFF")
    MainBottomFrame.place(x=20, y=186)


    EnrollmentLabel = Label(MainBottomFrame,width="17",height="3",fg="#78586F",bg="#FFFFFF",borderwidth=0,text="Student Enrollment",font=("Century Gothic",16))
    EnrollmentLabel.place(x=60,y= 10)


    FirstButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Student_Icon.png")
    ResizedFirstButtonIcon = FirstButtonIcon.resize((200, 100), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon = ImageTk.PhotoImage(ResizedFirstButtonIcon)

    EnrollmentButton = Button(MainBottomFrame,command=GoToStudentEnrollment,image=FinalFirstButtonIcon,width="250",height="150",bg="#78586F",borderwidth=0,font=("Century Gothic",16))
    EnrollmentButton.place(x=30,y=90)



    DatasetUpdateLabel = Label(MainBottomFrame,width="17",height="3",fg="#78586F",bg="#FFFFFF",borderwidth=0,text="Dataset Update",font=("Century Gothic",16))
    DatasetUpdateLabel.place(x=330,y= 10)


    SecondButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Dataset_Update_Icon.png")
    ResizedSecondButtonIcon = SecondButtonIcon.resize((200, 100), Image.Resampling.LANCZOS)
    FinalSecondButtonIcon = ImageTk.PhotoImage(ResizedSecondButtonIcon)

    DatasetUpdateButton = Button(MainBottomFrame,command=GoToDatasetUpdate,image=FinalSecondButtonIcon,width="250",height="150",fg="#1f3d68",bg="#78586F",borderwidth=0,font=("Century Gothic",16))
    DatasetUpdateButton.place(x=300,y=90)




    TasksPage.mainloop()