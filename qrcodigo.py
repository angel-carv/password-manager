import qrcode
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import time
from PIL import ImageTk, Image
import os

def createQRCode():
    url = input("Enter the URL:")
    path = input("Path to save QR image to")
    qr = qrcode.QRCode()
    qr.add_data(url)

    img = qr.make_image()
    img.save(path)

    print("QR Code generated and saved to", path)


root = tk.Tk()
root.title("QR Display")

welcome = tk.Label(root, text="Generate a QR code to your website!")
welcome.pack(pady=5)

genButton = ttk.Button(root, text="Generate QR :D", command=createQRCode)
genButton.pack(pady=15)

welcome.config(text="Here's your QR code!")

img = Image.open("qrcode.png")
photo = ImageTk.PhotoImage(img)

label =  tk.Label(root, image=photo)
label.pack(pady=5)

root.mainloop()