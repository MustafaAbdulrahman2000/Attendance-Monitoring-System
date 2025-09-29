from tkinter import *
from PIL import Image,ImageTk
import HomePage
import AdminRegisterationPage
import TeacherRegisteration

def SignUp():
    SignUp = Tk()
    SignUp.geometry("800x500+200+100")
    SignUp.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\sign_up_icon_FL9_icon.ico")
    SignUp.title("Sign Up Page")

    def GoToHome():
        SignUp.destroy()
        HomePage.Home()

    def GoToAdminProfile():
        SignUp.destroy()
        AdminRegisterationPage.AdminRegisteration()

    def GoToTeacherProfile():
        SignUp.destroy()
        TeacherRegisteration.TeacherRegisteration()

    LeftFrame = Frame(SignUp,width="200",height="500",bg="#56b0ff")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#56b0ff",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)
    LogoFrame.image = Logo

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)


    RightFrame = Frame(SignUp,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#56b0ff")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=GoToHome, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1, bg="#56b0ff")
    BackButton.place(x=0, y=0)

    MainTopFrame = Frame(RightFrame,width="560",height="126",bg="#99e1df")
    MainTopFrame.place(x=20,y=40)

    MainLabel = Label(MainTopFrame, text="Please, choose the profile type",font=("Century Gothic",20),width="25",height="2",fg="#1f3d68",bg="#99e1df")
    MainLabel.place(x=80,y= 20)


    MainBottomFrame = Frame(RightFrame,width="560",height="292",bg="#FFFFFF")
    MainBottomFrame.place(x=20,y=186)

    TeacherLabel = Label(MainBottomFrame,width="17",height="3",fg="#1f3d68",bg="#FFFFFF",borderwidth=0,text="Teacher Profile",font=("Century Gothic",16))
    TeacherLabel.place(x=60,y= 10)


    FirstButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Teacher_Icon_(3).png")
    ResizedFirstButtonIcon = FirstButtonIcon.resize((200, 100), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon = ImageTk.PhotoImage(ResizedFirstButtonIcon)

    TeacherButton = Button(MainBottomFrame,command=GoToTeacherProfile,image=FinalFirstButtonIcon,width="250",height="150",bg="#56b0ff",borderwidth=0,font=("Century Gothic",16))
    TeacherButton.place(x=30,y=90)



    AdminLabel = Label(MainBottomFrame,width="17",height="3",fg="#1f3d68",bg="#FFFFFF",borderwidth=0,text="Admin Profile",font=("Century Gothic",16))
    AdminLabel.place(x=330,y= 10)


    SecondButtonIcon = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Admin_Icon_(3).png")
    ResizedSecondButtonIcon = SecondButtonIcon.resize((200, 100), Image.Resampling.LANCZOS)
    FinalSecondButtonIcon = ImageTk.PhotoImage(ResizedSecondButtonIcon)

    AdminButton = Button(MainBottomFrame,command=GoToAdminProfile,image=FinalSecondButtonIcon,width="250",height="150",fg="#1f3d68",bg="#56b0ff",borderwidth=0,font=("Century Gothic",16))
    AdminButton.place(x=300,y=90)



    SignUp.mainloop()
