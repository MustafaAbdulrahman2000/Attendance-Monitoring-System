from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import AdminPage
import pyodbc



Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)




def CollectData(Connection,Name,Code):
    Test = Check(Name,Code)
    if Test == True:
        Cursor = Connection.cursor()
        Cursor.execute(
            "insert into course(course_name,course_code,admin_id,teacher_id) values(?,?,?,?);",
            (Name,Code,5,19)
        )
        Connection.commit()
        messagebox.showinfo("Operational Message","Successful operation")


def CheckName(Name):
    if Name == "":
        return False
    else:
        return True

def CheckCode(Code):
    if Code == "":
        return False
    if len(Code.split("-")) != 2:
        return False

    List = Code.split("-")
    if List[0].isnumeric() == True:
        return False
    if List[1].isnumeric() == False:
        return False
    else:
        return True

def Check(Name,Code):
    if CheckName(Name) == False:
        messagebox.showerror("Field Error","Name Field is required")
        return False
    if CheckCode(Code) == False:
        messagebox.showerror("Field Error","Please check that code field content is not empty or code in this format (Numbers-letters)")
        return False
    else:
        return True



def CourseCreating():
    CoursePage = Tk()
    CoursePage.geometry("800x500+200+100")
    CoursePage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\course_icon_Zv9_icon.ico")
    CoursePage.title("Course Creation Page")

    def BackToAdminPage():
        CoursePage.destroy()
        AdminPage.Admin()

    LeftFrame = Frame(CoursePage,width="200",height="500",bg="#B6113C")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#B6113C",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)

    RightFrame = Frame(CoursePage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#B6113C")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToAdminPage, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1, bg="#B6113C")
    BackButton.place(x=0, y=0)

    MainFrame = Frame(RightFrame,width="560",height="420",padx="0",pady="0",bg="#D3B9C0")
    MainFrame.place(x=20,y=40)

    NameLabel = Label(MainFrame,width="20",height="1",text="Enter Course name :",justify=LEFT,fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    NameLabel.place(x=200,y=60)

    NameText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    NameText.place(x=200,y=100)

    CodeLabel = Label(MainFrame,width="20",height="1",text="Enter Course Code :",fg="#B6113C",bg="#D3B9C0",font=("Baskerville Old Face",12,"bold"))
    CodeLabel.place(x=200,y=130)

    CodeText = Entry(MainFrame,width="33",font=("Baskerville Old Face",10))
    CodeText.place(x=200,y=170)

    def Clear():
        NameText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        NameText.place(x=200, y=100)

        CodeText = Entry(MainFrame,textvariable="", width="33", font=("Baskerville Old Face", 10))
        CodeText.place(x=200, y=170)


    SaveButton = Button(MainFrame,command=lambda:CollectData(Connection,NameText.get(),CodeText.get()),width="15",height="2",text="Save",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=200,y=360)

    ClearButton = Button(MainFrame,command=Clear,width="15",height="2",text="Clear",fg="#D3B9C0",bg="#B6113C",font=("Baskerville Old Face",12,"bold"))
    ClearButton.place(x=380,y=360)

    CoursePage.mainloop()