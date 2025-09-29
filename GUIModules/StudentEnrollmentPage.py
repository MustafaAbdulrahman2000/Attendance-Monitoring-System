from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import StudentTasksPage
import pyodbc
import re

Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)


def CollectData(Connection,Name,Gender,Phone,Email,Address,YearLevel):
    Test = Check(Name,Phone,Email,YearLevel,Address,Gender)
    if Test == True:
        Year = int(YearLevel)
        Cursor = Connection.cursor()
        Cursor.execute(
            "insert into student(student_name,student_gender,student_email,student_address,srudent_year_level) values(?,?,?,?,?);",
            (Name,Gender,Email,Address,YearLevel)
        )
        Connection.commit()
        messagebox.showinfo("Operational Message", "Successful operation")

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

def CheckAddress(Address):
    if Address == "":
        return False
    List = Address.split('-')
    if len(List) != 3:
        return False
    else:
        return True

def CheckPhone(Phone):
    if Phone == "":
        return False
    if Phone.isnumeric() == False:
        return False
    #if Phone[:3] != "011" or Phone[:3] != "012" or Phone[:3] != "010":
     #   return False
    else:
        return True

def CheckGender(Gender):
    if Gender == "":
        return False
    if Gender != "male" and Gender != "female":
        return False
    else:
        return True

def CheckYearLevel(YearLevel):
    if YearLevel == "":
        return False
    if len(YearLevel) > 1:
        return False
    if YearLevel.isnumeric() == False:
        return False
    else:
        return True

def Check(Name,Phone, Email,YearLevel, Address,Gender):
    if CheckName(Name) == False:
        messagebox.showerror("Field Error", "Please check that name field content is not empty or the name field content is lower case")
        return False

    if CheckPhone(Phone) == False:
        messagebox.showerror("Field Error",
                             "Please check that phone field content is not empty or the phone field content is numeric or the phone field content start with 010 or 011 or 012")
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

    if CheckYearLevel(YearLevel) == False:
        messagebox.showerror("Field Error", "Please check that year level field content is not empty or the year level field contains one number")
        return False



    else:
        return True


def Enrollment():
    StudentEnrollmentPage = Tk()
    StudentEnrollmentPage.geometry("800x500+200+100")
    StudentEnrollmentPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\student_icon_zw4_icon.ico")
    StudentEnrollmentPage.title("Student Enrollment Page")

    def BackToStudentTasks():
        StudentEnrollmentPage.destroy()
        StudentTasksPage.StudentTasks()

    LeftFrame = Frame(StudentEnrollmentPage,width="200",height="500",bg="#78586F")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#78586F",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(StudentEnrollmentPage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    MainFrame = Frame(RightFrame,width="560",height="420",padx="0",pady="0",bg="#E3CDD0")
    MainFrame.place(x=20,y=40)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#78586F")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToStudentTasks, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1, bg="#78586F")
    BackButton.place(x=0, y=0)

    NameLabel = Label(MainFrame,width="20",height="1",text="Enter your name :",justify=LEFT,fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    NameLabel.place(x=20,y=20)

    NameText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    NameText.place(x=20,y=50)

    PhoneLabel = Label(MainFrame,width="20",height="1",text="Enter your phone :",fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    PhoneLabel.place(x=340,y=20)

    PhoneText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    PhoneText.place(x=340,y=50)


    EmailLabel = Label(MainFrame,width="20",height="1",text="Enter your email :",fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    EmailLabel.place(x=20,y=100)

    EmailText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    EmailText.place(x=20,y=130)

    AddressLabel = Label(MainFrame,width="20",height="1",text="Enter your address :",fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    AddressLabel.place(x=340,y=100)

    AddressText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    AddressText.place(x=340,y=130)

    YearLevelLabel = Label(MainFrame,width="20",height="1",text="Enter your year level :",fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    YearLevelLabel.place(x=20,y=180)

    YearLevelText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    YearLevelText.place(x=20,y=210)

    GenderLabel = Label(MainFrame,width="20",height="1",text="Enter your gender :",justify=LEFT,fg="#78586F",bg="#E3CDD0",font=("Baskerville Old Face",12,"bold"))
    GenderLabel.place(x=340,y=180)

    GenderText = Entry(MainFrame, width="33", font=("Baskerville Old Face", 10))
    GenderText.place(x=340, y=210)

    def Clear():
        NameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        NameText.place(x=20, y=50)

        PhoneText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        PhoneText.place(x=340, y=50)

        EmailText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        EmailText.place(x=20, y=130)

        AddressText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        AddressText.place(x=340, y=130)

        YearLevelText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        YearLevelText.place(x=20, y=210)

        GenderText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        GenderText.place(x=340, y=210)


    SaveButton = Button(MainFrame,command=lambda:CollectData(Connection,NameText.get(),GenderText.get(),PhoneText.get(),EmailText.get(),AddressText.get(),YearLevelText.get()),width="15",height="2",text="Save",fg="#E3CDD0",bg="#78586F",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=200,y=360)

    ClearButton = Button(MainFrame,command=Clear,width="15",height="2",text="Clear",fg="#E3CDD0",bg="#78586F",font=("Baskerville Old Face",12,"bold"))
    ClearButton.place(x=380,y=360)







    StudentEnrollmentPage.mainloop()