from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
from register import Register  # Ensure the Register class is implemented correctly
import mysql.connector
from main import Face_Recognition_System  # Ensure this class is implemented correctly


class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1366x768+0+0")

        # Variables
        self.var_ssq = StringVar()
        self.var_sa = StringVar()
        self.var_pwd = StringVar()

        self.bg = ImageTk.PhotoImage(file=r"D://AppaAmma//images//image2..jpeg.jpg")
        lb1_bg = Label(self.root, image=self.bg)
        lb1_bg.place(x=0, y=0, relwidth=1, relheight=1)

        # Frame
        frame1 = Frame(self.root, bg="#002B53")
        frame1.place(x=560, y=170, width=340, height=450)

        # Logo
        img1 = Image.open(r"D://AppaAmma//images//image1..jpeg.jpg")
        img1 = img1.resize((100, 100), Image.Resampling.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lb1img1 = Label(image=self.photoimage1, bg="#002B53")
        lb1img1.place(x=690, y=175, width=100, height=100)

        # Title
        get_str = Label(frame1, text="Login", font=("times new roman", 20, "bold"), fg="white", bg="#002B53")
        get_str.place(x=140, y=100)

        # Username
        username = Label(frame1, text="Username:", font=("times new roman", 15, "bold"), fg="white", bg="#002B53")
        username.place(x=30, y=160)

        self.txtuser = ttk.Entry(frame1, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=33, y=190, width=270)

        # Password
        pwd = Label(frame1, text="Password:", font=("times new roman", 15, "bold"), fg="white", bg="#002B53")
        pwd.place(x=30, y=230)

        self.txtpwd = ttk.Entry(frame1, font=("times new roman", 15, "bold"), show="*")
        self.txtpwd.place(x=33, y=260, width=270)

        # Login Button
        loginbtn = Button(frame1, command=self.login, text="Login", font=("times new roman", 15, "bold"), bd=0,
                          relief=RIDGE, fg="#002B53", bg="white", activeforeground="white", activebackground="#007ACC")
        loginbtn.place(x=33, y=320, width=270, height=35)

        # Registration Button
        regbtn = Button(frame1, command=self.reg, text="Register", font=("times new roman", 10, "bold"), bd=0,
                        relief=RIDGE, fg="white", bg="#002B53", activeforeground="orange", activebackground="#002B53")
        regbtn.place(x=33, y=370, width=50, height=20)

        # Forget Password Button
        forgetbtn = Button(frame1, command=self.forget_pwd, text="Forget", font=("times new roman", 10, "bold"), bd=0,
                           relief=RIDGE, fg="white", bg="#002B53", activeforeground="orange", activebackground="#002B53")
        forgetbtn.place(x=90, y=370, width=50, height=20)

    def reg(self):
        """Open Registration Window."""
        self.new_window = Toplevel(self.root)
        self.app = Register(self.new_window)

    def login(self):
        """Handle Login."""
        if self.txtuser.get() == "" or self.txtpwd.get() == "":
            messagebox.showerror("Error", "All Fields Are Required!")
        elif self.txtuser.get() == "admin" and self.txtpwd.get() == "admin":
            self.open_main_page()
        else:
            try:
                conn = mysql.connector.connect(username='root', password='root', host='localhost', database='facerecognition')
                mycursor = conn.cursor()
                mycursor.execute("SELECT * FROM regteach WHERE email=%s AND pwd=%s", (
                    self.txtuser.get(),
                    self.txtpwd.get()
                ))
                row = mycursor.fetchone()
                if row is None:
                    messagebox.showerror("Error", "Invalid Username and Password!")
                else:
                    self.open_main_page()
                conn.close()
            except Exception as ex:
                messagebox.showerror("Error", f"Error Due to: {str(ex)}")

    def open_main_page(self):
        """Open the Main Page."""
        self.new_window = Toplevel(self.root)  # Create a new top-level window
        self.app = Face_Recognition_System(self.new_window)  # Initialize the main system

    def forget_pwd(self):
        """Forget Password."""
        # Add your forget password functionality here
        pass


if __name__ == "__main__":
    root = Tk()
    app = Login(root)
    root.mainloop()
