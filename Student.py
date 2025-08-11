from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import csv
import os
import glob


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        self.var_dep=StringVar()
        self.var_course=StringVar()
        self.var_Year=StringVar()
        self.var_Sem=StringVar()
        self.var_ID=StringVar()
        self.var_Name=StringVar()
        self.var_Div=StringVar()
        self.var_RollNo=StringVar()
        self.var_Gender=StringVar()
        self.var_DOB=StringVar()
        self.var_Email=StringVar()
        self.var_Phone=StringVar()
        self.var_Address=StringVar()
        self.var_Teacher=StringVar()

        # First image (top-left)
        img1 = Image.open("D://AppaAmma//images//image1..jpeg.jpg")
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
        img3 = Image.open("D://AppaAmma//images//image3.jpg")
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
            text="STUDENT MANGEMENT SYSTEM",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="red",
            anchor="center"  # Align text in the center
        )
        title_lbl.place(x=0, y=0, width=1530, height=45)  # Full width for title
          
        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1480,height=600)

        Left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)

        img_left = Image.open("D://AppaAmma//images//image2..jpeg.jpg")
        img_left = img_left.resize((720, 130), Image.Resampling.LANCZOS)
        self.Photoimg_left = ImageTk.PhotoImage(img_left)

        f_lbl2 = Label(Left_frame, image=self.Photoimg_left)
        f_lbl2.place(x=5, y=0, width=720, height=130)

        current_Course_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Information",font=("times new roman",12,"bold"))
        current_Course_frame.place(x=5,y=135,width=720,height=150)

        dep_label=Label(current_Course_frame,text="Departement",font=("times new roman",12,"bold"))
        dep_label.grid(row=0,column=0,padx=10)

        dep_combo=ttk.Combobox(current_Course_frame,textvariable=self.var_dep,font=("times new roman",13,"bold"),state="read only",width=20)
        dep_combo["values"]=("Select Department","computer","IIT","Civil","Mechanical","EC","EEE","IS")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        course_label=Label(current_Course_frame,text="Course",font=("times new roman",13,"bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10,sticky=W)

        course_combo=ttk.Combobox(current_Course_frame,textvariable=self.var_course,font=("times new roman",13,"bold"),state="read only",width=20)
        course_combo["values"]=("Select Courses" , "FE","SE","TE","BE")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=10,sticky=W)

        year_label=Label(current_Course_frame,text="Year",font=("times new roman",13,"bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10,sticky=W)

        year_combo=ttk.Combobox(current_Course_frame,textvariable=self.var_Year,font=("times new roman",13,"bold"),state="read only",width=20)
        year_combo["values"]=("Select Year","2020-2021","2021-2022","2022-2023","2023-2024")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=2,pady=10,sticky=W)


        semester_label=Label(current_Course_frame,text="Semester",font=("times new roman",13,"bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=10,sticky=W)

        semester_combo=ttk.Combobox(current_Course_frame,textvariable=self.var_Sem,font=("times new roman",13,"bold"),state="read only",width=20)
        semester_combo["values"]=("Select Semester","1st sem","2nd sem","3rd sem","4th sem","5th sem","6th sem","7th sem","8th sem")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=2,pady=10,sticky=W)


        class_student_frame=LabelFrame(Left_frame,bd=2,bg="white",relief=RIDGE,text="Class Student Information",font=("times new roman",12,"bold"))
        class_student_frame.place(x=5,y=250,width=720,height=300)

        studentId_label=Label(class_student_frame,text="StudentID:",font=("times new roman",13,"bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=10,sticky=W)

        studentId_entry=ttk.Entry(class_student_frame,textvariable=self.var_ID,width=20,font=("times new roman",13,"bold"))
        studentId_entry.grid(row=0,column=1,padx=10,sticky=W)

        student_name_label=Label(class_student_frame,text="Student Name:",font=("times new roman",13,"bold"),bg="white")
        student_name_label.grid(row=0,column=2,padx=10,pady=5,sticky=W)

        student_name_entry=ttk.Entry(class_student_frame,textvariable=self.var_Name,width=20,font=("times new roman",13,"bold"))
        student_name_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)


        class_div_label=Label(class_student_frame,text="Class Division:",font=("times new roman",13,"bold"),bg="white")
        class_div_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)

        
        div_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Div,font=("times new roman",13,"bold"),state="read only",width=20)
        div_combo["values"]=("A","B","C","D")
        div_combo.current(0)
        div_combo.grid(row=1,column=1,padx=2,pady=5,sticky=W)

        roll_no_label=Label(class_student_frame,text="Roll No:",font=("times new roman",13,"bold"),bg="white")
        roll_no_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)

        roll_no_entry=ttk.Entry(class_student_frame,textvariable=self.var_RollNo,width=20,font=("times new roman",13,"bold"))
        roll_no_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)

        gender_label=Label(class_student_frame,text="Gender:",font=("times new roman",13,"bold"),bg="white")
        gender_label.grid(row=2,column=0,padx=10,pady=5,sticky=W)

        #gender_entry=ttk.Entry(class_student_frame,textvariable=self.var_Gender,width=20,font=("times new roman",13,"bold"))
        #gender_entry.grid(row=2,column=1,padx=10,pady=5,sticky=W)
        
        gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_Gender,font=("times new roman",13,"bold"),state="read only",width=20)
        gender_combo["values"]=("Male","Female","other")
        gender_combo.current(0)
        gender_combo.grid(row=2,column=1,padx=2,pady=5,sticky=W)


        dob_label=Label(class_student_frame,text="DOB:",font=("times new roman",13,"bold"),bg="white")
        dob_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)

        dob_entry=ttk.Entry(class_student_frame,textvariable=self.var_DOB,width=20,font=("times new roman",13,"bold"))
        dob_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        email_label=Label(class_student_frame,text="Email:",font=("times new roman",13,"bold"),bg="white")
        email_label.grid(row=3,column=0,padx=10,pady=5,sticky=W)

        email_entry=ttk.Entry(class_student_frame,textvariable=self.var_Email,width=20,font=("times new roman",13,"bold"))
        email_entry.grid(row=3,column=1,padx=10,pady=5,sticky=W)

        phone_label=Label(class_student_frame,text="Phone No:",font=("times new roman",13,"bold"),bg="white")
        phone_label.grid(row=3,column=2,padx=10,pady=5,sticky=W)

        phone_entry=ttk.Entry(class_student_frame,textvariable=self.var_Phone,width=20,font=("times new roman",13,"bold"))
        phone_entry.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        address_label=Label(class_student_frame,text="Address:",font=("times new roman",13,"bold"),bg="white")
        address_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)

        address_entry=ttk.Entry(class_student_frame,textvariable=self.var_Address,width=20,font=("times new roman",13,"bold"))
        address_entry.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        teacher_label=Label(class_student_frame,text="Teacher Name:",font=("times new roman",13,"bold"),bg="white")
        teacher_label.grid(row=4,column=2,padx=10,pady=5,sticky=W)

        teacher_entry=ttk.Entry(class_student_frame,textvariable=self.var_Teacher,width=20,font=("times new roman",13,"bold"))
        teacher_entry.grid(row=4,column=3,padx=10,pady=5,sticky=W)
        
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take Photo Sample",value="Yes")
        radiobtn1.grid(row=6,column=0)
        
        radiobtn2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        radiobtn2.grid(row=6,column=1)

        btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=200,width=715,height=40)

        save_btn=Button(btn_frame,text="Save",command=self.add_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Delete",command=self.delete_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=17,font=("times new roman",13,"bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=235,width=715,height=35)

        take_photo_btn=Button(btn_frame1,text="Take Photo Sample",command=self.generate_dataset,width=35,font=("times new roman",13,"bold"),bg="blue",fg="white")
        take_photo_btn.grid(row=0,column=0)

        update_photo_btn=Button(btn_frame1,text="Export CSV",command=self.export_to_csv,width=35,font=("times new roman",13,"bold"),bg="blue",fg="white")
        update_photo_btn.grid(row=0,column=1)

        

        Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"))
        Right_frame.place(x=780,y=10,width=660,height=580)

        img_right = Image.open("D://AppaAmma//images//image2..jpeg.jpg")
        img_right= img_right.resize((720, 130), Image.Resampling.LANCZOS)
        self.Photoimg_right = ImageTk.PhotoImage(img_right)

        f_lbl2 = Label(Right_frame, image=self.Photoimg_right)
        f_lbl2.place(x=5, y=0, width=720, height=130)

        Search_frame=LabelFrame(Right_frame,bd=2,bg="white",relief=RIDGE,text="Search System",font=("times new roman",12,"bold"))
        Search_frame.place(x=5,y=135,width=710,height=70)

        search_label=Label(Search_frame,text="Search By:",font=("times new roman",13,"bold"),bg="red",fg="white")
        search_label.grid(row=0,column=0,padx=10,pady=5,sticky=W)

        Search_combo=ttk.Combobox(Search_frame,font=("times new roman",13,"bold"),state="read only",width=15)
        Search_combo["values"]=("Select ","Roll No","Phone No")
        Search_combo.current(0)
        Search_combo.grid(row=0,column=1,padx=2,pady=10,sticky=W)

        search_entry=ttk.Entry(Search_frame,width=12,font=("times new roman",13,"bold"))
        search_entry.grid(row=0,column=2,padx=10,pady=5,sticky=W)


        search_btn=Button(Search_frame,text="Search",width=12,font=("times new roman",12,"bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3,padx=4)

        showAll_btn=Button(Search_frame,text="ShowAll",width=12,font=("times new roman",12,"bold"),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4,padx=4)

       
        table_frame=Frame(Right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=5,y=210,width=680,height=350)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,column=("dep","course","Year","Sem","ID","Name","Div","RollNo","Gender","DOB","Email","Phone","Address","Teacher","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)


        
        self.student_table.heading("dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("Year",text="Year")
        self.student_table.heading("Sem",text="Semester")
        self.student_table.heading("ID",text="studentID")
        self.student_table.heading("Name",text="Name")
        self.student_table.heading("Div",text="Division")
        self.student_table.heading("RollNo",text="RollNo")
        self.student_table.heading("Gender",text="Gender")
        self.student_table.heading("DOB",text="DOB")
        self.student_table.heading("Email",text="Email")
        self.student_table.heading("Phone",text="Phone")
        self.student_table.heading("Address",text="Address")
        self.student_table.heading("Teacher",text="Teacher")
        self.student_table.heading("Photo",text="PhotoSampleStatus")
        self.student_table["show"]="headings"

        self.student_table.column("dep",width=100)
        self.student_table.column("course",width=100)
        self.student_table.column("Year",width=100)
        self.student_table.column("Sem",width=100)
        self.student_table.column("ID",width=100)
        self.student_table.column("Name",width=100)
        self.student_table.column("Div",width=100)
        self.student_table.column("RollNo",width=100)
        self.student_table.column("Gender",width=100)
        self.student_table.column("DOB",width=100)
        self.student_table.column("Email",width=100)
        self.student_table.column("Phone",width=100)
        self.student_table.column("Address",width=100)
        self.student_table.column("Teacher",width=100)
        self.student_table.column("Photo",width=150)
        

        self.student_table.pack(fill=BOTH,expand=1)
        self.student_table.bind("<ButtonRelease>",self.get_cursor)
        self.fetch_data()

        
    def add_data(self):
        if self.var_dep.get()=="Select Department" or self.var_Name.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("error ","All fields are are requried",parent=self.root)
        else:
            try:
                conn=mysql.connector.connect(host="localhost",username="root",password="root",database="facerecognition")
                my_cursor=conn.cursor()
                my_cursor.execute("insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(                                                                                    
                                                                                                           self.var_dep.get(),
                                                                                                           self.var_course.get(),
                                                                                                           self.var_Year.get(),
                                                                                                           self.var_Sem.get(),
                                                                                                           int(self.var_ID.get()),
                                                                                                           self.var_Name.get(),
                                                                                                           self.var_Div.get(),
                                                                                                           self.var_RollNo.get(),
                                                                                                           self.var_Gender.get(),
                                                                                                           self.var_DOB.get(),
                                                                                                           self.var_Email.get(),
                                                                                                           self.var_Phone.get(),
                                                                                                           self.var_Address.get(),
                                                                                                           self.var_Teacher.get(),
                                                                                                           self.var_radio1.get(),
                                                                                                        
                                                                                                           
                 ))
                
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","Student Details has been added Successfully",parent=self.root)
        
            except Exception as es:
                 messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)

    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="root",database="facerecognition")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from student")
        data=my_cursor.fetchall()


        if len(data)!=0:
            self.student_table.delete(*self.student_table.get_children())
            for i in data:
                self.student_table.insert("",END,values=i)

            conn.commit()
        conn.close() 

    def get_cursor(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]

        self.var_dep.set(data[0]),
        self.var_course.set(data[1]),
        self.var_Year.set(data[2]),
        self.var_Sem.set(data[3]),
        self.var_ID.set(data[4]),
        self.var_Name.set(data[5]), 
        self.var_Div.set(data[6]), 
        self.var_RollNo.set(data[7]), 
        self.var_Gender.set(data[8]), 
        self.var_DOB.set(data[9]), 
        self.var_Email.set(data[10]), 
        self.var_Phone.set(data[11]), 
        self.var_Address.set(data[12]), 
        self.var_Teacher.set(data[13]), 
        self.var_radio1.set(data[14]), 

    def update_data(self):
        if self.var_dep.get()=="Select Department" or self.var_Name.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("Error","All Fields Are Required",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do You Want TO Update the Student details",parent=self.root)
                if Update > 0 :
                     conn=mysql.connector.connect(host="localhost",username="root",password="root",database="facerecognition")
                     my_cursor=conn.cursor()
                     my_cursor.execute("update student set dep=%s,course=%s,`Year`=%s,Sem=%s ,`Name`=%s,`Div`=%s,`RollNo`=%s,`Gender`=%s,`DoB`=%s,`Email`=%s,Phone=%s,Address=%s,Teacher=%s,Photo=%s where ID=%s ",(
                                                                                                           self.var_dep.get(),
                                                                                                           self.var_course.get(),
                                                                                                           self.var_Year.get(),
                                                                                                           self.var_Sem.get(),
                                                                                                           self.var_Name.get(),
                                                                                                           self.var_Div.get(),
                                                                                                           self.var_RollNo.get(),
                                                                                                           self.var_Gender.get(),
                                                                                                           self.var_DOB.get(),
                                                                                                           self.var_Email.get(),
                                                                                                           self.var_Phone.get(),
                                                                                                           self.var_Address.get(),
                                                                                                           self.var_Teacher.get(),
                                                                                                           self.var_radio1.get(),
                                                                                                           int(self.var_ID.get())
                                                                                                          
                                                                                                        
                                                                                                        )
                     )
                
                else:
                    if not Update:
                        return
                
                messagebox.showinfo("success","Student Details Successfully updated!!!",parent=self.root)
                conn.commit()
                self.fetch_data()
                conn.close()
                
            except Exception as es:
                messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)
                     



    def delete_data(self):
        if self.var_ID.get()=="":
            messagebox.showerror("Error","Sudent ID must be required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student Delete Page","Do You Want To Delete this Student",parent=self.root)
                if delete>0 :
                    conn=mysql.connector.connect(host="localhost",username="root",password="root",database="facerecognition")
                    my_cursor=conn.cursor()
                    sql="delete from student where ID=%s"
                    val=(self.var_ID.get(),)
                    my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
        
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","successfully deleted student details",parent=self.root)

            except Exception as es:
                messagebox.showerror("Error",f"Due To:{str(es)}",parent=self.root)

    def reset_data(self):
        self.var_dep.set("Select Departmant")  
        self.var_course.set("Select Course")
        self.var_Year.set("Select Year")
        self.var_Sem.set("Select Semester")
        self.var_ID.set("")
        self.var_Name.set("")
        self.var_Div.set("Select Division")
        self.var_RollNo.set("") 
        self.var_Gender.set("Male") 
        self.var_DOB.set("")
        self.var_Email.set("") 
        self.var_Phone.set("") 
        self.var_Address.set("") 
        self.var_Teacher.set("") 
        self.var_radio1.set("")           
                

    def generate_dataset(self):
        if self.var_dep.get()=="Select Department" or self.var_Name.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("error ","All fields  are requried",parent=self.root)
        else:
            try:
                Update=messagebox.askyesno("Update","Do you want to update this student details",parent=self.root)
                if Update>0:
                    conn=mysql.connector.connect(host="localhost",username="root",password="root",database="facerecognition")
                    my_cursor=conn.cursor()
                    my_cursor.execute("select * from student")
                    myresult=my_cursor.fetchall()
                    id=0
                    for x in myresult:
                        id+=1

                    my_cursor.execute("Update student set dep=%s,course=%s,`Year`=%s,Sem=%s,`Name`=%s,`Div`=%s,`RollNo`=%s,`Gender`=%s,`DOB`=%s,`Email`=%s,Phone=%s,Address=%s,Teacher=%s,Photo=%s where ID=%s",(self.var_dep.get(),
                                                                                                           self.var_course.get(),
                                                                                                           self.var_Year.get(),
                                                                                                           self.var_Sem.get(),
                                                                                                           self.var_Name.get(),
                                                                                                           self.var_Div.get(),
                                                                                                           self.var_RollNo.get(),
                                                                                                           self.var_Gender.get(),
                                                                                                           self.var_DOB.get(),
                                                                                                           self.var_Email.get(),
                                                                                                           self.var_Phone.get(),
                                                                                                           self.var_Address.get(),
                                                                                                           self.var_Teacher.get(),
                                                                                                           self.var_radio1.get(),
                                                                                                           int(self.var_ID.get())==id+1 ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()



           
              
                face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        
                def face_cropped(img):
                    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                    faces=face_classifier.detectMultiScale(gray,1.3,5)
                    
                    for (x,y,w,h) in faces:
                        face_cropped=img[y:y+h,x:x+w]
                        return face_cropped
                    return None
                    
                    
                cap=cv2.VideoCapture(0)
                img_id=0
                while True:
                    ret,my_frame=cap.read()
                    if ret:  # Check if frame is captured successfully
                        face = face_cropped(my_frame)  # Try to crop the face

                        if face is not None:
                            
                            img_id += 1
                            face = cv2.resize(face, (450, 450))  # Resize the cropped face
                            face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)  # Convert to grayscale

                                # Save the image to a specified path
                            file_name_path = f"data/user.{str(id)}.{str(img_id)}.jpg"
                            cv2.imwrite(file_name_path, face)

                                # Display the captured face with an ID overlay
                            cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                            cv2.imshow("Cropped Face", face)

                        # Break if `img_id` reaches 100 or `Enter` is pressed
                        if cv2.waitKey(1) == 13 or int(img_id) == 100:
                            break
                    else:
                        print("Error: Failed to capture frame from webcam.")
                        break

                cap.release()  # Release the webcam
                cv2.destroyAllWindows()  # Close all OpenCV windows
                messagebox.showinfo("Result", "Generating Data Set Completed!")  # Display success message

            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}")  # Show error message

    def export_to_csv(self):
        try:
            conn = mysql.connector.connect(host="localhost", username="root", password="root", database="facerecognition")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT ID,RollNo,Name,dep,Email FROM student")
            data = my_cursor.fetchall()

            if data:
                with open("student_data.csv", "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow([ "ID", "Roll No","Name",  "Department","Email"])
                    writer.writerows(data)

                messagebox.showinfo("Export", "Student data exported to 'student_data.csv' successfully!")
            else:
                messagebox.showinfo("Export", "No data found to export.")

            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}")
                



if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()        