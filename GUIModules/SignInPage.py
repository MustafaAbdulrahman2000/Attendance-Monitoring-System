from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import HomePage
import AdminPage
import TeacherPage
import pyodbc

Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)


def CheckTeacherAuthority(Connection,UserName,Password):
    Cursor = Connection.cursor()
    Cursor.execute(
        "select teacher_user_name from teacher where teacher_password=(?)",
        (Password)
    )

    for Row in Cursor:
        if Row[0] == UserName:
            return True
        else:
            return False

def CheckAdminAuthority(Connection,UserName,Password):
    Cursor = Connection.cursor()
    Cursor.execute(
        "select admin_user_name from admin where admin_password=(?)",
        (Password)
    )
    for Row in Cursor:
        if Row[0] == UserName:
            return True
        else:
            return False

def CheckUserName(UserName):
    if UserName == "":
        return False
    else:
        return True

def CheckPassword(Password):
    if Password == "":
        return False
    else:
        return True

def Check(UserName,Password):
    if CheckUserName(UserName) == False:
        messagebox.showerror("Field Error", "This Field is required")
        return False
    if CheckPassword(Password) == False:
        messagebox.showerror("Field Error", "This field is required")
        return False
    else:
        return True

def SignIn():
    SignIn = Tk()
    SignIn.geometry("800x500+200+100")
    SignIn.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\sign_in_icon_ZSs_icon.ico")
    SignIn.title("Sign In Page")

    def GoToHome():
        SignIn.destroy()
        HomePage.Home()

    def GoToAdminProfile():
        SignIn.destroy()
        AdminPage.Admin()

    def GoToTeacherProfile():
        SignIn.destroy()
        TeacherPage.Teacher()

    Page = Frame(SignIn,width="800",height="500",bg="#FFFFFF")
    Page.place(x=0,y=0)

    Title = Label(Page,text="Attendance Monitoring System",fg="#1f3d68",bg="#FFFFFF",font=("Century Gothic",19))
    Title.place(x=210,y=60)


    MainFrame = Frame(Page,width="400",height="320",bg="#99e1df")
    MainFrame.place(x=200,y=120)



    SideTopFrame = Frame(Page,width="400",height="40",bg="#56b0ff")
    SideTopFrame.place(x=400,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideTopFrame,command=GoToHome,borderwidth=0,width="50",height="40",image=FinalFirstButtonIcon1,bg="#56b0ff")
    BackButton.place(x=0,y=0)

    SideBottomFrame = Frame(Page,width="400",height="40",bg="#56b0ff")
    SideBottomFrame.place(x=0,y=460)

    UserNameLabel = Label(MainFrame,width="20",height="1",text="Enter your user name :",fg="#1f3d68",bg="#99e1df",font=("Baskerville Old Face",12,"bold"))
    UserNameLabel.place(x=100,y=20)

    UserNameText = Entry(MainFrame,width="33",bg="#FFFFFF",font=("Baskerville Old Face",10))
    UserNameText.place(x=100,y=60)

    PasswordLabel = Label(MainFrame,width="20",height="1",text="Enter your password :",fg="#1f3d68",bg="#99e1df",font=("Baskerville Old Face",12,"bold"))
    PasswordLabel.place(x=100,y=100)

    PasswordText = Entry(MainFrame,width="33",show="*",bg="#FFFFFF",font=("Baskerville Old Face",10))
    PasswordText.place(x=100,y=140)


    def GoToProfile(Connection,UserName,Password):
        Test = Check(UserName,Password)

        if Test == True:
            Admin = CheckAdminAuthority(Connection,UserName,Password)
            Teacher = CheckTeacherAuthority(Connection,UserName,Password)

            if Admin == True:
                GoToAdminProfile()
            elif Teacher == True:
                GoToTeacherProfile()



    SignInButton = Button(MainFrame,command=lambda:GoToProfile(Connection,UserNameText.get(),PasswordText.get()),width="19",height="2",text="Sign In",fg="#1f3d68",bg="#56b0ff",font=("Baskerville Old Face",12,"bold"))
    SignInButton.place(x=100,y=240)

    SignIn.mainloop()

