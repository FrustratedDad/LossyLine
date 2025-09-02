import os
os.environ["TCL_LIBRARY"] = r"C:\Users\jeffp\AppData\Local\Programs\Python\Python313\tcl\tcl8.6"
os.environ["TK_LIBRARY"]  = r"C:\Users\jeffp\AppData\Local\Programs\Python\Python313\tcl\tk8.6"

import sys
print("Python:", sys.version)
print("Base prefix:", sys.base_prefix)  # your base install (not the venv)
print("Venv prefix:", sys.prefix)

# Optional: show where we expect Tcl/Tk
print("TCL_LIBRARY:", os.environ.get("TCL_LIBRARY"))
print("TK_LIBRARY :", os.environ.get("TK_LIBRARY"))

# Try to open a tiny Tk window
try:
    import tkinter as tk
    print("Tkinter imported. Tk version:", tk.TkVersion)
    root = tk.Tk()
    root.title("Tkinter OK")
    root.geometry("240x100")
    tk.Label(root, text="If you see this window, Tcl/Tk works.").pack(pady=10)
    root.mainloop()
except Exception as e:
    print("Tk test failed with:", repr(e))