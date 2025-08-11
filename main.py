from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image, ImageTk
import tkinter
from time import strftime
from datetime import datetime
from Student import Student
import os
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
from developer import Developer
from help import Helpdesk

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # First image (top-left)
        img1 = Image.open("D://AppaAmma//images//bg3.jpg")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)
        self.Photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.Photoimg1)
        f_lbl1.place(x=0, y=0, width=500, height=130)

        # Second image (top-center)
        img2 = Image.open("D://AppaAmma//images//image2..jpeg.jpg")
        img2 = img2.resize((500, 130), Image.Resampling.LANCZOS)
        self.Photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.Photoimg2)
        f_lbl2.place(x=500, y=0, width=500, height=130)

        # Third image (top-right)
        img3 = Image.open("D://AppaAmma//images//bg5.jpeg")
        img3 = img3.resize((500, 130), Image.Resampling.LANCZOS)
        self.Photoimg3 = ImageTk.PhotoImage(img3)

        f_lbl3 = Label(self.root, image=self.Photoimg3)
        f_lbl3.place(x=1000, y=0, width=500, height=130)

        # Background image (below the top row of images)
        img4 = Image.open("D://AppaAmma//images//image4.jpg")
        img4 = img4.resize((1530, 660), Image.Resampling.LANCZOS)
        self.Photoimg4 = ImageTk.PhotoImage(img4)

        bg_img = Label(self.root, image=self.Photoimg4)
        bg_img.place(x=0, y=130, width=1530, height=660)  # Positioned below the top images

        # Title label (placed at the top of the background image)
        title_lbl = Label(
            bg_img,
            text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="red",
            anchor="center"  # Align text in the center
        )
        title_lbl.place(x=0, y=0, width=1530, height=45) 
        
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000,time)

        lbl=Label(title_lbl,font=('times new roman',14,'bold'),background='white',foreground='blue')
        lbl.place(x=0,y=0,width=110,height=50)
        time()
        
        img5 = Image.open("D://AppaAmma//images//image5.jpeg.jpg")
        img5 = img5.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg5 = ImageTk.PhotoImage(img5)
        
        bl=Button(bg_img,image=self.Photoimg5,command=self.Student_Details,cursor="hand2")
        bl.place(x=200,y=100,width=220,height=220)

        bl_l=Button(bg_img,text="Student Details",command=self.Student_Details,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=200,y=300,width=220,height=40)
       
        img6 = Image.open("D://AppaAmma//images//image6.jpeg.jpg")
        img6 = img6.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg6 = ImageTk.PhotoImage(img6)
        
        bl=Button(bg_img,image=self.Photoimg6,cursor="hand2",command=self.face_data)
        bl.place(x=500,y=100,width=220,height=220)

        bl_l=Button(bg_img,text="Face Detector",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=500,y=300,width=220,height=40)
        
        img7 = Image.open("D://AppaAmma//images//image7.jpeg")
        img7 = img7.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg7 = ImageTk.PhotoImage(img7)
        
        bl=Button(bg_img,image=self.Photoimg7,cursor="hand2",command=self.attendance_data)
        bl.place(x=800,y=100,width=220,height=220)

        bl_l=Button(bg_img,text="Attendance",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=800,y=300,width=220,height=40)
       
        img8= Image.open("D://AppaAmma//images//images8.jpeg")
        img8 = img8.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg8 = ImageTk.PhotoImage(img8)
        
        bl=Button(bg_img,image=self.Photoimg8,cursor="hand2",command=self.help_data)
        bl.place(x=1100,y=100,width=220,height=220)

        bl_l=Button(bg_img,text="Help Desk",cursor="hand2",command=self.help_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=1100,y=300,width=220,height=40)

        img9= Image.open("D://AppaAmma//images//images9.jpeg")
        img9 = img9.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg9 = ImageTk.PhotoImage(img9)
        
        bl=Button(bg_img,image=self.Photoimg9,command=self.train_data,cursor="hand2")
        bl.place(x=200,y=380,width=220,height=220)

        bl_l=Button(bg_img,text="Train Data",command=self.train_data,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=200,y=580,width=220,height=40)

        img10= Image.open("D://AppaAmma//images//image10.jpeg")
        img10 = img10.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg10 = ImageTk.PhotoImage(img10)
        
        bl=Button(bg_img,image=self.Photoimg10,command=self.open_img,cursor="hand2")
        bl.place(x=500,y=380,width=220,height=220)

        bl_l=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=500,y=580,width=220,height=40)

        img11= Image.open("D://AppaAmma//images//image11.jpeg")
        img11 = img11.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg11 = ImageTk.PhotoImage(img11)
        
        bl=Button(bg_img,image=self.Photoimg11,cursor="hand2",command=self.developer_data)
        bl.place(x=800,y=380,width=220,height=220)

        bl_l=Button(bg_img,text="Developer",cursor="hand2",command=self.developer_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=800,y=580,width=220,height=40)

        img12= Image.open("D://AppaAmma//images//images.jpeg")
        img12 = img12.resize((220, 220), Image.Resampling.LANCZOS)
        self.Photoimg12 = ImageTk.PhotoImage(img12)
        
        bl=Button(bg_img,image=self.Photoimg12,cursor="hand2",command=self.iExit)
        bl.place(x=1100,y=380,width=220,height=220)

        bl_l=Button(bg_img,text="Exit",cursor="hand2",command=self.iExit,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        bl_l.place(x=1100,y=580,width=220,height=40)

    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure exit this project",parent=self.root)
        if self.iExit  > 0:
            self.root.destroy()
        else:
            return

    
    def Student_Details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window)

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)

    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)

    def developer_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Developer(self.new_window)

    def help_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Helpdesk(self.new_window)








    


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()