from tkinter import *
from tkinter import filedialog, messagebox
import os
import subprocess
import platform

root = Tk()
root.geometry("600x400")

current_path = os.path.expanduser("~")

path_label = Label(root, text=current_path, fg="blue", anchor="w")
path_label.pack(fill=X)

frame_files = Frame(root)
frame_files.pack(fill=BOTH, expand=True)

scrollbar = Scrollbar(frame_files)
scrollbar.pack(side=RIGHT, fill=Y)

listbox = Listbox(frame_files, yscrollcommand=scrollbar.set)
listbox.pack(fill=BOTH, expand=True)
scrollbar.config(command=listbox.yview)

def open_folder():
    global current_path
    folder = filedialog.askdirectory(initialdir=current_path)
    if folder:
        load_folder(folder)

def load_folder(path):
    global current_path
    if not os.path.isdir(path):
        messagebox.showerror("Ошибка", "Это не папка")
        return
    current_path = path
    path_label.config(text=current_path)
    listbox.delete(0, END)

    try:
        items = os.listdir(current_path)
    except PermissionError:
        messagebox.showerror("Ошибка", "Нет доступа к папке")
        return

    folders = [f for f in items if os.path.isdir(os.path.join(current_path, f))]
    files = [f for f in items if os.path.isfile(os.path.join(current_path, f))]

    folders.sort()
    files.sort()

    if os.path.dirname(current_path) != current_path:
        listbox.insert(END, "назад")

    for f in folders:
        listbox.insert(END, f"[П] {f}")

    for f in files:
        listbox.insert(END, f"[Ф] {f}")

def on_double_click(event):
    selection = listbox.curselection()
    if not selection:
        return
    index = selection[0]
    item = listbox.get(index)

    if item == "назад":
        parent = os.path.dirname(current_path)
        load_folder(parent)
        return

    name = item[4:]

    full_path = os.path.join(current_path, name)

    if item.startswith("[П]"):
        load_folder(full_path)
    else:
        try:
            if platform.system() == 'Windows':
                os.startfile(full_path)
            elif platform.system() == 'Darwin':
                subprocess.call(('open', full_path))
            else:
                subprocess.call(('xdg-open', full_path))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось открыть файл:\n{e}")

btn_open = Button(root, text="Открыть папку", command=open_folder)
btn_open.pack(pady=5)

listbox.bind("<Double-1>", on_double_click)

load_folder(current_path)

root.mainloop()
