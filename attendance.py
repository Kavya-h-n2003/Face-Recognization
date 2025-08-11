from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
import numpy as np
import csv
from tkinter import filedialog


mydata=[]
class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_Email=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()

        img2 = Image.open("D://AppaAmma//images//download.jpeg")
        img2 = img2.resize((800, 200), Image.Resampling.LANCZOS)
        self.Photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.Photoimg2)
        f_lbl2.place(x=0, y=0, width=800, height=200)

        # Third image (top-right)
        img3 = Image.open("D://AppaAmma//images//att.jpeg")
        img3 = img3.resize((800,200), Image.Resampling.LANCZOS)
        self.Photoimg3 = ImageTk.PhotoImage(img3)

        f_lbl3 = Label(self.root, image=self.Photoimg3)
        f_lbl3.place(x=800, y=0, width=800, height=200)

        img4 = Image.open("D://AppaAmma//images//att.jpeg")
        img4 = img4.resize((1530, 660), Image.Resampling.LANCZOS)
        self.Photoimg4 = ImageTk.PhotoImage(img4)

        bg_img = Label(self.root, image=self.Photoimg4)
        bg_img.place(x=0, y=200, width=1530, height=660)  # Positioned below the top images

        title_lbl = Label(
            bg_img,
            text="ATTENDANCE MANGEMENT SYSTEM",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="red",
            anchor="center"  # Align text in the center
        )
        title_lbl.place(x=0, y=0, width=1530, height=45)  # Full width for title

        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1480,height=600)

        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Attendance Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left = Image.open("D://AppaAmma//images//download (1).jpeg")
        img_left = img_left.resize((720, 130), Image.Resampling.LANCZOS)
        self.Photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl2 = Label(Left_frame, image=self.Photoimg_left)
        f_lbl2.place(x=5, y=0, width=720, height=130)

        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=720,height=370)

        attendanceId_label = Label(left_inside_frame, text="AttendanceID:", font=("times new roman", 13, "bold"),
                                   bg="white")
        attendanceId_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
        atten_id = ttk.Entry(left_inside_frame, width=20, textvariable=self.var_atten_id,
                             font=("times new roman", 13, "bold"))
        atten_id.grid(row=0, column=1, padx=10, pady=5, sticky=W)

        rollLabel_label=Label(left_inside_frame,text="Roll:",font=("times new roman",13,"bold"),bg="white")
        rollLabel_label.grid(row=0,column=2,padx=4,pady=8)

        atten_roll=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_roll,font=("times new roman",13,"bold"))
        atten_roll.grid(row=0,column=3,pady=8)

        nameLabel_label=Label(left_inside_frame,text="Name:",font=("times new roman",13,"bold"),bg="white")
        nameLabel_label.grid(row=1,column=0)

        atten_name=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_name,font=("times new roman",13,"bold"))
        atten_name.grid(row=1,column=1,pady=8)

        depLabel=Label(left_inside_frame,text="Department:",font=("times new roman",13,"bold"),bg="white")
        depLabel.grid(row=1,column=2)

        atten_dep=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_dep,font=("times new roman",13,"bold"))
        atten_dep.grid(row=1,column=3,pady=8)
       
        EmailLabel_label = Label(left_inside_frame, text="Email:", font=("times new roman", 13, "bold"), bg="white")
        EmailLabel_label.grid(row=2, column=0)
        atten_Email = ttk.Entry(left_inside_frame, width=22, textvariable=self.var_atten_Email,
                                font=("times new roman", 13, "bold"))
        atten_Email.grid(row=2, column=1, pady=8)


        timeLabel_label=Label(left_inside_frame,text="Time:",font=("times new roman",13,"bold"),bg="white")
        timeLabel_label.grid(row=2,column=2)

        atten_time=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_time,font=("times new roman",13,"bold"))
        atten_time.grid(row=2,column=3,pady=8)

       
        dateLabel_label=Label(left_inside_frame,text="Date:",font=("times new roman",13,"bold"),bg="white")
        dateLabel_label.grid(row=3,column=0)

        atten_date=ttk.Entry(left_inside_frame,width=22,textvariable=self.var_atten_date,font=("times new roman",13,"bold"))
        atten_date.grid(row=3,column=1,pady=8)

        attendanceLabel=Label(left_inside_frame,text="Attendance Status:",font=("times new roman",13,"bold"),bg="white")
        attendanceLabel.grid(row=3,column=2)

        self.atten_status=ttk.Combobox(left_inside_frame,width=20,textvariable=self.var_atten_attendance,font=("times new roman",13,"bold"),state="readonly")
        self.atten_status["values"]=("Status","Present","Absent")
        self.atten_status.grid(row=3,column=3,pady=8)
        self.atten_status.current(0)

        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=300,width=715,height=35)

        save_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Update",command=self.update_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)


        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Attendance Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=780,y=10,width=720,height=580)

        table_frame=Frame(Right_frame,bd=2,relief=RIDGE,bg="white")
        table_frame.place(x=5,y=5,width=715,height=455)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll","name","department","Email","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Attendance ID")
        self.AttendanceReportTable.heading("roll",text="Roll")
        self.AttendanceReportTable.heading("name",text="Name")
        self.AttendanceReportTable.heading("department",text="Department")
        self.AttendanceReportTable.heading("Email",text="Email")
        self.AttendanceReportTable.heading("time",text="Time")
        self.AttendanceReportTable.heading("date",text="Date")
        self.AttendanceReportTable.heading("attendance",text="Attendance")

        self.AttendanceReportTable["show"]="headings"

        
        self.AttendanceReportTable.column("id",width=100)
        self.AttendanceReportTable.column("roll",width=100)
        self.AttendanceReportTable.column("name",width=100)
        self.AttendanceReportTable.column("department",width=100)
        self.AttendanceReportTable.column("Email",width=100)
        self.AttendanceReportTable.column("time",width=100)
     
        self.AttendanceReportTable.column("date",width=100)
        self.AttendanceReportTable.column("attendance",width=100)


        self.AttendanceReportTable.pack(fill=BOTH,expand=1)

        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)

    def fetchData(self,rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data","No Data found to export",parent=self.root)
                return False
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV File","*.csv"),("All File","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to "+os.path.basename(fln)+"successfully")
        except Exception as es:
                 messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)

    def get_cursor(self,event=""):
        cursor_row=self.AttendanceReportTable.focus()
        content=self.AttendanceReportTable.item(cursor_row)
        rows=content['values']
        self.var_atten_id.set(rows[0])
        self.var_atten_roll.set(rows[1])
        self.var_atten_name.set(rows[2])
        self.var_atten_dep.set(rows[3])
        self.var_atten_Email.set(rows[4])
        self.var_atten_time.set(rows[5])
        self.var_atten_date.set(rows[6])
        self.var_atten_attendance.set(rows[7])

    def update_data(self):
        try:
            # Ensure that a record is selected
            if self.var_atten_id.get() == "":
                messagebox.showerror("Error", "Please select a record to update", parent=self.root)
                return
            
            # Update the selected record in the Treeview
            selected_item = self.AttendanceReportTable.selection()
            if selected_item:
                self.AttendanceReportTable.item(selected_item, values=(
                    self.var_atten_id.get(),
                    self.var_atten_roll.get(),
                    self.var_atten_name.get(),
                    self.var_atten_dep.get(),
                    self.var_atten_Email.get(),
                    self.var_atten_time.get(),
                    self.var_atten_date.get(),
                    self.var_atten_attendance.get(),
                ))
                messagebox.showinfo("Success", "Record updated successfully", parent=self.root)
            else:
                messagebox.showerror("Error", "No record selected", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due to :{str(es)}", parent=self.root)


    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_Email.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")

if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()        

