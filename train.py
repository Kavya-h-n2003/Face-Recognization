from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Title Label
        title_lbl = Label(
            self.root,
            text="TRAIN DATA SET",
            font=("times new roman", 35, "bold"),
            bg="white",
            fg="red",
            anchor="center"
        )
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # Top Image
        img_top = Image.open(r"D://AppaAmma//images//image2..jpeg.jpg")
        img_top = img_top.resize((1530, 325), Image.Resampling.LANCZOS)
        self.Photoimg_top = ImageTk.PhotoImage(img_top)
        f_lbl2 = Label(self.root, image=self.Photoimg_top)
        f_lbl2.place(x=0, y=55, width=1530, height=325)

        # Train Button
        bl_l = Button(
            self.root,
            text="Train Data",
            command=self.train_classifier,
            cursor="hand2",
            font=("times new roman", 30, "bold"),
            bg="red",
            fg="white"
        )
        bl_l.place(x=0, y=380, width=1530, height=60)

        # Bottom Image
        img_bottom = Image.open(r"D://AppaAmma//images//image2..jpeg.jpg")
        img_bottom = img_bottom.resize((1530, 325), Image.Resampling.LANCZOS)
        self.Photoimg_bottom = ImageTk.PhotoImage(img_bottom)
        f_lbl2 = Label(self.root, image=self.Photoimg_bottom)
        f_lbl2.place(x=0, y=440, width=1530, height=325)

    def train_classifier(self):
        # Path to the training data directory
        data_dir = "data"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Training data directory does not exist!")
            return

        # Initialize lists for faces and IDs
        faces = []
        ids = []

        # Read and process each image in the data directory
        for file_name in os.listdir(data_dir):
            try:
                file_path = os.path.join(data_dir, file_name)
                img = Image.open(file_path).convert('L')  # Convert to grayscale
                image_np = np.array(img, 'uint8')

                # Extract ID from file name
                id = int(os.path.split(file_path)[1].split('.')[1])

                faces.append(image_np)
                ids.append(id)

                # Display image during training
                cv2.imshow("Training", image_np)
                cv2.waitKey(1)
            except Exception as e:
                print(f"Error processing file {file_name}: {e}")
                continue

        if len(faces) == 0:
            messagebox.showerror("Error", "No valid training data found!")
            return

        # Train the LBPH recognizer
        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")  # Save the trained model

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training Data Set Completed!", parent=self.root)

# Main application
if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
