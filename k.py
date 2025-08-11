from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
from datetime import datetime
import csv
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        title_lbl = Label(
            self.root,
            text="Face Recognition",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="green",
            anchor="center"
        )
        title_lbl.place(x=0, y=0, width=1530, height=50)

        img_top = Image.open(r"D://AppaAmma//images//image2..jpeg.jpg")
        img_top = img_top.resize((650, 700), Image.Resampling.LANCZOS)
        self.Photoimg_top = ImageTk.PhotoImage(img_top)

        f_lbl2 = Label(self.root, image=self.Photoimg_top)
        f_lbl2.place(x=0, y=55, width=650, height=700)

        img_bottom = Image.open(r"D://AppaAmma//images//image2..jpeg.jpg")
        img_bottom = img_bottom.resize((950, 700), Image.Resampling.LANCZOS)
        self.Photoimg_bottom = ImageTk.PhotoImage(img_bottom)

        f_lbl = Label(self.root, image=self.Photoimg_bottom)
        f_lbl.place(x=650, y=55, width=950, height=700)

        # Button for Face Recognition
        bl_l = Button(
            f_lbl,
            text="Face Recognition",
            cursor="hand2",
            font=("times new roman", 18, "bold"),
            bg="darkgreen",
            fg="white",
            command=self.face_recog
        )
        bl_l.place(x=365, y=600, width=200, height=40)

    def mark_attendance(self, attendance_data):
        """
        Writes attendance data to student.csv and sends email notifications to absentees.
        """
        try:
            headers = ["ID", "RollNo", "Name", "Department", "Email", "Time", "Date", "Status"]
            file_exists = os.path.isfile("student.csv")

            with open("student.csv", "a", newline='') as f:
                writer = csv.writer(f)

                # Write headers only if file doesn't exist
                if not file_exists:
                    writer.writerow(headers)

                # Write attendance data and send emails
                for student_id, data in attendance_data.items():
                    roll_no, name, department, email, status = data
                    now = datetime.now()
                    time = now.strftime("%H:%M:%S")
                    date = now.strftime("%d/%m/%Y")
                    writer.writerow([student_id, roll_no, name, department, email, time, date, status])

                    # Send email if the student is absent
                    if status == "Absent":
                        self.send_email(email, name, date)

            print("Attendance updated successfully.")
        except Exception as e:
            print(f"Error in marking attendance: {e}")

    def send_email(self, to_email, student_name, absence_date):
        """
        Sends an email notification to the absentee.
        """
        sender_email = "hnkavya555@gmail.com"  # Replace with your email
        sender_password = "rqoo jgvr ucfd dmrx"  # Replace with your email password
        subject = "Attendance Alert: Absence Notification"

        email_body = f"""
        Dear {student_name},

        We noticed that you were marked as ABSENT on {absence_date}.
        Please ensure to submit a valid medical certificate or provide a reason for your absence.

        Regards,
        Attendance Management System
        """

        try:
            # Setup email
            message = MIMEMultipart()
            message['From'] = sender_email
            message['To'] = to_email
            message['Subject'] = subject
            message.attach(MIMEText(email_body, 'plain'))

            # Send email
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(sender_email, sender_password)
                server.sendmail(sender_email, to_email, message.as_string())

            print(f"Email sent to {student_name} at {to_email}")
        except Exception as e:
            print(f"Failed to send email to {to_email}: {e}")

    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, clf, student_data, attendance_data):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), color, 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int((100 * (1 - predict / 300)))

                # Retrieve student details using ID
                student = next((s for s in student_data if s[0] == str(id)), None)

                if student:
                    student_id, roll_no, name, department, email = student
                else:
                    student_id, roll_no, name, department, email = "Unknown", "Unknown", "Unknown", "Unknown", "Unknown"

                if confidence > 77:  # Recognized
                    cv2.putText(img, f"ID: {student_id}", (x, y - 75), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 225), 3)
                    cv2.putText(img, f"RollNo: {roll_no}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 225), 3)
                    cv2.putText(img, f"Name: {name}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 225), 3)
                    cv2.putText(img, f"Department: {department}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 225), 3)

                    if student_id in attendance_data:
                        attendance_data[student_id][4] = "Present"
                else:
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 3)

            return img

        # Load models
        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        # Load student data
        student_data = []
        with open("student_data.csv", newline='', encoding="utf-8") as file:
            reader = csv.reader(file)
            for row in reader:
                student_data.append(row)

        attendance_data = {student[0]: student[1:] + ["Absent"] for student in student_data}

        video_cap = cv2.VideoCapture(0)

        while True:
            ret, img = video_cap.read()
            if not ret:
                messagebox.showerror("Error", "Failed to capture video frame.")
                break

            img = draw_boundary(img, faceCascade, 1.1, 10, (0, 255, 0), clf, student_data, attendance_data)
            cv2.imshow("Face Recognition System", img)

            if cv2.waitKey(1) & 0xFF == 27:  # Esc to exit
                break

        video_cap.release()
        cv2.destroyAllWindows()

        # Write attendance
        self.mark_attendance(attendance_data)


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()
