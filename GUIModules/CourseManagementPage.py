from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
import TeacherPage
import pyodbc


Connection = pyodbc.connect(
    "Driver={SQL Server};"
    "Server=DESKTOP-5Q8NS4L\SQLEXPRESS;"
    "Database=AttendanceMonitoringSystem;"
    "Trusted_Connection=yes;"
)




def CollecteData(Connection,Name,Code,Admin,Teacher):
    Test = Check(Name,Code)
    if Test == True:
        Cursor = Connection.cursor()
        Cursor.execute(
            "update course set course_code=(?),admin_id=(?),teacher_id=(?) where course_name=(?);",
            (Code,Admin,Teacher,Name)
        )
        Cursor.commit()
        messagebox.showinfo("Operational Message", "Successful operation")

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



def CourseManaging():
    CoursePage = Tk()
    CoursePage.geometry("800x500+200+100")
    CoursePage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\course_icon_Zv9_icon.ico")
    CoursePage.title("Course Management Page")

    def BackToTeacherPage():
        CoursePage.destroy()
        ToplevelPage = TeacherPage.Teacher()

    LeftFrame = Frame(CoursePage,width="200",height="500",bg="#92eabd")
    LeftFrame.place(x=0)

    Logo = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Logo_Icon.png")
    ResizedLogo = Logo.resize((180,120),Image.Resampling.LANCZOS)
    FinalLogo = ImageTk.PhotoImage(ResizedLogo)

    LogoFrame = Label(LeftFrame,width="180",height="140",image=FinalLogo,bg="#92eabd",borderwidth=1,relief="solid")
    LogoFrame.place(x=10,y=40)

    Separator = Frame(LeftFrame,width="180",height="2",bg="black")
    Separator.place(x=10,y=190)


    RightFrame = Frame(CoursePage,width="600",height="500",padx="0",pady="0",bg="#FFFFFF")
    RightFrame.place(x=200)

    SideFrame = Frame(RightFrame,width="400",height="40",bg="#92eabd")
    SideFrame.place(x=200,y=0)

    FirstButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Back_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 40), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    BackButton = Button(SideFrame, command=BackToTeacherPage, borderwidth=0, width="50", height="40",
                        image=FinalFirstButtonIcon1,bg="#92eabd")
    BackButton.place(x=0, y=0)

    UpperFrame = Frame(RightFrame,width ="560",height="110",borderwidth=0,bg="#f8ffb5")
    UpperFrame.place(x=20,y=40)



    CourseNameLabel = Label(UpperFrame,text="Course Name",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    CourseNameLabel.place(x=240,y=20)


    CourseNameText = Entry(UpperFrame,width="33",font=("Baskerville Old Face",10))
    CourseNameText.place(x=180,y=60)

    LowerFrame = Frame(RightFrame,width ="560",height="310",borderwidth=0,bg="#f8ffb5")
    LowerFrame.place(x=20,y=170)



    CourseCodeLabel = Label(LowerFrame,text="Course Code",fg="#1c5d38",bg="#f8ffb5",font=("Baskerville Old Face",12,"bold"))
    CourseCodeLabel.place(x=240,y=30)

    CourseCodeText = Entry(LowerFrame,width="33",font=("Baskerville Old Face",10))
    CourseCodeText.place(x=180,y=60)

    AdminLabel = Label(LowerFrame, text="Admin Id", fg="#1c5d38", bg="#f8ffb5",
                             font=("Baskerville Old Face", 12, "bold"))
    AdminLabel.place(x=240, y=100)

    AdminText = Entry(LowerFrame, width="33", font=("Baskerville Old Face", 10))
    AdminText.place(x=180, y=130)

    TeacherLabel = Label(LowerFrame, text="Teacher Id ", fg="#1c5d38", bg="#f8ffb5",
                            font=("Baskerville Old Face", 12, "bold"))
    TeacherLabel.place(x=240, y=170)

    TeacherText = Entry(LowerFrame, width="33", font=("Baskerville Old Face", 10))
    TeacherText.place(x=180, y=200)

    SaveButton = Button(LowerFrame,command=lambda:CollecteData(Connection,CourseNameText.get(),CourseCodeText.get(),5,19),width="19",height="2",text="Save",fg="#1c5d38",bg="#92eabd",font=("Baskerville Old Face",12,"bold"))
    SaveButton.place(x=180,y=250)


    CoursePage.mainloop()