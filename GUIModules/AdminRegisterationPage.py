from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import SignInPage
import SignUpPage
import AdminPage
import pyodbc
import re

Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)

def CollectData(Connection,Name,Email,UserName,Password,Address):
    CheckVariable = Check(Connection,Name,Email,UserName,Password,Address)
    if CheckVariable == True:
        Cursor = Connection.cursor()
        Cursor.execute(
            "insert into admin(admin_name,admin_email,admin_password,admin_user_name) values(?,?,?,?);",
            (Name,Email,Password,UserName)
        )
        Connection.commit()
        return True


def CheckName(Name):
    Result = Name.islower()
    if Name == "":
        return False
    elif Result == False:
        return False
    else:
        return True


def CheckEmail(Email):
    if Email == "":
        return False
    regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'
    if (re.fullmatch(regex, Email)):
        return True
    else:
        return False


def CheckUserNameAndPassword(Connection, UserName, Password):
    if UserName == "":
        return False
    if Password == "":
        return False

    Cursor = Connection.cursor()
    Cursor.execute(
        "select admin_user_name from admin where admin_password=(?)",
        (Password)
    )
    for Row in Cursor:
        if Row[0] == UserName:
            return False
        else:
            return True


def CheckAddress(Address):
    if Address == "":
        return False
    List = Address.split('-')
    if len(List) != 3:
        return False
    else:
        return True


def Check(Connection, Name, Email, UserName, Password, Address):
    if CheckName(Name) == False:
        messagebox.showerror("Field Error", "Please check that name field content is not empty or the name field content is lower case")
        return False

    if CheckEmail(Email) == False:
        messagebox.showerror("Field Error", "Please check that email content is not empty or the email content contain @ or .")
        return False

    if CheckUserNameAndPassword(Connection, UserName, Password) == False:
        messagebox.showerror("Field Error", "Please check that user name field content is not empty or the password field content is not empty or existed user name or existed password")
        return False

    if CheckAddress(Address) == False:
        messagebox.showerror("Field Error", "Please check that address content is not empty or the address content contains this format (street name-city name-country name)")
        return False
    else:
        return True

def AdminRegisteration():
    AdminPage1 = Tk()
    AdminPage1.geometry("800x500+200+100")
    AdminPage1.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\admin_icon_G2B_icon.ico")
    AdminPage1.title("Admin Registeration Page")



    def BackToSigUp():
        AdminPage1.destroy()
        SignUpPage.SignUp()

    def GoToAdminPage(Connection,Name,Email,UserName,Password,Address):
        Test = CollectData(Connection,Name,Email,UserName,Password,Address)
        if Test == True:
            AdminPage1.destroy()
            AdminPage.Admin()

    LeftFrame = Frame(AdminPage1,width="200",height="500",bg="#B6113C")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#B6113C",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(AdminPage1,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#B6113C")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame,command=BackToSigUp, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1,bg="#B6113C")
    BackButton.place(x=0, y=0)

    MainFrame = Frame(RightFrame,width="560",height="420",padx="0",pady="0",bg="#D3B9C0")
    MainFrame.place(x=20,y=40)


    NameLabel = Label(MainFrame,width="20",height="1",text="Enter your name :",justify=LEFT,fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    NameLabel.place(x=20,y=20)

    NameText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    NameText.place(x=20,y=50)

    EmailLabel = Label(MainFrame,width="20",height="1",text="Enter your email :",fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    EmailLabel.place(x=340,y=20)

    EmailText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    EmailText.place(x=340,y=50)


    UserNameLabel = Label(MainFrame,width="20",height="1",text="Enter your user name :",fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    UserNameLabel.place(x=20,y=100)

    UserNameText = Entry(MainFrame,textvariable="",width="33",font=("Baskerville Old Face",10))
    UserNameText.place(x=20,y=130)

    PasswordLabel = Label(MainFrame,width="20",height="1",text="Enter your password :",fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    PasswordLabel.place(x=340,y=100)

    PasswordText = Entry(MainFrame,textvariable="",width="33",show="*",font=("Baskerville Old Face",10))
    PasswordText.place(x=340,y=130)

    AdressLabel = Label(MainFrame,width="20",height="1",text="Enter your address :",fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    AdressLabel.place(x=20,y=180)

    AdressText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    AdressText.place(x=20,y=210)


    def Clear():
        NameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        NameText.place(x=20, y=50)

        EmailText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        EmailText.place(x=340, y=50)

        UserNameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        UserNameText.place(x=20, y=130)

        PasswordText = Entry(MainFrame,textvariable="", width="33", show="*", font=("Baskerville Old Face", 10))
        PasswordText.place(x=340, y=130)

        AdressText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        AdressText.place(x=20, y=210)


    SaveButton = Button(MainFrame,command=lambda:GoToAdminPage(Connection,NameText.get(),EmailText.get(),UserNameText.get(),PasswordText.get(),AdressText.get()),width="15",height="2",text="Save",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=200,y=360)

    ClearButton = Button(MainFrame,command=Clear,width="15",height="2",text="Clear",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",12,"bold"))
    ClearButton.place(x=380,y=360)


    AdminPage1.mainloop()