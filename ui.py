import tkinter as tk

def launch_app(on_search):
    window = tk.Tk()
    window.title("MLB Analytics App")
    window.geometry("500x300")

    title = tk.Label(window, text="MLB Analytics Dashboard", font=("Arial", 18))
    title.pack(pady=20)

    entry = tk.Entry(window, font=("Arial", 14))
    entry.pack(pady=10)

    def search():
        name = entry.get()
        on_search(name)

    button = tk.Button(window, text="Search Player", font=("Arial", 14), command=search)
    button.pack(pady=10)

    window.mainloop()
