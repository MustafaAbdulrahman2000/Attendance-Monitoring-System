from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import TeacherPage
import TeacherRegisteration
import pyodbc
import re

Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)




def CollectData(Connection,Name,Gender,Email,Address,UserName,Password):
    CheckVariable = Check(Connection,Name,Email,UserName,Password,Address,Gender)

    if CheckVariable == True:
        Cursor = Connection.cursor()
        Cursor.execute(
            "update teacher set teacher_gender=(?),teacher_email=(?),teacher_address=(?),teacher_user_name=(?),teacher_password=(?) where teacher_name like (?);",
            (Gender,Email,Address,UserName,Password,Name)
        )
        Connection.commit()
        messagebox.showinfo("Operational Message","Successful operation")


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
        "select teacher_user_name from teacher where teacher_password=(?)",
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

def CheckGender(Gender):
    if Gender == "":
        return False
    if Gender != "male" and Gender != "female":
        return False
    else:
        return True

def Check(Connection, Name, Email, UserName, Password, Address,Gender):
    if CheckName(Name) == False:
        messagebox.showerror("Field Error", "Please check that name field content is not empty or the name field content is lower case")
        return False


    if CheckEmail(Email) == False:
        messagebox.showerror("Field Error", "Please check that email content is not empty or the email content contain @ or .")
        return False

    if CheckAddress(Address) == False:
        messagebox.showerror("Field Error", "Please check that address content is not empty or the address content contains this format (street name-city name-country name)")
        return False

    if CheckGender(Gender) == False:
        messagebox.showerror("Field Error","Please check that gender field content is not empty or the gender field content has the formats (male or female)")
        return False

    if CheckUserNameAndPassword(Connection, UserName, Password) == False:
        messagebox.showerror("Field Error", "Please check that user name field content is not empty or the password field content is not empty or existed user name or existed password")
        return False
    else:
        return True




def DataProcessing():
    DataProcessingPage = Tk()
    DataProcessingPage.geometry("800x500+200+100")
    DataProcessingPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\teacher_icon_NB9_icon.ico")
    DataProcessingPage.title("Data Processing Page")

    def BackToTeacherPage():
        DataProcessingPage.destroy()
        ToplevelPage = TeacherPage.Teacher()




    LeftFrame = Frame(DataProcessingPage,width="200",height="500",bg="#92eabd")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#92eabd",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(DataProcessingPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame, width="400", height="40", bg="#92eabd")
    SideFrame.place(x=200, y=0)

    FirstButtonIcon1 = Image.open(
        r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToTeacherPage, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1, bg="#92eabd")
    BackButton.place(x=0, y=0)



    MainFrame = Frame(RightFrame, width="560", height="420", borderwidth=0, bg="#f8ffb5")
    MainFrame.place(x=20, y=40)


    NameLabel = Label(MainFrame, width="20", height="1", text="Enter your name :", justify=LEFT, fg="#1c5d38",
                      bg="#f8ffb5", font=("Baskerville Old Face", 12, "bold"))
    NameLabel.place(x=20, y=20)

    NameText = Entry(MainFrame, width="33", font=("Baskerville Old Face", 10))
    NameText.place(x=20, y=50)



    EmailLabel = Label(MainFrame,width="20",height="1",text="Enter your email :",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    EmailLabel.place(x=340,y=20)

    EmailText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    EmailText.place(x=340,y=50)

    AddressLabel = Label(MainFrame,width="20",height="1",text="Enter your address :",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    AddressLabel.place(x=20,y=100)

    AddressText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    AddressText.place(x=20,y=130)

    GenderLabel = Label(MainFrame, width="20", height="1", text="Enter your gender :", justify=LEFT, fg="#1c5d38",bg="#f8ffb5", font=("Baskerville Old Face", 12, "bold"))
    GenderLabel.place(x=340, y=100)

    GenderText = Entry(MainFrame, width="33", font=("Baskerville Old Face", 10))
    GenderText.place(x=340, y=130)

    UserNameLabel = Label(MainFrame,width="20",height="1",text="Enter your user name :",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    UserNameLabel.place(x=20,y=180)

    UserNameText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    UserNameText.place(x=20,y=210)

    PasswordLabel = Label(MainFrame,width="20",height="1",text="Enter your password :",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    PasswordLabel.place(x=340,y=180)

    PasswordText = Entry(MainFrame,width="33",show="*",font=("Baskerville Old Face",10))
    PasswordText.place(x=340,y=210)


    def Clear():
        NameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        NameText.place(x=20, y=50)

        EmailText = Entry(MainFrame,textvariable="" ,width="33", font=("Baskerville Old Face", 10))
        EmailText.place(x=340, y=50)

        AddressText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        AddressText.place(x=20, y=130)

        GenderText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        GenderText.place(x=340, y=130)

        UserNameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        UserNameText.place(x=20, y=210)

        PasswordText = Entry(MainFrame,textvariable="", width="33", show="*", font=("Baskerville Old Face", 10))
        PasswordText.place(x=340, y=210)


    SaveButton = Button(MainFrame,command=lambda:CollectData(Connection,NameText.get(),GenderText.get(),EmailText.get(),AddressText.get(),UserNameText.get(),PasswordText.get()),width="15",height="2",text="Save",fg="#1c5d38",bg="#92eabd",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=200,y=360)

    ClearButton = Button(MainFrame,command=Clear,width="15",height="2",text="Clear",fg="#1c5d38",bg="#92eabd",font=("Baskerville Old Face",12,"bold"))
    ClearButton.place(x=380,y=360)









    DataProcessingPage.mainloop()