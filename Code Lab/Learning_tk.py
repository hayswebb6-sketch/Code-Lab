import tkinter as tk
import webbrowser as web

def on_select_lb(event=None):
    """Open documentation for the currently selected listbox item."""
    selection = lb.curselection()
    
    # If nothing is selected, just highlight the first option
    if not selection:
        return
    
    index = selection[0]
    urls = {
        0: "https://docs.python.org/3/",
        1: "https://docs.oracle.com/javase/8/docs/",
        2: "https://en.cppreference.com/w/",
        3: "https://docs.microsoft.com/en-us/dotnet/csharp/"
    }
    
    url = urls.get(index, None)
    if url:
        web.open(url)

# Create the GUI
root = tk.Tk()
lb = tk.Listbox(root)
lb.insert(1, "Python")
lb.insert(2, "Java")
lb.insert(3, "C++")
lb.insert(4, "C#")

label = tk.Label(root, text="Select a language from the list above:", justify='center')
label.pack(pady=5)

button = tk.Button(root, text="See docs for selected language", command=on_select_lb)
button.pack(pady=10)

lb.pack()
button.pack()

root.mainloop()