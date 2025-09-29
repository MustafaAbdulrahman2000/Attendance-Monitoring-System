import tkinter
from tkinter import *
from PIL import Image, ImageTk
import SignInPage
import SignUpPage

def Home():
    Home = Tk()
    Home.geometry("800x500+200+100")
    Home.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\Real Icons\home_icon_BRc_icon.ico")
    Home.title("Home Page")

    def GoToSignIn():
        Home.destroy()
        SignInPage.SignIn()

    def GoToSignUp():
        Home.destroy()
        SignUpPage.SignUp()


    def GoToAboutUs():
        Home.destroy()
        ToplevelPage = tkinter.Tk()
        ToplevelPage.geometry("800x500")
        ToplevelPage.title("About Us Page")
        ToplevelPage.iconbitmap(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\About_Us_Icon.png")

        ToplevelPage.mainloop()




    Page = Frame(Home, width="800", height="500", bg="#FFFFFF")
    Page.place(x=0, y=0)

    Title = Label(Page, text="Attendance Monitoring System", fg="#1f3d68", bg="#FFFFFF", font=("Century Gothic", 19))
    Title.place(x=210, y=60)

    MainFrame = Frame(Page, width="400", height="320", bg="#99e1df")
    MainFrame.place(x=200, y=120)

    SideTopFrame = Frame(Page, width="400", height="40", bg="#56b0ff")
    SideTopFrame.place(x=400, y=0)

    SideBottomFrame = Frame(Page, width="400", height="40", bg="#56b0ff")
    SideBottomFrame.place(x=0, y=460)

    SignInButton = Button(MainFrame,command=GoToSignIn, width="12", height="1", text="Sign In", fg="#1f3d68", bg="#56b0ff", borderwidth=0,font=("Century Gothic", 19))
    SignInButton.place(x=160, y=100)

    FirstButtonIcon1= Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Log_In_Icon.png")
    ResizedFirstButtonIcon1 = FirstButtonIcon1.resize((50, 46), Image.Resampling.LANCZOS)
    FinalFirstButtonIcon1 = ImageTk.PhotoImage(ResizedFirstButtonIcon1)

    FirstFrame = Label(MainFrame, width="50", height="46", bg="#99e1df", image=FinalFirstButtonIcon1)
    FirstFrame.place(x=90, y=95)

    SignUpButton = Button(MainFrame,command=GoToSignUp ,width="12", height="1", text="Sign Up", fg="#1f3d68", bg="#56b0ff", borderwidth=0,font=("Century Gothic", 19))
    SignUpButton.place(x=160, y=180)

    SecondButtonIcon1 = Image.open(r"E:\4th-year\Graduation Project\Attendance Monitoring System\GUIModules\PNG Icons\Sign_Up_Icon.png")
    ResizedSecondButtonIcon1 = SecondButtonIcon1.resize((50, 46), Image.Resampling.LANCZOS)
    FinalSecondButtonIcon1 = ImageTk.PhotoImage(ResizedSecondButtonIcon1)

    SecondFrame = Label(MainFrame, width="50", height="46", bg="#99e1df", image=FinalSecondButtonIcon1)
    SecondFrame.place(x=95, y=178)



    Home.mainloop()

HomePage = Home()