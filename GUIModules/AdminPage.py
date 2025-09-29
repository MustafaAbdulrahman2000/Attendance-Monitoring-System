from tkinter import *
from PIL import Image,ImageTk
import AdminDataProcessingPage
import CourseCreationPage

def Admin():
    AdminPage = Tk()
    AdminPage.geometry("800x500+200+100")
    AdminPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\admin_icon_G2B_icon.ico")
    AdminPage.title("Admin Page")

    def GoToDataProcessing():
        AdminPage.destroy()
        AdminDataProcessingPage.DataProcessing()

    def GoToCourseCreation():
        AdminPage.destroy()
        CourseCreationPage.CourseCreating()

    LeftFrame = Frame(AdminPage,width="200",height="500",bg="#B6113C")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#B6113C",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)



    FirstButton = Button(LeftFrame,command=GoToDataProcessing,borderwidth=0,width="16",height="3",text="Data Processing",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",11,"bold"))
    FirstButton.place(x=50,y=220)

    FirstButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Data_Processig_Icon.png")
    ResizedFirstButtonIcon = FirstButtonIcon.resize((50,60),Image.Resampling.LANCZOS)
    FinalFirstButtonIcon = ImageTk.PhotoImage(ResizedFirstButtonIcon)

    FirstFrame = Label(LeftFrame,width="50",height="60",bg="#B6113C",image=FinalFirstButtonIcon)
    FirstFrame.place(x=0,y=220)

    SecondButton = Button(LeftFrame,command=GoToCourseCreation,borderwidth=0,width="16",height="3",text="Courses Creation",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",12,"bold"))
    SecondButton.place(x=50,y=320)

    SecondButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Course_Creation_Icon.png")
    ResizedSecondButtonIcon = SecondButtonIcon.resize((50,60),Image.Resampling.LANCZOS)
    FinalSecondButtonIcon = ImageTk.PhotoImage(ResizedSecondButtonIcon)

    SecondFrame = Label(LeftFrame,width="50",height="60",bg="#B6113C",image=FinalSecondButtonIcon)
    SecondFrame.place(x=0,y=320)


    RightFrame = Frame(AdminPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#B6113C")
    SideFrame.place(x=200,y=0)

    MainFrame = Frame(RightFrame,width="560",height="420",bg="#D3B9C0")
    MainFrame.place(x=20,y=40)

    MainLabel = Label(MainFrame, text="Welcome to your profile page,\n \n please choose some task to perform",fg="#B6113C",font=("Century Gothic",20),width="35",height="3",bg="#D3B9C0")
    MainLabel.place(x=0,y= 180)


    AdminPage.mainloop()