from tkinter import *
from PIL import Image,ImageTk
import TeacherRegisteration
import StudentTasksPage
import TeacherDataProcessingPage
import AttendanceMonitoringPage
import CourseManagementPage

def Teacher():
    TeacherPage = Tk()
    TeacherPage.geometry("800x500+200+100")
    TeacherPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\teacher_icon_NB9_icon.ico")
    TeacherPage.title("Teacher Page")

    def BackToTeacherRegisterationPage():
        TeacherPage.destroy()
        TeacherRegisteration.TeacherRegisteration()

    def GoToStudentTasks():
        TeacherPage.destroy()
        StudentTasksPage.StudentTasks()

    def GoToDataProcessing():
        TeacherPage.destroy()
        TeacherDataProcessingPage.DataProcessing()

    def GoToCourseManagement():
        TeacherPage.destroy()
        CourseManagementPage.CourseManaging()

    def GoToAttendanceMonitoring():
        TeacherPage.destroy()
        AttendanceMonitoringPage.Monitoring()

    LeftFrame = Frame(TeacherPage,width="200",height="500",bg="#92eabd")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#92eabd",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    FirstButton = Button(LeftFrame,command=GoToDataProcessing,font=("Baskerville Old Face",12,"bold"),fg="#1c5d38",width="17",height="2",text="Data Processing",bg="#92eabd",borderwidth=0)
    FirstButton.place(x=30,y=220)

    FirstButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Data_Processig_Icon.png")
    ResizedFirstButtonIcon = FirstButtonIcon.resize((30,40),Image.Resampling.LANCZOS)
    FinalFirstButtonIcon = ImageTk.PhotoImage(ResizedFirstButtonIcon)

    FirstFrame = Label(LeftFrame,width="30",height="40",bg="#92eabd",image=FinalFirstButtonIcon)
    FirstFrame.place(x=0,y=220)


    SecondButton = Button(LeftFrame,command=GoToCourseManagement,font=("Baskerville Old Face",12,"bold"),fg="#1c5d38",width="17",height="2",text="Courses Management",bg="#92eabd",borderwidth=0)
    SecondButton.place(x=30,y=290)

    SecondButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Course_Icon.png")
    ResizedSecondButtonIcon = SecondButtonIcon.resize((30,40),Image.Resampling.LANCZOS)
    FinalSecondButtonIcon = ImageTk.PhotoImage(ResizedSecondButtonIcon)

    SecondFrame = Label(LeftFrame,width="30",height="40",bg="#92eabd",image=FinalSecondButtonIcon)
    SecondFrame.place(x=0,y=290)

    ThirdButton = Button(LeftFrame,command=GoToAttendanceMonitoring,font=("Baskerville Old Face",12,"bold"),fg="#1c5d38",width="17",height="2",text="Attendance Monitoring",bg="#92eabd",borderwidth=0)
    ThirdButton.place(x=30,y=360)

    ThirdButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Attendance_Icon.png")
    ResizedThirdButtonIcon = ThirdButtonIcon.resize((30,40),Image.Resampling.LANCZOS)
    FinalThirdButtonIcon = ImageTk.PhotoImage(ResizedThirdButtonIcon)

    ThirdFrame = Label(LeftFrame,width="30",height="40",bg="#92eabd",image=FinalThirdButtonIcon)
    ThirdFrame.place(x=0,y=360)

    FourthButton = Button(LeftFrame,command=GoToStudentTasks,font=("Baskerville Old Face",12,"bold"),fg="#1c5d38",width="17",height="2",text="Student Tasks",bg="#92eabd",borderwidth=0)
    FourthButton.place(x=30,y=430)

    FourthButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Student_Icon_(2).png")
    ResizedFourthButtonIcon = FourthButtonIcon.resize((30,40),Image.Resampling.LANCZOS)
    FinalFourthButtonIcon = ImageTk.PhotoImage(ResizedFourthButtonIcon)

    FourthFrame = Label(LeftFrame,width="30",height="40",bg="#92eabd",image=FinalFourthButtonIcon)
    FourthFrame.place(x=0,y=430)

    RightFrame = Frame(TeacherPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    MainFrame = Frame(RightFrame,width="560",height="420",bg="#f8ffb5")
    MainFrame.place(x=20,y=40)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#92eabd")
    SideFrame.place(x=200,y=0)



    MainLabel = Label(MainFrame, text="Welcome to your profile page,\n \nplease choose some task to perform",font=("Century Gothic",20),width="35",height="3",fg="#1c5d38",bg="#f8ffb5")
    MainLabel.place(x=0,y= 180)



    TeacherPage.mainloop()