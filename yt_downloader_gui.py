import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import threading
import yt_dlp

def copy_text():
    myframe.clipboard_clear()
    myframe.clipboard_append(url_entry.get()) 

def paste_text():
    try:
        url_entry.delete(0, tk.END)
        url_entry.insert(0, myframe.clipboard_get())
    except tk.TclError:
        pass

myframe = tk.Tk()
myframe.title("Youtube Video Downloader")
myframe.geometry("500x250")
myframe.configure(bg="#1e1e1e")

title_label = tk.Label(
    myframe,
    text="Youtube Video Downloader",
    font=("Helvetica", 20, "bold"),
    fg="#61dafb",
    bg="#1e1e1e"
)
title_label.pack(pady=10)

url_entry = tk.Entry(myframe, width=50, font=("Helvetica", 12))
url_entry.pack(pady=10)

progress_bar = ttk.Progressbar(myframe, mode="indeterminate", length=400)
progress_bar.pack(pady=10)

def download_video_thread():
    url = url_entry.get()
    if not url:
        messagebox.showwarning("Warning", "Please enter a Youtube URL")
        return

    progress_bar.start()
    try:
        ydl_opts = {'format': 'bestvideo+bestaudio/best'}
        yt_dlp.YoutubeDL(ydl_opts).download([url])
        messagebox.showinfo("Success", "Video downloaded successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")
    finally:
        progress_bar.stop()

def download_video():
    t = threading.Thread(target=download_video_thread)
    t.start()

mybutton = tk.Button(
    myframe,
    text="Download Video",
    font=("Helvetica", 12, "bold"),
    bg="#ff5555",
    activebackground="#ff5555",
    command=download_video
)
mybutton.pack(pady=10)

copy_button = tk.Button(
    myframe,
    text="Copy URL",
    font=("Helvetica", 12),
    bg="#888888",
    command=copy_text
)
copy_button.pack(pady=5)

paste_button = tk.Button(
    myframe,
    text="Paste URL",
    font=("Helvetica", 12),
    bg="#888888",
    command=paste_text
)
paste_button.pack(pady=5)

myframe.mainloop()